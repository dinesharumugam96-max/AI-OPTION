"""Run the Phase 7 Mermaid-aligned copilot locally."""
from __future__ import annotations

import json
import sys
from langchain_core.messages import HumanMessage
from ai_option_runtime.mermaid_copilot_graph import graph

def main() -> int:
    request = " ".join(sys.argv[1:]).strip()
    if not request:
        print('Usage: python -m scripts.run_mermaid_copilot "your request"')
        return 2
    result = graph.invoke({"messages": [HumanMessage(content=request)]})
    print(result.get("user_response", "No response returned."))
    print("\n--- RUN STATUS ---")
    print(json.dumps({
        "status": result.get("status"),
        "execution_status": result.get("execution_status"),
        "broker_transmission_status": result.get("broker_transmission_status"),
        "mutation_status": result.get("mutation_status"),
    }, indent=2))
    return 0 if result.get("status") == "COMPLETE" else 1

if __name__ == "__main__":
    raise SystemExit(main())
