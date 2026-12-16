#!/usr/bin/env python3
"""RuleZero Sims RZ-01: Motion-Only Vision Evolutionary Simulator (MIT, stdlib-only).

Prey is 100% invisible to the predator whenever its speed stays below MOTION_THRESHOLD.
Over N generations of evolutionary selection, populations diverge into two emergent archetypes:
  1) Ghost / Freeze-Burst agents (high freeze_radius, low cruise_speed, energy-conserving)
  2) Speedrunner orb-blitz agents (high sprint_speed, aggressive orb collection)
"""
from __future__ import annotations
import json
import math
import random
from dataclasses import dataclass, asdict

ARENA_SIZE = 20.0
MOTION_THRESHOLD = 0.08
PREDATOR_SPEED = 0.42
CAPTURE_RADIUS = 0.75
ORB_RADIUS = 0.90


@dataclass
class Genome:
    cruise_speed: float
    sprint_speed: float
    freeze_radius: float
    orb_greed: float

    def mutate(self, rng: random.Random, sigma: float = 0.12) -> "Genome":
        return Genome(
            cruise_speed=max(0.02, min(0.55, self.cruise_speed + rng.gauss(0, sigma * 0.4))),
            sprint_speed=max(0.10, min(0.75, self.sprint_speed + rng.gauss(0, sigma * 0.5))),
            freeze_radius=max(0.5, min(10.0, self.freeze_radius + rng.gauss(0, sigma * 4.0))),
            orb_greed=max(0.0, min(1.0, self.orb_greed + rng.gauss(0, sigma))),
        )


def evaluate_genome(genome: Genome, rng: random.Random, steps: int = 160) -> dict:
    px, py = rng.uniform(2, ARENA_SIZE - 2), rng.uniform(2, ARENA_SIZE - 2)
    hx, hy = rng.uniform(2, ARENA_SIZE - 2), rng.uniform(2, ARENA_SIZE - 2)
    last_seen_x, last_seen_y = hx, hy
    orbs = [(rng.uniform(1.5, ARENA_SIZE - 1.5), rng.uniform(1.5, ARENA_SIZE - 1.5)) for _ in range(10)]
    collected = 0
    freeze_ticks = 0
    min_dist = ARENA_SIZE
    survived = steps

    for t in range(steps):
        dist = math.hypot(hx - px, hy - py)
        min_dist = min(min_dist, dist)
        if dist < CAPTURE_RADIUS:
            survived = t
            break

        # Prey policy: freeze when predator is inside freeze_radius unless chasing close orb
        nearest_orb = min(orbs, key=lambda o: math.hypot(o[0] - px, o[1] - py)) if orbs else None
        orb_d = math.hypot(nearest_orb[0] - px, nearest_orb[1] - py) if nearest_orb else 99.0

        if dist < genome.freeze_radius and orb_d > (1.5 + genome.orb_greed * 3.0):
            vx, vy = 0.0, 0.0
            freeze_ticks += 1
        elif nearest_orb is not None:
            dx, dy = nearest_orb[0] - px, nearest_orb[1] - py
            norm = max(1e-6, math.hypot(dx, dy))
            spd = genome.sprint_speed if dist < genome.freeze_radius * 1.4 else genome.cruise_speed
            vx, vy = (dx / norm) * spd, (dy / norm) * spd
        else:
            vx, vy = 0.0, 0.0

        px = max(0.5, min(ARENA_SIZE - 0.5, px + vx))
        py = max(0.5, min(ARENA_SIZE - 0.5, py + vy))
        speed = math.hypot(vx, vy)

        # Motion-only vision: predator updates target ONLY if prey moves above threshold
        if speed >= MOTION_THRESHOLD:
            last_seen_x, last_seen_y = px, py

        hdx, hdy = last_seen_x - hx, last_seen_y - hy
        hdist = math.hypot(hdx, hdy)
        if hdist > 0.05:
            hx += (hdx / hdist) * min(PREDATOR_SPEED, hdist)
            hy += (hdy / hdist) * min(PREDATOR_SPEED, hdist)
        else:
            ang = rng.uniform(0, math.tau)
            hx = max(0.5, min(ARENA_SIZE - 0.5, hx + math.cos(ang) * (PREDATOR_SPEED * 0.5)))
            hy = max(0.5, min(ARENA_SIZE - 0.5, hy + math.sin(ang) * (PREDATOR_SPEED * 0.5)))

        remaining = []
        for ox, oy in orbs:
            if math.hypot(ox - px, oy - py) <= ORB_RADIUS:
                collected += 1
            else:
                remaining.append((ox, oy))
        orbs = remaining

    fitness = survived * 1.0 + collected * 28.0
    archetype = "ghost" if freeze_ticks > survived * 0.35 else "speedrunner"
    return {
        "fitness": round(fitness, 2),
        "survived_steps": survived,
        "orbs_collected": collected,
        "freeze_ticks": freeze_ticks,
        "min_predator_dist": round(min_dist, 3),
        "archetype": archetype,
    }


def run_evolution(generations: int = 60, pop_size: int = 24, seed: int = 42) -> dict:
    rng = random.Random(seed)
    pop = [
        Genome(
            cruise_speed=rng.uniform(0.05, 0.45),
            sprint_speed=rng.uniform(0.15, 0.65),
            freeze_radius=rng.uniform(1.0, 8.0),
            orb_greed=rng.uniform(0.0, 1.0),
        )
        for _ in range(pop_size)
    ]
    history = []
    for gen in range(1, generations + 1):
        scored = []
        for g in pop:
            m = evaluate_genome(g, rng)
            scored.append((m["fitness"], g, m))
        scored.sort(key=lambda x: x[0], reverse=True)
        best_fit, best_g, best_m = scored[0]
        if gen in (1, generations // 2, generations):
            history.append({"generation": gen, "best_genome": asdict(best_g), **best_m})
        elites = [g for _, g, _ in scored[: max(4, pop_size // 4)]]
        next_pop = list(elites)
        while len(next_pop) < pop_size:
            parent = rng.choice(elites)
            next_pop.append(parent.mutate(rng))
        pop = next_pop
    return {"seed": seed, "generations": generations, "population": pop_size, "milestones": history}


if __name__ == "__main__":
    print(json.dumps(run_evolution(), indent=2))
