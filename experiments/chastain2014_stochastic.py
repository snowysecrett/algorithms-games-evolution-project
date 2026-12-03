"""
Completion date: 2026-12-02
Finite-population stochastic simulation of the Chastain et al. (2014) example, building
on top of the selection-recombination model.

Note that the only difference between this and the infinite-population computation is
that here we introduce genetic drift (i.e. random error due to small population size N).

Method. Do selection and recombination normally, and add a new step:
- Sampling: After selection and recombination, sample N individuals in the population
according to the probability distribution (new frequencies). Use the post-sampling
frequencies as the actual new frequency table. I believe this is a good enough
approximation of actual behaviour.

Uses a population size of N = 900.
"""

from __future__ import annotations
from evolution import state
from experiments.formatting import print_frequency_table
from lib.simulation import Simulation, SimulationConfig

# 2 loci, 3 allele variants each.
loci: list[state.Locus] = [
    [state.Allele("A1"), state.Allele("A2"), state.Allele("A3")],
    [state.Allele("B1"), state.Allele("B2"), state.Allele("B3")],
]

# Fig. 1, Table A: Fitness values.
fitness_landscape = state.FitnessLandscape({
    (state.Allele("A1"), state.Allele("B1")): 1.02,
    (state.Allele("A1"), state.Allele("B2")): 1.03,
    (state.Allele("A1"), state.Allele("B3")): 0.99,
    (state.Allele("A2"), state.Allele("B1")): 1.00,
    (state.Allele("A2"), state.Allele("B2")): 1.01,
    (state.Allele("A2"), state.Allele("B3")): 0.98,
    (state.Allele("A3"), state.Allele("B1")): 1.01,
    (state.Allele("A3"), state.Allele("B2")): 1.04,
    (state.Allele("A3"), state.Allele("B3")): 1.02
})

fixed_population_initial_state = state.GeneralFrequencyState({
    (state.Allele("A1"), state.Allele("B1")): 1 / 9,
    (state.Allele("A1"), state.Allele("B2")): 1 / 9,
    (state.Allele("A1"), state.Allele("B3")): 1 / 9,
    (state.Allele("A2"), state.Allele("B1")): 1 / 9,
    (state.Allele("A2"), state.Allele("B2")): 1 / 9,
    (state.Allele("A2"), state.Allele("B3")): 1 / 9,
    (state.Allele("A3"), state.Allele("B1")): 1 / 9,
    (state.Allele("A3"), state.Allele("B2")): 1 / 9,
    (state.Allele("A3"), state.Allele("B3")): 1 / 9
})

config = SimulationConfig(
    selection=True,
    finite_population=True,
    population_size=900,
    recombination=True,
    recombination_rate=0.5,
    iterations=1000,
    seed=42,
)

result = Simulation(
    loci=loci,
    config=config,
    initial_state=fixed_population_initial_state,
    fitness_landscape=fitness_landscape,
).run()


for generation in (0, 1, 10, 1000):
    print_frequency_table(
        result.iterative_states[generation],
        result.loci,
        title=f"Generation {generation} — Stochastic selection + recombination (N = {config.population_size})"
    )