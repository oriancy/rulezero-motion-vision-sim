# RuleZero Sims — Motion-Only Vision Evolutionary Simulator (RZ-01)

[![I Made AI Prey Invisible When It Stops Moving](https://img.youtube.com/vi/TRnA49kZXNg/maxresdefault.jpg)](https://youtu.be/TRnA49kZXNg)

Zero-dependency **Python 3** evolutionary predator-prey simulation accompanying **RuleZero Sims Episode 01**: *[I Made AI Prey Invisible When It Stops Moving](https://youtu.be/TRnA49kZXNg)*.

- **Watch RZ-01 on YouTube (4K 9:32):** [https://youtu.be/TRnA49kZXNg](https://youtu.be/TRnA49kZXNg)
- **Interactive Browser 3D Replay & Full Telemetry (97,920 MuJoCo Duels):** [https://rulezerosims.pages.dev/experiments/rz-01-motion-only-vision/](https://rulezerosims.pages.dev/experiments/rz-01-motion-only-vision/)
- **Full Season-1 Simulation Lab Kit (Multi-Arena Engine, 4K Render Scripts & Notebooks):** [https://rulezerosims.pages.dev/kit/](https://rulezerosims.pages.dev/kit/)

## Quickstart (0 External Dependencies)

```bash
python3 sim.py
python3 -m unittest test_sim.py
```

## Emergent Rules & Measured Results

1. **Motion-Only Vision:** When prey velocity drops below `MOTION_THRESHOLD = 0.08` (0.45 m/s in MuJoCo RZ-01), the predator loses visual lock and only moves toward the last seen coordinate.
2. **Gen 210 — The Ghost:** Prey freezes 1.002 m from the predator and escapes while hunter vision blacks out.
3. **Gen 400 — The Center Camper:** Under open-center scarcity, predator captures spike to a 75.0% record (12/16 duels).
4. **Gen 500 — The Speedrunner:** Evolution abandons invisibility (0.7% blind time) for 4.60 m/s foraging (0.0% starvation, 37.5% captures).

Licensed under **MIT** · Built by **[RuleZero Sims](https://rulezerosims.pages.dev/)** (@RuleZeroSims).
