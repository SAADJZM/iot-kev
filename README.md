# Exploited IoT vulnerabilities: is the weak link the device nobody can patch anymore?

Data science project — MScT Complex Systems Engineering, École Centrale Méditerranée (2026–2027).
Author: Saad Jazoumi

## Question

Are exploited vulnerabilities in IoT devices (routers, IP cameras, NAS…) more often found in end-of-life products, and do they stay exploited longer after their publication, than vulnerabilities in classic IT or professional network equipment?

## Data

| Dataset | Source | File |
|---|---|---|
| CISA Known Exploited Vulnerabilities (KEV) catalog — vulnerabilities known to be exploited in the wild | https://www.cisa.gov/known-exploited-vulnerabilities-catalog | `data/raw/known_exploited_vulnerabilities.csv` |
| NIST National Vulnerability Database (NVD) — publication date, CVSS score and affected products of each CVE in the KEV | https://nvd.nist.gov/developers/vulnerabilities | `data/raw/nvd_kev.json` |

Both datasets are public and free, no account needed. The raw files are stored as downloaded and never edited by hand: all cleaning and processing is done in the notebook.

## How to run

Requirements: [uv](https://docs.astral.sh/uv/) and Git.

```bash
git clone https://github.com/<your-username>/iot-kev.git
cd iot-kev
uv sync                                  # installs Python and the libraries
uv run python scripts/get_nvd.py         # optional: re-downloads the NVD records (already in data/raw/)
uv run jupyter lab analysis.ipynb        # or open analysis.ipynb in VS Code with the .venv kernel
```

Then run all the cells of `analysis.ipynb`.

## Repository structure

```
analysis.ipynb      main notebook (question, data, analysis, results)
scripts/get_nvd.py  downloads the NVD records of the CVEs listed in the KEV
data/raw/           original data files
pyproject.toml      project dependencies (managed with uv)
uv.lock             exact versions of the dependencies
```
