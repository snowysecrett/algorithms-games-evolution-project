# Algorithms, Games and Evolution

Cambridge Computer Science Part II project (2026–27), by Isaac Chan.

This project studies how natural selection and sexual reproduction relate to the multiplicative-weights update algorithm (MWUA), following Chastain et al. (2014). It aims to reproduce this connection and test how well it holds when assumptions such as weak selection and an infinite population are relaxed.

## Documents

- [Project proposal](proposal.pdf) — aims, scope and work plan.
- [Literature review](lit-review.pdf) — background and the connection between evolution, games and MWUA. Read the [online version](https://snowysecret.com/wiki/algorithms-games-and-evolution).
- [Simulation results](RESULTS.md) — deterministic comparisons and a seeded finite-population example.

## Status

Two-locus simulations using the Chastain et al. example's fitness landscape are implemented:

- **Deterministic frequency simulation:** a reduced MWUA model assuming linkage equilibrium and a full joint-frequency population-genetics model with selection followed by recombination. Frequencies are updated directly, without random sampling.
- **Stochastic finite-population simulation:** selection and recombination determine offspring probabilities, then independent sampling produces the next generation of a fixed-size population. The example uses $N=900$ and seed $42$.

Both experiments run for ten generations and print genotype and allele frequencies at generations 0, 1 and 10. Exact agreement with the paper's printed tables remains to be checked; the stochastic experiment is our extension of its example.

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

The stochastic experiment creates its random generator once per run. The same seed, inputs and software environment reproduce the trajectory. Dependencies are pinned in `requirements.txt`.

## Code

- `evolution/state.py`: allele, fitness and frequency representations.
- `evolution/update.py`: deterministic MWUA, selection and two-locus recombination updates.
- `evolution/stochastic.py`: sampling a finite population from offspring probabilities.
- `experiments/chastain2014_deterministic.py`: example inputs and deterministic frequency trajectories.
- `experiments/chastain2014_stochastic.py`: seeded finite-population example.
- `experiments/formatting.py`: shared console table formatting.

The current functions assume nonnegative, normalized input frequencies, a complete genotype dictionary including zero-frequency genotypes, unique allele IDs across loci, and positive mean fitness. Sampling also requires a positive integer population size. Both examples use recombination fraction $0.5$; input validation is not yet comprehensive.

## Next steps

- Build a reusable Python simulation suite and an HTML interface for configuring runs and viewing results.
- Compare repeated runs for $N \in \{90, 900, 9000\}$ against the deterministic population-genetics trajectory, keeping selection strength fixed initially.
- Add a committed automated test suite and save experiment settings alongside numerical results.

## Reference

Chastain, E., Livnat, A., Papadimitriou, C. H. and Vazirani, U. V. (2014). *Algorithms, games, and evolution*. PNAS, 111(29), 10620–10623. [Paper](https://doi.org/10.1073/pnas.1406556111).
