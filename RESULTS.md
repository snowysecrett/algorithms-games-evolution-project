# First batch of results: Deterministic and stochastic simulations on the paper's examples

All runs start with equal genotype frequencies and use the fitnesses below. Selection + recombination uses $r=\dfrac{1}{2}$. Table cells show genotype frequencies; the final row and column show allele frequencies.

## Fitness landscape

| | $B_1$ | $B_2$ | $B_3$ |
|---|---:|---:|---:|
| $A_1$ | $1.02$ | $1.03$ | $0.99$ |
| $A_2$ | $1.00$ | $1.01$ | $0.98$ |
| $A_3$ | $1.01$ | $1.04$ | $1.02$ |

## Deterministic frequency simulations

Results after $10$ generations, with no random sampling.

### MWUA (linkage equilibrium)

| | $B_1$ | $B_2$ | $B_3$ | Allele frequency |
|---|---:|---:|---:|---:|
| $A_1$ | $0.1109$ | $0.1311$ | $0.0976$ | $0.3396$ |
| $A_2$ | $0.0938$ | $0.1108$ | $0.0825$ | $0.2871$ |
| $A_3$ | $0.1219$ | $0.1441$ | $0.1073$ | $0.3733$ |
| **Allele frequency** | $0.3266$ | $0.3860$ | $0.2874$ | $1.0000$ |

### Selection + recombination

| | $B_1$ | $B_2$ | $B_3$ | Allele frequency |
|---|---:|---:|---:|---:|
| $A_1$ | $0.1118$ | $0.1312$ | $0.0968$ | $0.3397$ |
| $A_2$ | $0.0942$ | $0.1105$ | $0.0823$ | $0.2870$ |
| $A_3$ | $0.1205$ | $0.1442$ | $0.1085$ | $0.3732$ |
| **Allele frequency** | $0.3265$ | $0.3859$ | $0.2876$ | $1.0000$ |

Run: `python -m experiments.chastain2014_deterministic`.

## Stochastic selection + recombination (3 Dec 2026)

One run with $N=900$ and seed $42$, starting with $100$ individuals per genotype. This is our stochastic extension of the paper's example. To simulate the effect of genetic drift, we performed random sampling after the selection and recombination steps.

This run differs from the deterministic population model. For example, at generation $10$, the frequency of $B_1$ is $0.2100$ rather than $0.3265$. More runs are needed to measure the typical difference.

### Generation $10$

| | $B_1$ | $B_2$ | $B_3$ | Allele frequency |
|---|---:|---:|---:|---:|
| $A_1$ | $0.0856$ | $0.1978$ | $0.1311$ | $0.4144$ |
| $A_2$ | $0.0556$ | $0.1389$ | $0.0922$ | $0.2867$ |
| $A_3$ | $0.0689$ | $0.1367$ | $0.0933$ | $0.2989$ |
| **Allele frequency** | $0.2100$ | $0.4733$ | $0.3167$ | $1.0000$ |

### Generation $1000$

By generation $1000$, all $900$ individuals have genotype $(A_3, B_2)$ in this run.

| | $B_1$ | $B_2$ | $B_3$ | Allele frequency |
|---|---:|---:|---:|---:|
| $A_1$ | $0.0000$ | $0.0000$ | $0.0000$ | $0.0000$ |
| $A_2$ | $0.0000$ | $0.0000$ | $0.0000$ | $0.0000$ |
| $A_3$ | $0.0000$ | $1.0000$ | $0.0000$ | $1.0000$ |
| **Allele frequency** | $0.0000$ | $1.0000$ | $0.0000$ | $1.0000$ |

Run: `python -m experiments.chastain2014_stochastic`. Recorded with Python `3.9.1`, NumPy `2.0.2` and `np.random.default_rng` (`PCG64`).
