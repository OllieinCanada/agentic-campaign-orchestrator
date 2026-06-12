# Architecture

Agentic Campaign Orchestrator separates campaign planning into three simple layers.

## Brief Layer

The brief captures the business intent: audience, offer, objective, channels, constraints, and success metrics. It is intentionally structured so it can later come from a web form, CRM, spreadsheet, or API.

## Planning Layer

The planner turns a brief into work owned by specialist agents:

- Strategy Agent: campaign promise and positioning.
- Analytics Agent: metrics, tracking, and review cadence.
- Creative Agent: landing page and conversion assets.
- Lifecycle Agent: email and nurture sequence.
- Conversation Agent: SMS and follow-up flow.
- Growth Agent: paid acquisition tests.
- QA Agent: launch readiness.

## Execution Layer

The current prototype prints a plan. A production version would connect each task to tools such as project management, content generation, ad platforms, CRM workflows, and reporting dashboards.

## Design Principles

- Keep the brief human-readable.
- Make dependencies explicit.
- Prefer measurable acceptance checks.
- Treat launch readiness as a first-class output.
- Leave room for human approval at high-impact steps.
