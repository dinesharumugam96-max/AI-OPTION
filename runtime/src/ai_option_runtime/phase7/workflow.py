"""End-to-end historical advisory workflow terminating in local paper simulation."""

from __future__ import annotations

from datetime import datetime

from runtime.configuration import ConfigLoader
from runtime.monitoring import AuditLog, Metrics, Tracer
from runtime.schemas.authority import AuthorityClass, AuthorityContext
from runtime.schemas.evidence import EvidenceRef, Provenance
from runtime.schemas.phase7 import MarketEvidencePackage, MarketQuality, PaperOrderIntent, SimulationWorkflowResult

from ai_option_runtime.agents import AgentTask, build_agent_registry

from .experiments import ExperimentEvaluator
from .ledger import ShadowPortfolioLedger
from .manifests import Phase7ManifestRepository
from .market_data import MarketEvidencePipeline
from .providers import HistoricalFileProvider, MockCarryProvider, ProviderRegistry
from .reference_data import ReferenceDataService, TradingCalendarService
from .replay import HistoricalReplayEngine
from .simulation import PaperFillSimulator


class AdvisorySimulationWorkflow:
    def __init__(self) -> None:
        self.audit, self.metrics, self.tracer = AuditLog(), Metrics(), Tracer()
        self.loader = ConfigLoader()
        self.manifests = Phase7ManifestRepository(loader=self.loader)
        self.providers = ProviderRegistry.from_runtime(loader=self.loader, audit=self.audit)
        self.references = ReferenceDataService(loader=self.loader)
        self.calendar = TradingCalendarService(self.references)
        self.market_pipeline = MarketEvidencePipeline(self.references, self.calendar)
        self.historical = HistoricalFileProvider(self.providers)
        self.carry = MockCarryProvider(self.providers)
        self.replay_engine = HistoricalReplayEngine()
        self.agents = build_agent_registry(audit=self.audit, metrics=self.metrics, tracer=self.tracer)
        settings = self.loader.load("mock")
        self.specialist_policies = self.loader.load_registry(settings.registries.specialist_policies)

    @staticmethod
    def _evidence(raw) -> EvidenceRef:
        return EvidenceRef(evidence_id=raw.evidence_id, provenance=Provenance(source_id=raw.provider_id, location=f"{raw.dataset_id}:{raw.event_id}", content_hash=raw.raw_hash, source_version=raw.dataset_version, retrieved_at=raw.received_at, trust="synthetic-test-evidence"), claim_ids=(raw.event_id,), fresh=True)

    @staticmethod
    def _task(agent_id: str, operation: str, authority: AuthorityClass, payload: dict, *, now: datetime, correlation_id: str, causation_id: str, evidence: tuple[EvidenceRef, ...]) -> AgentTask:
        suffix = agent_id.lower().replace("agt-", "").replace("-", "_")
        message_id = f"msg:{correlation_id}:{suffix}"
        return AgentTask(request_id=f"req:{correlation_id}:{suffix}", message_id=message_id, correlation_id=correlation_id, causation_id=causation_id, delegation_id=f"del:{correlation_id}:{suffix}", tenant_id="simulation", run_id=f"run:{correlation_id}", task_id=f"task:{correlation_id}:{suffix}", recipient_agent_id=agent_id, operation=operation, objective="Execute the admitted Phase 7 synthetic advisory simulation step", authority_context=AuthorityContext(context_id=f"auth:{correlation_id}:{suffix}", tenant_id="simulation", principal_id="phase7-workflow", agent_id=agent_id, granted=frozenset({authority})), payload=payload, evidence=evidence, created_at=now)

    def run(self, experiment_id: str = "P7-EXP-001", version: str = "1.0.0") -> SimulationWorkflowResult:
        experiment = self.manifests.experiment(experiment_id, version)
        replay_manifest = self.manifests.replay(experiment.replay_id)
        dataset = self.manifests.dataset(experiment.expected_dataset_id)
        simulation_policy = self.manifests.simulation(experiment.simulation_policy_id)
        model_manifest = self.manifests.model(experiment.model_manifest_id)
        self.references.validate_dataset_versions(dataset)
        actual_versions = {"instrument_master": self.references.instrument_version, "contract_master": self.references.contract_version, "calendar": self.references.calendar_version}
        if experiment.expected_reference_versions != actual_versions:
            raise ValueError("experiment and runtime reference-data versions conflict")
        provider = self.providers.resolve(dataset.provider_id, dataset.provider_version)
        raw_events = self.historical.read(dataset)
        normalized = []

        def replay_step(frame):
            event = self.market_pipeline.normalize(frame.event, provider=provider, dataset=dataset, simulated_now=frame.simulated_clock)
            normalized.append(event)
            return {"event": event.model_dump(mode="json"), "random_draw": frame.random_draw}

        replay_result = self.replay_engine.run(replay_manifest, dataset, raw_events, replay_step)
        if replay_result.status != "COMPLETE" or not normalized:
            raise ValueError("historical replay did not complete")
        now = raw_events[-1].received_at
        package_status = "QUALIFIED" if any(item.quality == MarketQuality.QUALIFIED for item in normalized) else "GOOD"
        market_package = MarketEvidencePackage(package_id=f"market-package:{experiment.experiment_id}", dataset_id=dataset.dataset_id, dataset_version=dataset.version, provider_id=provider.provider_id, simulated_as_of=now, status=package_status, events=tuple(normalized), raw_evidence_ids=tuple(item.evidence_id for item in raw_events), raw_hashes=tuple(item.raw_hash for item in raw_events))
        bars = [(raw, item) for raw, item in zip(raw_events, normalized, strict=True) if item.data_class == "bar"]
        quotes = [(raw, item) for raw, item in zip(raw_events, normalized, strict=True) if item.data_class == "quote"]
        if len(bars) < 3 or not quotes:
            raise ValueError("workflow dataset lacks required bar or quote evidence")
        last_bar_raw, last_bar = bars[-1]
        quote_raw, quote = quotes[-1]
        bar_evidence = tuple(self._evidence(item[0]) for item in bars)
        last_evidence = (self._evidence(last_bar_raw),)
        quote_evidence = (self._evidence(quote_raw),)
        correlation_id = f"corr:{experiment.experiment_id}:{replay_result.reproducibility_hash[:12]}"
        results = {}

        market_task = self._task("AGT-MKT-001", "observe_market", AuthorityClass.OBSERVE, {"data_manifest": {"approved": True, "tenant_id": "simulation", "allowed_sources": [provider.provider_id], "allowed_fields": ["spot"], "max_age_seconds": provider.freshness_policy.max_age_seconds}, "requested_fields": ["spot"], "observations": [{"source_id": provider.provider_id, "instrument_id": last_bar.instrument_id, "field": "spot", "value": last_bar.values["close"], "event_time": last_bar.event_time.isoformat()}]}, now=now, correlation_id=correlation_id, causation_id="replay:complete", evidence=last_evidence)
        results["market"] = self.agents["AGT-MKT-001"].execute(market_task)

        vol_task = self._task("AGT-VOL-001", "calculate_volatility", AuthorityClass.ADVISE, {"volatility_manifest": {"approved": True, "manifest_id": model_manifest["manifest_id"], "allowed_methods": ["realized_close_to_close"], "annualization": 252, "method_versions": {"realized_close_to_close": "reference-1"}}, "calculations": [{"calculation_id": "workflow-realized", "method": "realized_close_to_close", "prices": [item.values["close"] for _, item in bars]}]}, now=now, correlation_id=correlation_id, causation_id=market_task.message_id, evidence=bar_evidence)
        results["volatility"] = self.agents["AGT-VOL-001"].execute(vol_task)

        contract = self.references.contract("CON-XYZ-C100", version=dataset.contract_master_version, as_of=now)
        carry = self.carry.snapshot(contract.underlying_id, as_of=now)
        time_years = self.calendar.time_to_expiry_years(contract, as_of=now)
        greeks_task = self._task("AGT-GRK-001", "calculate_greeks", AuthorityClass.ADVISE, {"model_manifest": {"approved": True, "manifest_id": model_manifest["manifest_id"], "allowed_models": ["BSM"], "model_version": "reference-1"}, "instruments": [{"instrument_id": contract.instrument_id, "contract_id": contract.contract_id, "exercise_style": contract.exercise_style, "spot": last_bar.values["close"], "strike": contract.strike, "time_years": time_years, "volatility": 0.2, "rate": carry.rate, "dividend_yield": carry.dividend_yield, "option_type": contract.option_type, "quantity": 1, "multiplier": contract.multiplier}]}, now=now, correlation_id=correlation_id, causation_id=vol_task.message_id, evidence=quote_evidence)
        results["greeks"] = self.agents["AGT-GRK-001"].execute(greeks_task)

        strategy_manifest = dict(self.specialist_policies["strategy_manifest"])
        strategy_task = self._task("AGT-STR-001", "compare_strategies", AuthorityClass.ADVISE, {"strategy_manifest": strategy_manifest, "constraints": {"max_loss": 1000.0}, "candidates": [{"strategy_id": "defined-risk-call", "name": "Synthetic defined-risk call", "metrics": {"fit": 0.8, "max_loss": 610.0}, "evidence_status": "CURRENT", "trade_offs": ["premium at risk"]}]}, now=now, correlation_id=correlation_id, causation_id=greeks_task.message_id, evidence=quote_evidence)
        results["strategy"] = self.agents["AGT-STR-001"].execute(strategy_task)

        risk_task = self._task("AGT-RSK-001", "validate_risk", AuthorityClass.VALIDATE, {"risk_policy": dict(self.specialist_policies["risk_policy"]), "proposal": {"proposal_id": f"proposal:{experiment.experiment_id}", "proposal_version": "1.0.0", "tenant_id": "simulation", "risk_metrics": {"max_loss": 610.0, "capital_required": 610.0}}}, now=now, correlation_id=correlation_id, causation_id=strategy_task.message_id, evidence=quote_evidence)
        results["risk"] = self.agents["AGT-RSK-001"].execute(risk_task)

        planning_task = self._task("AGT-PLN-001", "build_trade_plan", AuthorityClass.PLAN, {"planning_manifest": dict(self.specialist_policies["planning_manifest"]), "strategy_result": results["strategy"].data, "risk_result": results["risk"].data, "plan_id": f"plan:{experiment.experiment_id}", "selected_contracts": [{"instrument_id": contract.instrument_id, "contract_id": contract.contract_id, "side": "BUY", "quantity": 1, "ratio": 1, "multiplier": contract.multiplier, "limit_price": 6.10}], "rules": {"entry": "simulated limit only", "exit": "simulation horizon", "invalidation": "Risk or Portfolio gate changes"}, "capital_required": 610.0, "margin_required": 610.0, "greeks_impact": results["greeks"].data.get("aggregate_position_greeks", {}), "projected_concentration": 0.01, "order_intent": {"order_type": "LIMIT"}}, now=now, correlation_id=correlation_id, causation_id=risk_task.message_id, evidence=quote_evidence)
        results["planner"] = self.agents["AGT-PLN-001"].execute(planning_task)

        portfolio_policy = dict(self.specialist_policies["portfolio_policy"])
        portfolio_policy["tenant_id"] = "simulation"
        portfolio_task = self._task("AGT-PRT-001", "validate_portfolio", AuthorityClass.VALIDATE, {"portfolio_policy": portfolio_policy, "portfolio_snapshot": {"tenant_id": "simulation", "snapshot_id": f"shadow-before:{experiment.experiment_id}", "version": "1.0.0", "freshness": "CURRENT", "cash": experiment.initial_shadow_cash, "margin_used": 0.0, "greeks": {}}, "trade_plan": results["planner"].data}, now=now, correlation_id=correlation_id, causation_id=planning_task.message_id, evidence=quote_evidence)
        results["portfolio"] = self.agents["AGT-PRT-001"].execute(portfolio_task)

        intent = PaperOrderIntent(paper_order_id=f"paper:{experiment.experiment_id}", correlation_id=correlation_id, causation_id=f"plan:{experiment.experiment_id}", created_at=now, instrument_id=contract.instrument_id, contract_id=contract.contract_id, side="BUY", quantity=1, multiplier=contract.multiplier, limit_price=6.10, risk_result_id=results["risk"].result_id, portfolio_result_id=results["portfolio"].result_id)
        simulator = PaperFillSimulator(simulation_policy, audit=self.audit)
        fill = simulator.simulate(intent, trade_plan=results["planner"].data, risk_result=results["risk"], risk_evaluated_at=now, portfolio_result=results["portfolio"], portfolio_evaluated_at=now, market_event=quote, simulated_now=now)
        ledger = ShadowPortfolioLedger(initial_cash=experiment.initial_shadow_cash, audit=self.audit)
        ledger.append_fill(intent, fill)
        shadow = ledger.reconstruct(marks={contract.instrument_id: (quote.values["bid"] + quote.values["ask"]) / 2})
        evaluation = ExperimentEvaluator().evaluate(experiment, replay=replay_result, fill=fill, shadow=shadow, agent_results=results)
        self.metrics.increment("phase7_workflows_total", status=evaluation.status)
        self.audit.append(tenant_id="simulation", actor_id="phase7-workflow", action="workflow.complete", target_id=experiment.experiment_id, outcome=evaluation.status, details={"replay_hash": replay_result.reproducibility_hash, "ledger_hash": shadow.ledger_hash, "execution_status": evaluation.execution_status})
        return SimulationWorkflowResult(workflow_id=f"workflow:{experiment.experiment_id}", experiment_id=experiment.experiment_id, correlation_id=correlation_id, dataset_id=dataset.dataset_id, dataset_version=dataset.version, dataset_hash=dataset.content_hash, reference_versions=actual_versions, replay=replay_result, market_evidence=market_package, agent_results=results, paper_fill=fill, shadow_portfolio=shadow, evaluation=evaluation, warnings=evaluation.warnings)
