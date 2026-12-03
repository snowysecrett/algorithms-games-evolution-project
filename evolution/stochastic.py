"""Utilities used for a general stochastic simulation."""

from __future__ import annotations
from . import state
import math
import numpy as np

def sample_population(
    offspring_probabilities: state.GeneralFrequencyState,
    population_size: int,
    rng: np.random.Generator
) -> state.GeneralFrequencyState:
    """
    Performs a random sampling of the current 'theoretical' probability distribution of
    genotypes, to obtain an empirical probability distribution. Represents genetic drift.
    The run is reproducible given the same initial RNG seed, inputs and environment.
    """
    sampled_probabilities = state.GeneralFrequencyState({
        genotype: 0
        for genotype in offspring_probabilities.genotype_frequencies
    })
    
    vals = rng.random(population_size)
    for i in range(population_size):
        prefix_sum = 0
        done = False
        last_genotype = None
        for (genotype, frequency) in offspring_probabilities.genotype_frequencies.items():
            prefix_sum += frequency
            if frequency > 0:
                last_genotype = genotype
            if vals[i] < prefix_sum:
                sampled_probabilities.genotype_frequencies[genotype] += 1. / population_size
                done = True
                break
        # very rarely, vals[i] very close to 1 and it doesn't satisfy vals[i] < prefix_sum
        # handle that case explicitly
        if not done:
            sampled_probabilities.genotype_frequencies[last_genotype] += 1. / population_size
    return sampled_probabilities