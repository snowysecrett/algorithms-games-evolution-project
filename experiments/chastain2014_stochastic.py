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
from evolution import state, update, stochastic
from experiments.formatting import print_frequency_table
import numpy as np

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

fixed_population_iterative_states = [fixed_population_initial_state]
recombination_rate = 1 / 2
N = 900 # Multiple of 9 needed since the initial state gives 1/9 for each genotype
seed = 42
rng = np.random.default_rng(seed)

for i in range(0, 1000):
    fixed_population_iterative_states.append(
        stochastic.sample_population(
            update.general_recombination_update(
                update.general_selection_update(fitness_landscape, 
                    fixed_population_iterative_states[i]
                ),
                recombination_rate
            ),
            N,
            rng
        )
    )
    
for generation in (0, 1, 10, 1000):
    print_frequency_table(
        fixed_population_iterative_states[generation],
        loci,
        title=f"Generation {generation} — Stochastic selection + recombination (N = {N})",
    )