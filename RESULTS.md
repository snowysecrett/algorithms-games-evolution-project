# Simulation results (two-locus example)

All runs use the fitness landscape below and uniform initial genotype frequencies; the population-genetics models use recombination fraction $r=0.5000$. Interior cells show genotype frequencies and margins show allele frequencies, rounded to four decimal places; fitnesses use two decimal places.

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

One run with $N=900$ and seed $42$, starting with $100$ individuals per genotype. This is our stochastic extension of the paper's example.

This trajectory departs visibly from the deterministic population-genetics trajectory; for example, at generation $10$, the frequency of $B_1$ is $0.2100$ versus $0.3265$. Repeated runs are needed to quantify typical deviations.

### Generation $1$

| | $B_1$ | $B_2$ | $B_3$ | Allele frequency |
|---|---:|---:|---:|---:|
| $A_1$ | $0.1167$ | $0.1167$ | $0.1122$ | $0.3456$ |
| $A_2$ | $0.0989$ | $0.1022$ | $0.1144$ | $0.3156$ |
| $A_3$ | $0.1089$ | $0.1233$ | $0.1067$ | $0.3389$ |
| **Allele frequency** | $0.3244$ | $0.3422$ | $0.3333$ | $1.0000$ |

### Generation $10$

| | $B_1$ | $B_2$ | $B_3$ | Allele frequency |
|---|---:|---:|---:|---:|
| $A_1$ | $0.0856$ | $0.1978$ | $0.1311$ | $0.4144$ |
| $A_2$ | $0.0556$ | $0.1389$ | $0.0922$ | $0.2867$ |
| $A_3$ | $0.0689$ | $0.1367$ | $0.0933$ | $0.2989$ |
| **Allele frequency** | $0.2100$ | $0.4733$ | $0.3167$ | $1.0000$ |

Run: `python -m experiments.chastain2014_stochastic`. Recorded with Python `3.9.1`, NumPy `2.0.2` and `np.random.default_rng` (`PCG64`).
