# RuleZero Sims — Motion-Only Vision Evolutionary Simulator (RZ-01)

Zero-dependency **Python 3** evolutionary predator-prey simulation accompanying **RuleZero Sims Episode 01**: *"I Made the Prey Invisible Until It Moves (500-Gen AI Evolution)"*.

- **Watch RZ-01 on YouTube:** [https://youtu.be/TRnA49kZXNg](https://youtu.be/TRnA49kZXNg)
- **Interactive Browser Replay & Telemetry:** [https://rulezerosims.pages.dev/experiments/rz-01-motion-only-vision/](https://rulezerosims.pages.dev/experiments/rz-01-motion-only-vision/)
- **Full Season-1 Simulation Lab Kit (Multi-Arena Engine, 4K Render Scripts & Notebooks):** [https://rulezerosims.pages.dev/kit/](https://rulezerosims.pages.dev/kit/)

## Quickstart (0 External Dependencies)

```bash
python3 sim.py
python3 -m unittest test_sim.py
```

## Emergent Rules

1. **Motion-Only Vision:** When prey velocity drops below `MOTION_THRESHOLD = 0.08`, the predator loses visual lock and only moves toward the last seen coordinate.
2. **Competing Objectives:** Prey must survive `160` steps while collecting `10` energy orbs (`+28` fitness each).
3. **Emergent Archetypes:** Evolution discovers both **Ghost (Freeze-Burst)** agents and aggressive **Speedrunner** blitz agents depending on predator speed and orb density.

Licensed under **MIT** · Built by **[RuleZero Sims](https://rulezerosims.pages.dev/)** (@RuleZeroSims).
