# Demo Script

Use this flow for a short GitHub or stakeholder walkthrough.

1. Open `README.md` and describe the problem: campaigns fail when planning, creative, activation, and measurement are disconnected.
2. Show `examples/product-launch.json` as the campaign brief.
3. Run:

   ```powershell
   python -m agentic_campaign_orchestrator.cli plan examples/product-launch.json
   ```

4. Point out that each task has an owner, priority, launch window, dependency list, and acceptance check.
5. Open `docs/architecture.md` and explain how the prototype can grow into a dashboard or automation backend.
