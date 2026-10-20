# AI_MCP — AI-OPTION MCP Server

AI_MCP exposes selected AI-OPTION capabilities through the Model Context Protocol (MCP).
It is an integration layer over the existing runtime, not a replacement for LangGraph.

## Tools exposed

- `search_trading_knowledge(query, result_count)`: query the approved knowledge snapshot and return evidence.
- `explain_option_type(option_type)`: educational CE/PE explanation with explicitly illustrative NIFTY numbers.
- `get_supported_strategy_profile(strategy)`: return a supported strategy profile and its documented risk/source metadata.
- `run_admitted_paper_simulation(experiment_id, version)`: run the repository's synthetic Phase 7 replay/paper simulation.

No tool places broker orders, uses real execution, or mutates a real portfolio. Knowledge retrieval uses the repository's approved local corpus. The current retrieval embedder is the runtime's deterministic hashing embedder, not a production semantic embedding service.

## Prerequisites

- Docker Desktop with Docker Compose.
- A local clone of this repository on branch `feature/ai-mcp-docker-chatgpt`.

## Run locally in Docker

From the repository root:

```powershell
docker compose -f docker-compose.mcp.yml build
docker compose -f docker-compose.mcp.yml up -d
docker compose -f docker-compose.mcp.yml logs -f ai-mcp
```

The MCP Streamable HTTP endpoint is:

```text
http://127.0.0.1:8000/mcp
```

The server is intentionally bound to localhost and has no independent authentication layer in this development configuration. Do not change the port binding to `0.0.0.0:8000:8000` or expose it to the public Internet.

Stop it:

```powershell
docker compose -f docker-compose.mcp.yml down
```

## Test with MCP Inspector

With the container running, launch MCP Inspector and connect using Streamable HTTP to `http://127.0.0.1:8000/mcp`:

```powershell
npx -y @modelcontextprotocol/inspector
```

Check that the four tools are listed. Test each tool with both valid and invalid inputs. The simulation tool should report no broker transmission and no real portfolio mutation.

## Connect ChatGPT as the app named AI_MCP

ChatGPT cannot reach `localhost` on your PC directly. Use a supported Secure MCP Tunnel for a local/private server, or deploy behind a publicly reachable HTTPS endpoint with suitable authentication. Do not expose this unauthenticated development container publicly.

1. Confirm your ChatGPT plan/workspace supports custom MCP apps and your account has permission to create one. Availability varies by plan and workspace; some plans only support read/fetch tools.
2. Start the local Docker container.
3. Use a supported Secure MCP Tunnel to connect the private MCP endpoint without publishing your PC's port. Configure the tunnel to forward to `http://127.0.0.1:8000/mcp` (follow the tunnel product's current setup instructions).
4. In ChatGPT, open **Settings → Apps** or the workspace's **Apps/Plugins** area, choose to create/add a custom MCP app, and set the display name to **AI_MCP**.
5. Choose the tunnel connection (or your secured public HTTPS endpoint), configure authentication as required, then scan/discover the tools and test them.
6. Save the app. Start a new chat and select/mention **AI_MCP** for the message. ChatGPT may require workspace-admin approval or a supported paid/workspace plan.

The repository change cannot activate an app inside your ChatGPT account automatically. You must complete the UI connection and any required permissions yourself.

## Environment and secrets

This development server does not require an OpenAI API key to serve these tools. Do not copy `.env`, API keys, tokens, or other credentials into the image or Git. The Docker build excludes `.env` files.

## Troubleshooting

- **No tools appear:** confirm endpoint ends in `/mcp`, choose Streamable HTTP, and check `docker compose ... logs`.
- **Knowledge tool reports unavailable:** check that `knowledge_base/source_manifest.json` is present and approved, and that the source paths listed in it are included in the repository image.
- **Simulation fails:** check the experiment/replay/dataset manifests and reference-data versions; failures are returned fail-closed.
- **ChatGPT cannot connect to localhost:** expected; use a supported secure tunnel or a secured HTTPS deployment.
