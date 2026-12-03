# Algorithms, Games and Evolution

Cambridge Computer Science Part II project (2026–27), by Isaac Chan.

This project compares population genetics with the multiplicative-weights update algorithm (MWUA), following Chastain et al. (2014). It tests how closely the models agree when their assumptions change.

## Documents

- [Project proposal](proposal.pdf) — aims, scope and work plan.
- [Literature review](lit-review.pdf) — background and the connection between evolution, games and MWUA. Read the [online version](https://snowysecret.com/wiki/algorithms-games-and-evolution).
- [Simulation results](RESULTS.md) — deterministic comparisons and a seeded finite-population example.

## Status

The experiments use the paper's example: two loci, three alleles per locus and nine genotypes.

- **Deterministic frequency simulation:** runs MWUA and a selection + recombination model. MWUA assumes linkage equilibrium; the population model keeps joint genotype frequencies. Neither uses random sampling.
- **Stochastic finite-population simulation:** applies selection and recombination, then samples the next generation. The example uses $N=900$ and seed $42$.

The deterministic script runs 10 generations and prints frequencies at generations 0, 1 and 10. The stochastic script runs 1000 generations and prints frequencies at generations 0, 1, 10 and 1000.

Both population-model experiments now use the same configurable simulation library. It supports two loci with any number of alleles per locus. Selection, recombination and finite-population sampling can each be switched on or off. MWUA still runs separately.

## Run the experiments

From the repository root (tested with Python 3.9.1):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run either experiment:

```bash
python -m experiments.chastain2014_deterministic
python -m experiments.chastain2014_stochastic
```

The same seed, inputs and software versions give the same stochastic run. Package versions are listed in `requirements.txt`.

## Simulation library

Import the classes from `lib.simulation`:

- `SimulationConfig`: sets the switches, recombination rate, iterations, population size and seed. Population size is required only for finite-population runs. The seed is optional.
- `Simulation`: takes the loci, config, initial state and fitness landscape. Calling `.run()` applies the enabled steps in order: selection, recombination, then sampling.
- `SimulationResult`: stores the loci and state history, including generation zero, in `loci` and `iterative_states`.

Each call to `.run()` starts from the initial state and creates a new random generator. A fixed seed repeats the same run; omitting it gives fresh random draws.

## Code

- `evolution/state.py`: allele, fitness and frequency representations.
- `evolution/update.py`: deterministic MWUA, selection and two-locus recombination updates.
- `evolution/stochastic.py`: sampling a finite population from offspring probabilities.
- `lib/simulation.py`: the config, runner and result classes shared by both population-model experiments.
- `experiments/chastain2014_deterministic.py`: example inputs and deterministic frequency trajectories.
- `experiments/chastain2014_stochastic.py`: seeded finite-population example.
- `experiments/formatting.py`: shared console table formatting.

## Next steps

- Extend the generalised simulation suite with plots and a web interface to set up runs and view results visually.
- Compare repeated runs at $N \in \{90, 900, 9000, 90000, 900000\}$ with the deterministic population model. Keep selection strength fixed at first.
- Compare results after $T \in \{10, 100, 1000, 10000\}$ iterations.
- Add automated tests and save settings with each run's results.

## Reference

Chastain, E., Livnat, A., Papadimitriou, C. H. and Vazirani, U. V. (2014). *Algorithms, games, and evolution*. PNAS, 111(29), 10620–10623. [Paper](https://doi.org/10.1073/pnas.1406556111).
