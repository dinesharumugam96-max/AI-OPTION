# Agent Authority Matrix

> **Document ID:** AGT-AUTH-MTX-001  
> **Document Name:** Agent Authority Matrix  
> **Version:** v0.1.0  
> **Status:** Draft  
> **Scope:** Static Phase 4 authority-architecture review of the documented agent packages  
> **Review posture:** Documentation-only. No runtime implementation, tool registry, live-market access, broker integration, execution pathway, or approved policy rollout is claimed.  
> **Primary evidence basis:** [Agent_Framework/README.md](../Agent_Framework/README.md), [Agent_Framework/AGENT_ARCHITECTURE.md](../Agent_Framework/AGENT_ARCHITECTURE.md), [Agent_Framework/AGENT_PRIORITY.md](../Agent_Framework/AGENT_PRIORITY.md), and the agent package specifications under [agents](.)

---

## 1. Purpose

This document consolidates the repository’s Phase 4 authority evidence for the documented agents. Its purpose is review and governance traceability rather than runtime validation. It records which authority classes are explicitly assigned, explicitly prohibited, narrowed by scope, or in conflict between the framework and an agent package.

## 2. Review Boundaries

This review is limited to repository evidence and the Wave 1 authority model. It does not infer:

- live execution capability;
- actual tool grants;
- runtime authz decisions;
- broker connectivity;
- policy approval or production freeze status.

## 3. Authority Status Vocabulary

- **ASSIGNED** — The repository explicitly assigns the authority class to the agent.
- **PROHIBITED** — The repository explicitly bars the authority class.
- **LIMITED** — The repository explicitly narrows the authority class to a bounded scope.
- **CONFLICTING** — The framework authority matrix and the agent package differ on the same authority class.
- **DEFERRED** — The repository explicitly defers the authority assignment to a later phase.
- **NOT_APPLICABLE** — The authority class is out of scope for the documented role.

## 4. Evidence Inventory

The matrix below is grounded in the following repository sources:

- [Agent_Framework/AGENT_ARCHITECTURE.md](../Agent_Framework/AGENT_ARCHITECTURE.md)
- [Agent_Framework/AGENT_PRIORITY.md](../Agent_Framework/AGENT_PRIORITY.md)
- [agents/Chief_Agent/AGENT_SPEC.md](Chief_Agent/AGENT_SPEC.md)
- [agents/Knowledge_Agent/AGENT_SPEC.md](Knowledge_Agent/AGENT_SPEC.md)
- [agents/Market_Agent/AGENT_SPEC.md](Market_Agent/AGENT_SPEC.md)
- [agents/Strategy_Agent/AGENT_SPEC.md](Strategy_Agent/AGENT_SPEC.md)
- [agents/Greeks_Agent/AGENT_SPEC.md](Greeks_Agent/AGENT_SPEC.md)
- [agents/Volatility_Agent/AGENT_SPEC.md](Volatility_Agent/AGENT_SPEC.md)
- [agents/Risk_Agent/AGENT_SPEC.md](Risk_Agent/AGENT_SPEC.md)
- [agents/Trade_Planner_Agent/AGENT_SPEC.md](Trade_Planner_Agent/AGENT_SPEC.md)
- [agents/Portfolio_Agent/AGENT_SPEC.md](Portfolio_Agent/AGENT_SPEC.md)
- [agents/Learning_Agent/AGENT_SPEC.md](Learning_Agent/AGENT_SPEC.md)
- [agents/Research_Agent/AGENT_SPEC.md](Research_Agent/AGENT_SPEC.md)

## 5. Executive Summary

The repository’s framework documents establish a stable authority ceiling for the Phase 4 agent set. The dominant pattern is:

- **Chief** owns orchestration and synthesis;
- **specialist agents** hold bounded observe/advice authority;
- **Risk** holds validation authority;
- **Trade Planner** holds planning authority;
- **Portfolio** holds compatibility validation authority;
- **no Phase 4 agent is granted execution authority**.

The principal review caveats are the documented conflicts between the framework authority matrix and some package-level authority statements, especially for **Risk**, **Trade Planner**, and **Learning**. Those conflicts are preserved here as review findings rather than silently resolved.

## 6. Cross-Agent Authority Matrix

| Agent | Observe | Advise | Plan | Validate | Orchestrate | Propose Write | Execute | Review note |
|---|---|---|---|---|---|---|---|---|
| Chief Agent | ASSIGNED | ASSIGNED | PROHIBITED | PROHIBITED | ASSIGNED | PROHIBITED | PROHIBITED | Central orchestration and synthesis boundary; no execution authority. |
| Knowledge Agent | ASSIGNED | ASSIGNED | PROHIBITED | PROHIBITED | PROHIBITED | PROHIBITED | PROHIBITED | Read-only knowledge retrieval with provenance and no mutation authority. |
| Market Agent | ASSIGNED | ASSIGNED | PROHIBITED | PROHIBITED | PROHIBITED | PROHIBITED | PROHIBITED | Bounded market observation and evidence presentation only. |
| Strategy Agent | ASSIGNED | ASSIGNED | PROHIBITED | PROHIBITED | PROHIBITED | PROHIBITED | PROHIBITED | Advisory strategy analysis only; no Risk or execution authority. |
| Greeks Agent | ASSIGNED | ASSIGNED | PROHIBITED | PROHIBITED | PROHIBITED | PROHIBITED | PROHIBITED | Sensitivity analysis with no plan or execution authority. |
| Volatility Agent | ASSIGNED | ASSIGNED | PROHIBITED | PROHIBITED | PROHIBITED | PROHIBITED | PROHIBITED | Advisory volatility analysis only. |
| Risk Agent | ASSIGNED | CONFLICTING | PROHIBITED | ASSIGNED | PROHIBITED | PROHIBITED | PROHIBITED | The package permits advisory explanation, while the framework matrix omits Advise. Validation remains explicit. |
| Trade Planner Agent | ASSIGNED | ASSIGNED | ASSIGNED | PROHIBITED | PROHIBITED | CONFLICTING | PROHIBITED | The package prohibits propose-write while the framework matrix assigns it; planning authority is explicit. |
| Portfolio Agent | ASSIGNED | ASSIGNED | PROHIBITED | ASSIGNED | PROHIBITED | PROHIBITED | PROHIBITED | Read-only compatibility review and validation only. |
| Learning Agent | ASSIGNED | ASSIGNED | PROHIBITED | PROHIBITED | PROHIBITED | CONFLICTING | PROHIBITED | The package narrows the role to observe/advice only, while the framework matrix assigns propose-write. |
| Research Agent | ASSIGNED | ASSIGNED | PROHIBITED | PROHIBITED | PROHIBITED | PROHIBITED | PROHIBITED | Bounded research and evidence packaging only. |

## 7. Agent-by-Agent Review Notes

### Chief Agent

- The framework assigns **Observe**, **Advise**, and **Orchestrate**.
- The package explicitly excludes plan, validation, propose-write, and execution authority.
- This is the only documented agent with orchestration authority.

### Knowledge Agent

- The package is consistent with the framework ceiling: **Observe** and **Advise** only.
- It explicitly excludes knowledge mutation, planning, validation, routing, and execution.

### Market Agent

- The package is consistent with the framework ceiling: **Observe** and **Advise** only.
- It explicitly excludes strategy ownership, validation authority, writes, and execution.

### Strategy Agent

- The package is consistent with the framework ceiling: **Observe** and **Advise** only.
- It explicitly excludes Risk validation, planning, writes, and execution.

### Greeks Agent

- The package is consistent with the framework ceiling: **Observe** and **Advise** only.
- It explicitly excludes strategy selection and execution.

### Volatility Agent

- The package is consistent with the framework ceiling: **Observe** and **Advise** only.
- It explicitly excludes final strategy choice and execution.

### Risk Agent

- The framework matrix assigns **Validate** and excludes **Advise**.
- The package assigns a bounded **Advise** role for explanation and result transport while preserving independent validation.
- This is recorded as **CONFLICTING** because the repository contains both interpretations.

### Trade Planner Agent

- The framework matrix assigns **Plan** and **Propose Write**.
- The package assigns **Plan** but explicitly prohibits **Propose Write** in its own authority section.
- This is recorded as **CONFLICTING** for the propose-write class.

### Portfolio Agent

- The package is consistent with the framework ceiling: **Observe**, **Advise**, and **Validate**.
- It explicitly excludes orchestration, planning, propose-write, and execution authority.

### Learning Agent

- The framework matrix assigns **Propose Write**.
- The package narrows the agent to **Observe** and **Advise** only and explicitly prohibits propose-write.
- This is recorded as **CONFLICTING** and should be reconciled by the framework owner.

### Research Agent

- The package is consistent with the framework ceiling: **Observe** and **Advise** only.
- It explicitly excludes approval, promotion, planning, validation, and execution authority.

## 8. Cross-Cutting Observations

1. **No Phase 4 agent is granted execution authority.**
   - This is consistent across the framework matrix and the agent packages.

2. **Orchestration authority is singular.**
   - Only the Chief Agent is documented with **Orchestrate** authority.

3. **Validation authority is specialized.**
   - Risk Agent holds validation authority for risk and mandatory policy controls.
   - Portfolio Agent holds validation authority for portfolio compatibility only.

4. **Planning authority is specialized.**
   - Trade Planner Agent is the only documented agent with explicit **Plan** authority.

5. **Propose-write authority is the most inconsistent area in the current draft evidence.**
   - The framework matrix assigns it to Trade Planner and Learning.
   - The packages for those agents narrow or prohibit it, producing explicit review conflicts.

## 9. Validation Notes

- This matrix is a static repository review artifact.
- It records the documented authority posture rather than proving runtime permissions or production readiness.
- Where the repository evidence conflicts, the matrix preserves the conflict as a governance review finding.
