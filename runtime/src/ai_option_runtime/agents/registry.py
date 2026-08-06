"""Construct one shared-observability registry for all eleven agents."""

from runtime.monitoring import AuditLog, Metrics, Tracer
from runtime.prompts import PromptRegistry
from runtime.retrieval import RetrievalPipeline

from .chief import ChiefAgent
from .greeks import GreeksAgent
from .knowledge import KnowledgeAgent
from .learning import LearningAgent
from .market import MarketAgent
from .portfolio import PortfolioAgent
from .research import ResearchAgent, ResearchProvider
from .risk import RiskAgent
from .strategy import StrategyAgent
from .trade_planner import TradePlannerAgent
from .volatility import VolatilityAgent


def build_agent_registry(*, retrieval: RetrievalPipeline | None = None, research_provider: ResearchProvider | None = None, prompts: PromptRegistry | None = None, audit: AuditLog | None = None, metrics: Metrics | None = None, tracer: Tracer | None = None):
    shared = {"prompts": prompts or PromptRegistry(), "audit": audit or AuditLog(), "metrics": metrics or Metrics(), "tracer": tracer or Tracer()}
    specialists = {
        "AGT-KNW-001": KnowledgeAgent(retrieval=retrieval, **shared),
        "AGT-MKT-001": MarketAgent(**shared),
        "AGT-STR-001": StrategyAgent(**shared),
        "AGT-GRK-001": GreeksAgent(**shared),
        "AGT-VOL-001": VolatilityAgent(**shared),
        "AGT-RSK-001": RiskAgent(**shared),
        "AGT-PLN-001": TradePlannerAgent(**shared),
        "AGT-PRT-001": PortfolioAgent(**shared),
        "AGT-LRN-001": LearningAgent(retrieval=retrieval, **shared),
        "AGT-RES-001": ResearchAgent(provider=research_provider, **shared),
    }
    return {"AGT-CHIEF-001": ChiefAgent(specialists=specialists, **shared), **specialists}
