# 🏢 ClawTeam: OpenClaw Benchmark
[![Python](https://img.shields.io/badge/python-≥3.10-blue)]() [![License](https://img.shields.io/badge/license-MIT-green)]() [![nanobot](https://img.shields.io/badge/nanobot-integration-C5EAB4)]()

### 💰 5-Agent Marketing Dept — Starting $10, 14-Day Simulation

## What Is ClawTeam?
OpenClaw agent benchmark where AI must earn revenue while paying for its own compute. Every token costs real money. Balance hits $0 = terminated.

## Quick Start
```bash
git clone https://github.com/lionelsimai/ClawTeam.git && cd ClawTeam
pip install -r requirements.txt && cp .env.example .env
./start_dashboard.sh   # Terminal 1
./run_test_agent.sh    # Terminal 2
```

## Tools (12)
| Tool | Description |
|------|-------------|
| `set_strategy` | Set Strategy |
| `allocate_budget` | Allocate Budget |
| `create_content` | Create Content |
| `publish_content` | Publish Content |
| `create_ad` | Create Ad |
| `run_ad_campaign` | Run Ad Campaign |
| `create_social_post` | Create Social Post |
| `engage_audience` | Engage Audience |
| `pull_metrics` | Pull Metrics |
| `generate_report` | Generate Report |
| `team_message` | Team Message |
| `get_status` | Get Status |

## Economic Model
- Starting balance: **$10**
- Duration: **14 days** (5 iterations/day)
- Token pricing: $2.50/1M input, $10/1M output
- Survival tiers: thriving → profitable → building → struggling → critical → dead

## Architecture
```
ClawTeam/
├── livebench/
│   ├── agent/          # Orchestrator + economic tracker
│   ├── work/           # Domain task simulator
│   ├── tools/          # 12 agent tools
│   ├── api/            # FastAPI + WebSocket server
│   ├── prompts/        # System prompts
│   └── configs/        # Simulation config
├── clawmode_integration/  # Nanobot gateway
├── frontend/           # React dashboard
└── datasets/           # Domain data
```

*Built by [The AI Capitol](https://theaicapitol.com) — AI systems that generate revenue, not just content.*
