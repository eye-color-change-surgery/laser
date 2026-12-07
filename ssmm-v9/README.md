# SSMM v9 — Figure reproducibility

Mustafa Mete, MD · Lumineyes Research

Python source for Figures 6–9 of the [SSMM v9 extended author manuscript](https://mylumineyes.com/research/papers/ssmm-integrative-framework/).

| Figure | Analytical illustration |
|---|---|
| 6 | Optical non-identifiability in a reduced model |
| 7 | Identical total input, different transient load |
| 8 | Measurement agreement using illustrative paired readings |
| 9 | Multiple flow states at the same normalized pressure |

The script uses deterministic illustrative inputs, not patient-level data.

## Run

```bash
python -m pip install -r requirements.txt
python generate_figures.py
```

Four PNG files are generated in the script directory.

## Original sources

- [Original reproducibility ZIP](https://mylumineyes.com/wp-content/uploads/2026/12/ssmm-v9-reproducibility-code.zip)
- [Related published preprint](https://doi.org/10.20944/preprints202612.0365.v1) — this DOI refers to the related preprint, not the extended author manuscript.
- [Scientific atlas](https://doi.org/10.6084/m9.figshare.35207695)
