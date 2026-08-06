"""P6-004: manifest-bound strategy comparison and suitability assessment."""

from typing import Any

from runtime.schemas.authority import AuthorityClass

from .base import AgentRuntime
from .models import AgentTask


class StrategyAgent(AgentRuntime):
    agent_id = "AGT-STR-001"
    prompt_id = "STRATEGY-PROMPT"
    output_contract = "STR-OUT-STRATEGY-RESULT"
    error_contract = "STR-OUT-ERROR"
    cancellation_contract = "STR-OUT-CANCELLATION"
    required_authority = AuthorityClass.ADVISE
    operations = frozenset({"compare_strategies"})

    def handle(self, task: AgentTask):
        manifest = task.payload.get("strategy_manifest")
        candidates = task.payload.get("candidates")
        if not isinstance(manifest, dict) or manifest.get("approved") is not True:
            return self.rejected(task, "approved Strategy Manifest required")
        if manifest.get("tenant_id") not in {None, task.tenant_id}:
            raise PermissionError("Strategy Manifest tenant mismatch")
        if not isinstance(candidates, list) or not candidates:
            raise ValueError("at least one strategy candidate is required")
        allowed = set(map(str, manifest.get("allowed_strategy_ids", [])))
        weights = manifest.get("ranking_weights", {})
        if not isinstance(weights, dict):
            raise TypeError("ranking_weights must be an object")
        constraints = task.payload.get("constraints", {})
        records: list[dict[str, Any]] = []
        eligible: list[dict[str, Any]] = []
        for candidate in candidates:
            if not isinstance(candidate, dict):
                raise TypeError("candidate must be an object")
            strategy_id = str(candidate.get("strategy_id", ""))
            metrics = candidate.get("metrics", {})
            contraindications: list[str] = []
            if allowed and strategy_id not in allowed:
                contraindications.append("not admitted by Strategy Manifest")
            max_loss_limit = constraints.get("max_loss")
            if max_loss_limit is not None and metrics.get("max_loss") is not None and float(metrics["max_loss"]) > float(max_loss_limit):
                contraindications.append("maximum loss exceeds delegated constraint")
            if candidate.get("evidence_status") in {"STALE", "MISSING", "CONFLICTING"}:
                contraindications.append(f"evidence status is {candidate['evidence_status']}")
            missing_metrics = [name for name in weights if name not in metrics]
            if missing_metrics:
                contraindications.append(f"missing ranking metrics: {', '.join(sorted(missing_metrics))}")
            score = None
            if weights and not missing_metrics:
                score = sum(float(metrics[name]) * float(weight) for name, weight in weights.items())
            record = {
                "strategy_id": strategy_id,
                "name": candidate.get("name", strategy_id),
                "objective_fit": candidate.get("objective_fit"),
                "metrics": metrics,
                "trade_offs": list(candidate.get("trade_offs", [])),
                "required_market_conditions": list(candidate.get("required_market_conditions", [])),
                "contraindications": contraindications,
                "advisory_score": score,
                "eligibility": "ELIGIBLE" if not contraindications else "INELIGIBLE",
            }
            records.append(record)
            if not contraindications:
                eligible.append(record)
        ranked = sorted(eligible, key=lambda item: (-(item["advisory_score"] if item["advisory_score"] is not None else 0.0), item["strategy_id"]))
        data = {
            "strategy_status": "NO_ELIGIBLE_CANDIDATE" if not ranked else "ADVISORY_COMPARISON",
            "normalized_objective": task.payload.get("objective", task.objective),
            "candidate_records": records,
            "ranking": [{"rank": index + 1, "strategy_id": item["strategy_id"], "score": item["advisory_score"]} for index, item in enumerate(ranked)],
            "ranking_method": "MANIFEST_WEIGHTED" if weights else "UNSCORED_ELIGIBLE_ORDER",
            "risk_validation_status": "NOT_PERFORMED",
            "trade_plan_status": "NOT_CREATED",
            "downstream_restrictions": ["Advisory comparison only", "Risk validation required", "No contract, quantity, entry, exit, portfolio, or execution decision"],
        }
        if not ranked:
            return self.partial(task, data, missing=("eligible strategy candidate",))
        warnings = ("Ranking is advisory and not Risk approval.",)
        return self.complete(task, data, warnings=warnings)
