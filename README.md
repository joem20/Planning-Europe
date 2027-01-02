# Planning Europe My Way

**A Graph-Based Route Planning Prototype for Selected European Cities**

## Project Overview

This project develops a graph-based route planning prototype for selected European cities. It investigates how transport connections can be represented as a graph and how shortest-path algorithms can identify cost-effective journeys.

The system considers two main optimisation criteria:

- Ticket price
- Journey time

A generalised cost function balances these criteria using a configurable value of time (λ).

## Research Question

How effectively can a graph-based routing system find journeys between a small set of European cities, and how does adding journey price as a second criterion, and varying the weight given to journey time, change the routes it recommends?

## Run the app

Requirements: Python 3 (developed and tested with Python 3.14 in GitHub Codespaces) and the packages in `requirements.txt` (NetworkX, pandas, Streamlit).

```
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL that Streamlit prints (normally http://localhost:8501; in a Codespace, open the forwarded port 8501). Choose an origin, a destination and a value of time (£0, £5, £10, £20 or £30 per hour), then click **Find route**. The app shows the route, the legs, total price, travel time, number of changes and generalised cost, and a "How was this calculated?" section.

## Run the tests

```
python test_t14_regression.py
```

This repeats the 40 route comparisons from T13 and should end with `T14 RESULT: 40 / 40 PASS, 0 FAIL`.

```
python test_t16_comparison.py
```

This runs the λ-aware lexicographic search on the 40 cases from T13, checks the predictions made before the run, and writes `results/t16_comparison.csv`. It should end with `T16 RESULT: 5 / 5 checks PASS, 0 FAIL`.

```
python t16_spotcheck.py
```

This prints the λ-aware lexicographic search result for two spot-check cases (see T16 in `FYP_Test_Log.md`).

## Repository contents

| File | Purpose |
| --- | --- |
| `app.py` | Streamlit interface |
| `routing.py` | Graph loading and the search functions |
| `routes_dataset_v1.csv` | Dataset v1 (10 cities, 27 links) |
| `test_t14_regression.py` | Regression test (T14) |
| `test_t16_comparison.py` | 40-case comparison and prediction checks for the λ-aware lexicographic search (T16) |
| `t16_spotcheck.py` | Spot check for the λ-aware lexicographic search (T16) |
| `results/` | Result tables from the experiments (see `results/README.md`) |
| `FYP_Test_Log.md`, `FYP_Decision_Log.md`, `FYP_Supervision_Log.md` | Test, decision and supervision logs |
| `UI_Requirements.md`, `design/` | Interface requirements and Figma frames |
| `Graph_Construction.ipynb` | Dataset and graph construction notebook |

## Dataset

The initial dataset (Dataset v1) contains:

- 10 European cities
- 27 direct rail and coach links
- One adult traveller
- Thursday 3 December 2026
- Departures between 08:00 and 20:00

The dataset was collected manually from transport operator websites on 5–6 November 2026.

Original fares are retained alongside their GBP conversions. The following fixed exchange rates were used:

- EUR: 0.834 GBP
- CHF: 0.9115 GBP

Source: fxfeed.io, 6 November 2026.

## Methodology

The project uses:

- Graph-based transport network modelling using an undirected weighted multigraph (NetworkX).
- A Dijkstra search written from scratch (`routing.py`), run on an expanded state (city, incoming service), with individual services identified by their link ID.
- Generalised cost function:

  C(e) = P(e) + λT(e)

- A non-negative value of time (λ ≥ 0), tested at £0, £5, £10, £20 and £30 per hour (T07, T13).
- A fixed interchange allowance of 30 minutes per change of service, costed as λ × 0.5 hours.
- A comparison of the λ-based method with a lexicographic method (fewest changes first, then lowest price) on 8 city pairs × 5 values of λ (T13), and a λ-aware lexicographic variant (T16).
- Sensitivity analysis to investigate how different values of λ affect recommended routes.
- A regression test that repeats the T13 comparisons (T14) and a test log recording predictions, results and failures.
- A full comparison of the basic shortest-path implementation with NetworkX: 5 values of λ × 90 ordered city pairs, 450 / 450 matches (T03). The interchange model was added afterwards and is covered by the later tests (T14 regression).

## Dataset Limitations and Modelling Assumptions

- Fares are indicative snapshots collected on 5–6 November 2026. Some fares are promotional and may change.
- Each link was researched in one direction only but is modelled as undirected, assuming identical journey times and fares in both directions. This reverse-direction assumption has not been independently verified.
- The dataset covers one travel date (3 December 2026) and one adult traveller, without modelling demand variation.
- The fixed 30-minute interchange allowance is a modelling assumption. Actual transfer times may differ, particularly where stations are separate.

## Project Scope

This is a deterministic optimisation prototype. It does not currently use machine learning, training data or a trained predictive model.

Weather suitability is considered a possible future extension.

## Technologies

- Python
- Pandas
- NetworkX
- Streamlit (interface)
- GitHub and GitHub Codespaces
- Google Colab (dataset and graph construction notebook)

## Dataset Versioning

Dataset v1 is maintained as a fixed baseline for reproducible analysis. Its collection methodology, selection rules, modelling assumptions and limitations are documented as part of the project.

Dataset v1 is the file `routes_dataset_v1.csv`, tagged `dataset-v1` in git.

