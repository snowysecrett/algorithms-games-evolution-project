# Algorithms, Games and Evolution

Cambridge Computer Science Part II project (2026–27), by Isaac Chan.

This project compares population genetics with the multiplicative-weights update algorithm (MWUA), following Chastain et al. (2014). It tests how closely the models agree when their assumptions change.

## Documents

- [Project proposal](proposal.pdf) — aims, scope and work plan.
- [Literature review](lit-review.pdf) — background and the connection between evolution, games and MWUA. Read the [online version](https://snowysecret.com/wiki/algorithms-games-and-evolution).
- [Simulation results](RESULTS.md) — deterministic comparisons and a seeded finite-population example.

## Status

The code uses the paper's example: two loci, three alleles per locus and nine genotypes.

- **Deterministic frequency simulation:** runs MWUA and a selection + recombination model. MWUA assumes linkage equilibrium; the population model keeps joint genotype frequencies. Neither uses random sampling.
- **Stochastic finite-population simulation:** applies selection and recombination, then samples the next generation. The example uses $N=900$ and seed $42$.

The deterministic script runs 10 generations and prints frequencies at generations 0, 1 and 10. The stochastic script runs 1000 generations and prints frequencies at generations 0, 1, 10 and 1000.

We still need to check exact agreement with the paper's tables. The stochastic experiment extends the paper's example.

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

## Code

- `evolution/state.py`: allele, fitness and frequency representations.
- `evolution/update.py`: deterministic MWUA, selection and two-locus recombination updates.
- `evolution/stochastic.py`: sampling a finite population from offspring probabilities.
- `experiments/chastain2014_deterministic.py`: example inputs and deterministic frequency trajectories.
- `experiments/chastain2014_stochastic.py`: seeded finite-population example.
- `experiments/formatting.py`: shared console table formatting.

Inputs must have nonnegative frequencies that sum to one, all genotypes including those with zero frequency, unique allele IDs across loci, and positive mean fitness. Population size must be a positive integer. Both examples use recombination fraction $0.5$. The code does not yet check all these inputs.

## Next steps

- Build a generalised simulation suite and a web interface to set up runs and view results visually.
- Compare runs at $N = 90, 900, 9000, 90000, 900000$ with the deterministic population model. Keep selection strength fixed at first.
- Compare results after $10, 100, 1000, 10000$ iterations.
- Add automated tests and save settings with each run's results.

## Reference

Chastain, E., Livnat, A., Papadimitriou, C. H. and Vazirani, U. V. (2014). *Algorithms, games, and evolution*. PNAS, 111(29), 10620–10623. [Paper](https://doi.org/10.1073/pnas.1406556111).
