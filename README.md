<p align="center"><img src="docs/banner.svg" width="100%" alt="Research data companion"/></p>

# Exact Finite-Precision Minimax Brackets and Norm-Specific Certificates for Leveled Homomorphic Numerics

**Research data and exact-verification companion**

## Scope

Exact checks of six selected infeasibility trees (86 nodes, 46 dual leaves) and 89 candidate certificates. Full optimization searches and encrypted evaluations are not rerun.

## Reproduce

Python 3.11.9 was used. Run python -m pip install -r requirements.txt and then python reproduce.py. The runner executes selected verification programs in a temporary copy. Where archived output is regenerated, it compares scientific JSON values, excluding explicit elapsed-time fields.

## Contents

- data/: scientific inputs and selected output records.
- Python scripts: documented verification scope.
- MANIFEST.json: SHA-256 integrity record.

## Research provenance

OpenAI ChatGPT substantially assisted in mathematical reasoning, literature screening, code development and drafting. Finite checks supplement rather than replace mathematical proofs and human scientific review. No acceptance, scientific priority or comprehensive independent review is claimed.

## Citation

Use the manuscript title and repository revision consulted. Author and publication details will be supplied when confirmed.
