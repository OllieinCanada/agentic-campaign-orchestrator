# Agentic Campaign Orchestrator

Agentic Campaign Orchestrator is a lightweight prototype for planning multi-channel marketing campaigns with agent-style coordination. It turns a structured campaign brief into a prioritized execution plan across strategy, creative, channel activation, QA, and reporting.

The project is designed as a clear foundation for a larger agentic workflow system: small enough to understand quickly, but organized around the same responsibilities a production campaign team would need.

## Why It Matters

Modern campaigns often break down because strategy, creative, launch operations, and measurement live in separate tools. This project models those moving parts as coordinated workstreams so a campaign can move from brief to launch plan with less manual handoff.

## Highlights

- Converts a campaign brief into a sequenced launch plan.
- Scores tasks by impact, effort, and urgency.
- Assigns each task to a specialist campaign agent.
- Produces a readable timeline with dependencies and acceptance checks.
- Ships with tests, examples, and a ready-to-enable GitHub Actions CI template.

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
aco plan examples/product-launch.json
```

You can also run the package without installing:

```powershell
python -m agentic_campaign_orchestrator.cli plan examples/product-launch.json
```

## Example Output

```text
Campaign: MyAIPA Launch Sprint
Objective: Convert qualified service businesses into booked discovery calls.

1. Strategy Agent - Define campaign promise
   Priority: 96 | Window: Day 1
   Acceptance: Message connects target pain, offer, and proof.

2. Creative Agent - Draft landing page narrative
   Priority: 89 | Window: Days 1-2
   Acceptance: Page includes hero, offer, proof, CTA, and FAQ sections.
```

## Campaign Brief Format

Briefs are JSON files with this shape:

```json
{
  "name": "MyAIPA Launch Sprint",
  "objective": "Convert qualified service businesses into booked discovery calls.",
  "audience": "Local service business owners",
  "offer": "AI phone assistant that answers calls and follows up automatically",
  "channels": ["landing_page", "email", "sms", "paid_social"],
  "constraints": ["launch in 10 days", "small creative team"],
  "success_metrics": ["booked calls", "cost per lead", "reply rate"]
}
```

## Project Structure

```text
.
├── src/agentic_campaign_orchestrator/
│   ├── cli.py
│   ├── models.py
│   └── planner.py
├── examples/
├── tests/
├── docs/
└── docs/github-actions-ci-template.yml
```

## Roadmap

- Add persistent campaign memory and reusable campaign templates.
- Integrate content generation and approval workflows.
- Add channel-specific exporters for email, SMS, paid social, and landing pages.
- Support live performance feedback loops.
- Add a simple web dashboard for launch readiness and reporting.

## License

MIT License. See [LICENSE](LICENSE).
