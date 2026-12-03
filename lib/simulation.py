"""
First generic simulator for a configurable selection-recombination model with
exactly two loci and arbitrary allele variants per loci.
Supports both deterministic and stochastic cases. Stores joint genotype
frequencies rather than (simplified) allele frequencies.
"""

from __future__ import annotations

from evolution import state, update, stochastic
import numpy as np

class SimulationConfig:
    def __init__(
        self,
        selection: bool,
        finite_population: bool,
        recombination: bool,
        recombination_rate: float,
        iterations: int,
        population_size: int | None = None,
        seed: int | None = None,
    ) -> None:
        if finite_population and population_size is None:
            raise ValueError("population_size is required when finite_population=True")
        self.selection = selection
        self.finite_population = finite_population
        self.population_size = population_size
        self.recombination = recombination
        self.recombination_rate = recombination_rate
        self.iterations = iterations
        self.seed = seed

class SimulationResult:
    def __init__(self, loci: list[state.Locus], iterative_states: list[state.GeneralFrequencyState]) -> None:
        self.loci = loci
        self.iterative_states = iterative_states

class Simulation:
    def __init__(self, loci: list[state.Locus], config: SimulationConfig, initial_state: state.GeneralFrequencyState, fitness_landscape: state.FitnessLandscape) -> None:
        self.loci = loci
        self.config = config
        self.initial_state = initial_state
        self.fitness_landscape = fitness_landscape
        
    def run(self) -> SimulationResult:
        rng = np.random.default_rng(self.config.seed)
        iterative_states = [self.initial_state]
        for i in range(self.config.iterations):
            latest_state = iterative_states[i]
            # Selection
            if self.config.selection:
                latest_state = update.general_selection_update(self.fitness_landscape, latest_state)
            # Recombination
            if self.config.recombination:
                latest_state = update.general_recombination_update(latest_state, self.config.recombination_rate)
            # Random sampling
            if self.config.finite_population:
                latest_state = stochastic.sample_population(latest_state, self.config.population_size, rng)
            iterative_states.append(latest_state)
        return SimulationResult(self.loci, iterative_states)
