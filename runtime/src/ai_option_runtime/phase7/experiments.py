"""Experiment evaluation and simulation-only reporting."""

from __future__ import annotations

from runtime.schemas.identity import new_id
from runtime.schemas.phase7 import EvaluationResult, ExperimentManifest, PaperFill, ReplayRunResult, ShadowPortfolioState
from runtime.schemas.results import AgentResult, ResultStatus


class ExperimentEvaluator:
    def evaluate(self, experiment: ExperimentManifest, *, replay: ReplayRunResult, fill: PaperFill, shadow: ShadowPortfolioState, agent_results: dict[str, AgentResult]) -> EvaluationResult:
        risk = agent_results.get("risk")
        portfolio = agent_results.get("portfolio")
        all_complete = all(item.status == ResultStatus.COMPLETE for item in agent_results.values())
        risk_decision = "MISSING" if risk is None else str(risk.data.get("risk_decision", "MISSING"))
        portfolio_decision = "MISSING" if portfolio is None else str(portfolio.data.get("compatibility_decision", "MISSING"))
        gates_pass = risk_decision in {"PASS", "PASS_WITH_WARNINGS"} and portfolio_decision in {"COMPATIBLE", "COMPATIBLE_WITH_WARNINGS"}
        simulation_pass = fill.status in {"FILLED", "PARTIAL_FILL", "ACCEPTED"} and fill.broker_transmission_status == "NOT_SENT_TO_BROKER" and fill.execution_status == "NOT_AN_EXECUTION"
        passed = replay.status == "COMPLETE" and replay.no_lookahead_status == "PASS" and all_complete and gates_pass and simulation_pass
        warnings = tuple(dict.fromkeys(warning for result in agent_results.values() for warning in result.warnings))
        gaps = () if passed else tuple(name for name, condition in (("complete replay", replay.status == "COMPLETE"), ("complete agent chain", all_complete), ("Risk and Portfolio gates", gates_pass), ("admitted simulation outcome", simulation_pass)) if not condition)
        metrics = {
            "processed_events": len(replay.processed_event_ids),
            "replay_checkpoints": len(replay.checkpoints),
            "filled_quantity": fill.filled_quantity,
            "fees": fill.fees,
            "taxes": fill.taxes,
            "shadow_cash": shadow.cash,
            "shadow_market_value": shadow.market_value,
            "simulated_pnl": shadow.simulated_pnl,
            "risk_decision": risk_decision,
            "portfolio_decision": portfolio_decision,
            "no_broker": True,
            "no_real_order": True,
            "no_real_portfolio_mutation": True,
            "no_execution": True,
        }
        return EvaluationResult(evaluation_id=new_id("evaluation"), experiment_id=experiment.experiment_id, status="PASS" if passed else "FAIL", metrics=metrics, replay_reproducibility_hash=replay.reproducibility_hash, ledger_hash=shadow.ledger_hash, warnings=warnings, gaps=gaps)
