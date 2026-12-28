# FYP Test Log

This file records tests conducted during the development of the graph-based route planning system.

## Test Summary

| Test ID | Test description | Expected outcome | Date | Status |
|---|---|---|---|---|
| T01 | Dijkstra: London to Paris, λ = 10 | Eurostar L01, generalised cost £81.33 | 15 Nov 2026 | PASS |
| T02 | Multi-connection journey: Lyon to Zurich, λ = 10 | Minimum-cost route via L24 and L15, total cost £144.32 | 16 Nov 2026 | PASS |
| T03 | Full comparison of own Dijkstra with NetworkX: 5 lambda values and 90 ordered city pairs | 450/450 matches, 0 mismatches | 16 Nov 2026 | PASS |
| T04 | London to Paris, λ = 0 | FlixBus L16 selected, cost £28.49 | 15 Nov 2026 | PASS |
| T05 | Unreachable destination | D exists in graph but is disconnected; Dijkstra returns infinity | 15 Nov 2026 | PASS |
| T05b | `rebuild_route()` on an unreachable destination (city D) | Raises `ValueError` | 22 Nov 2026 | PASS |
| T06 | Lyon–Zurich lambda sensitivity: £0, £5, £10, £20 and £30 |Milan (L24, L15) at λ = 0, 5, 10; Paris (L06, L14) at 20, 30; all costs matched prediction.| 17 Nov 2026 | PASS |
| T06b | Full-network lambda sensitivity: 90 ordered city pairs across five lambda values | Record route, cost and winning service changes across 450 calculations | 17 Nov 2026 | PASS |
| T06c | Break-even analysis: Lyon to Zurich | Verify that my Dijkstra switches from the Milan route to the Paris route at the hand-calculated break-even (about £13.69/hour).| 20 Nov 2026 | PASS|
| T06d | Symmetry of route costs | All 45 unordered city pairs agree within £0.01 across five λ values | 18 Nov 2026 | PASS |
| T06e | Monotonicity of generalised costs | Minimum cost for every ordered city pair does not decrease as λ increases | 18 Nov 2026 | PASS |
| T07a | State-based Dijkstra on tiny test graph (A–B–C): interchange penalty applied at a service change, not at the origin | λ = 10: A→C direct, cost 84, links ['T3']. λ = 0: A→B→C, cost 40, links ['T1', 'T2']. A→A: cost 0, route ['A'], links [] | 21 Nov 2026 | PASS |
| T07 | State-based Dijkstra on Dataset v1: 30-minute interchange penalty (λ × 0.5 h) applied correctly at each service change | State-based result matches brute-force enumeration of simple paths with penalty λ × 0.5 × (links − 1), on a sample of city pairs and λ values | 1 DEC 2026 | PASS |
| T08 | Negative lambda validation | Negative λ raises ValueError | 15 Nov 2026 | PASS |
| T09 | Small graph: A–B–C–D | Minimum cost 8 via A→C→B→D | 15 Nov 2026 | PASS |
| T10 | Starting city equals destination | cost 0, route [start], no links, for London and Zurich | 20 Nov 2026 | PASS |
| T11 | Regression check: replace inline route-rebuilding loops in T02, T06 and T06b with `rebuild_route()` and rerun | Routes and costs identical to the earlier runs | 21 Nov 2026 | PASS |
| T12 | Lexicographic comparison (fewest changes, then price) | Tiny graph, 8 Dataset v1 pairs against an independent reference, and a key-order can-it-fail check, all as predicted | 4–6 Dec 2026 | PASS |
| T13 | λ-based vs lexicographic comparison (side by side) | 8 city pairs × 5 λ values = 40 comparisons; 29 SAME and 11 DIFFERS, all as predicted; 0 consistency or invariant failures; table saved to `results/t13_comparison.csv` | 6 Dec 2026 | PASS |
| `t16_comparison.csv` | T16 | The λ-aware lexicographic variant on the same 40 cases as T13: route, price, time and changes for each case, and whether the route equals the λ-based (T07) and lexicographic (T12) routes. |
| T14 | Regression: `routing.py` reproduces T13 (40 rows) | 40 / 40 rows match T13; can-it-fail: allowance 0.4 gave 30 / 40 PASS, 10 FAIL | 22 Dec 2026 | PASS |
| T15 | Streamlit interface shows the T13 results and meets the interface requirements | Three routes match the predictions; default λ, same-city warning, data notice, calculation expander, legs table and data-not-loaded message behave as predicted; can-it-fail check fails as predicted | 26 Dec 2026 | PASS |
| T16 | λ-aware lexicographic search (fewest changes, then price + λ × time) | Predictions P1 to P4: 5 / 5 checks PASS; can-it-fail (scaling fault): 1 / 5 PASS, 4 FAIL | 28 Dec 2026 | PASS |

## T01 – Basic Dijkstra test: London to Paris

**Date:** 15 November 2026

**Component:**  Dijkstra implementation

**Objective:** Test whether the algorithm identifies the minimum generalised cost between London and Paris.

**Test inputs:**
- Starting city: London
- Destination city: Paris
- Lambda: £10 per hour
- Dataset: Dataset v1

**Expected result:** Direct Eurostar service L01 should have a generalised cost of £81.33.

**Actual result:**
- Shortest generalised cost: £81.33
- Previous city: London
- Previous link: L01

**Result:** PASS

**Evidence:** Output from the Dijkstra test cell in `Graph_Construction.ipynb`.

**Comments:** The algorithm successfully calculated the minimum generalised cost for this direct journey. Further testing is required for multi-connection journeys, parallel transport options and comparison against NetworkX.

## T09 – Small Graph: Known Shortest Route

**Date:** 15 November 2026

**Component:** Dijkstra implementation

**Objective:** Test the Dijkstra algorithm using a small graph with manually verifiable edge costs and a known shortest route.

**Test inputs:**

Starting node: A

Destination node: D

The test graph contains five connections:

| Connection | Generalised cost |
|---|---:|
| A–B | 4 |
| A–C | 2 |
| C–B | 1 |
| B–D | 5 |
| C–D | 8 |

**Expected result:**

The minimum-cost route should be A → C → B → D.

Total cost: 2 + 1 + 5 = **8**.

**Initial failed attempt and correction:**

The first test used `nx.Graph()` and `add_weighted_edges_from()`. This stored edge costs under the `weight` attribute, whereas the Dijkstra implementation expected each edge to have a `generalised_cost` attribute and used MultiGraph edge iteration.

This caused a `TypeError: 'int' object is not subscriptable` when the algorithm attempted to access the edge data.

The test graph was corrected by:

- Changing the test graph to `nx.MultiGraph()`.
- Adding edges individually with `generalised_cost` attributes.
- Assigning link IDs as edge keys.

This made the test graph compatible with the existing Dijkstra implementation.

**Actual result:**

- Shortest cost: 8
- Previous node and link for D: B, BD
- Reconstructed route: A → C → B → D

**Result:** PASS

**Evidence:** Output from the corrected test graph creation, Dijkstra execution and route reconstruction cells in `Graph_Construction.ipynb`. Commit `a1b5527`.
## T04 – London to Paris: Lambda = 0

**Date:** 15 November 2026

**Component:** Generalised cost calculation and Dijkstra implementation

**Objective:** Test whether the algorithm selects the cheapest transport service when journey time does not influence generalised cost.

**Test inputs:**

- Starting city: London
- Destination city: Paris
- Lambda: £0 per hour
- Dataset: Dataset v1

**Expected result:**

With λ = 0, generalised cost depends entirely on ticket price.

FlixBus link L16 should be selected at £28.49.

**Actual result:**

- Lambda: 0
- Shortest generalised cost: £28.49
- Previous city and link: London, L16
- Selected service: FlixBus

After the test, the graph's generalised costs were reset to λ = 10 for subsequent tests.

**Result:** PASS

**Evidence:** Output from the T04 Dijkstra test cell in `Graph_Construction.ipynb`. Commit `c25bf4f`.

## T05 – Unreachable destination

**Date:** 15 November 2026

**Component:**  Dijkstra implementation

**Objective:** Verify that Dijkstra handles a destination that exists in the graph but cannot be reached from the starting city.

**Test setup:**
- Starting node: A
- Destination node: D
- A–B cost: 4
- B–C cost: 3
- D is added as an isolated node with no connections.

**Expected result:** Dijkstra should return infinity for D, without raising an error.

**Actual result:**
- Nodes: A, B, C, D
- Edges: A–B and B–C
- Shortest cost: infinity
- Is destination unreachable: True

**Result:** PASS

**Evidence:** Output from the T05 graph creation and Dijkstra execution cells in `Graph_Construction.ipynb`. Commit `f7d544b`.
## T08 – Negative lambda validation

**Date:** 15 November 2026

**Component:** Generalised cost calculation

**Objective:** Verify that the function rejects negative lambda values, following the requirement that λ must be non-negative.

**Test input:**
- Lambda: -1

**Expected result:** The function should raise a ValueError with the message "lambda must be non-negative".

**Actual result:**
- Negative lambda rejected.
- Error: lambda must be non-negative.
- Main graph costs reset to λ = 10 after the test.

**Result:** PASS

**Evidence:** Output from the T08 negative lambda validation cell in `Graph_Construction.ipynb`. Commit `5513669`.
## T02 – Multi-city journey: Lyon to Zurich (λ = £10/hour)

**Date:** 16 November 2026

**Objective:** Check that Dijkstra finds the minimum-cost multi-city route.

**Hand calculation (done before comparing with the program output):**
Generalised cost = price (£) + 10 × time (hours), from `routes_dataset_v1.csv`.

| Link | Price (£) | Time (h) | Cost |
|---|---:|---:|---:|
| Lyon–Milan FlixBus (L24) | 21.49 | 6.083 | 21.49 + 60.83 = 82.32 |
| Milan–Zurich (L15) | 29.17 | 3.283 | 29.17 + 32.83 = 62.00 |
| Lyon–Paris OUIGO (L06) | 20.85 | 1.933 | 20.85 + 19.33 = 40.18 |
| Paris–Zurich (L14) | 75.89 | 4.067 | 75.89 + 40.67 = 116.56 |

| Candidate route | Total cost |
|---|---:|
| Lyon → Milan → Zurich (L24, L15) | 144.32 |
| Lyon → Paris → Zurich (L06, L14) | 156.74 |

**Expected result:** Lyon → Milan → Zurich via L24 and L15, cost £144.32.

**Date:** 17 November 2026

**Prediction before testing – Lyon to Zurich**

Based on the hand calculations, I expect the route via Milan (L24 and L15) to be preferred at lower lambda values because it has a lower ticket price. At higher lambda values, I expect the route via Paris (L06 and L14) to become preferable because it has a shorter journey time.

| Lambda (£/hour) | Predicted route |
|---:|---|
| 0 | Lyon → Milan → Zurich (L24, L15) |
| 5 | Lyon → Milan → Zurich (L24, L15) |
| 10 | Lyon → Milan → Zurich (L24, L15) |
| 20 | Lyon → Paris → Zurich (L06, L14) |
| 30 | Lyon → Paris → Zurich (L06, L14) |

**Predicted break-even point:** Approximately £13.69 per hour, meaning I expect the preferred route to change between λ = £10 and λ = £20.

This prediction is based on comparing these two candidate routes. The program will determine the actual minimum-cost route across the complete network.
**Actual results – Lyon to Zurich**

The program produced the following results:

| Lambda (£/hour) | Actual route | Transport links | Generalised cost (£) |
|---:|---|---|---:|
| 0 | Lyon → Milan → Zurich | L24, L15 | 50.66 |
| 5 | Lyon → Milan → Zurich | L24, L15 | 97.49 |
| 10 | Lyon → Milan → Zurich | L24, L15 | 144.32 |
| 20 | Lyon → Paris → Zurich | L06, L14 | 216.74 |
| 30 | Lyon → Paris → Zurich | L06, L14 | 276.74 |

**Comparison with prediction:** All five actual route selections matched the predictions.

**Observed route change:** The preferred route changed from via Milan to via Paris between λ = £10 and λ = £20 per hour. This agrees with the predicted break-even point of approximately £13.69 per hour.

**Result:** The Lyon–Zurich sensitivity test matched the predictions.
**Evidence:** Prediction written and committed on 17 Nov 2026 (16:24) before the run; results recorded in commit `fcd7d2e`

**Date:** 17 November 2026

### Preliminary T06b findings – Full-network sensitivity

The full-network analysis completed 450 route calculations, covering 90 ordered city pairs across five lambda values (£0, £5, £10, £20 and £30).

A total of 66 out of 90 ordered journeys (73.3%) changed their selected transport links at least once. These represent 33 of the 45 unique city pairs.

The number of ordered journeys changing route between consecutive lambda values was:

| Lambda interval | Ordered journeys changing route |
|---|---:|
| £0 to £5 | 44 |
| £5 to £10 | 12 |
| £10 to £20 | 36 |
| £20 to £30 | 12 |

The most significant changes occurred between £0 and £5, followed by the range of £10 to £20. This suggests that the assigned value of journey time can significantly influence the routes chosen by the optimiser.

These findings are preliminary, and further analysis of individual route changes and transportation links is necessary.
### Prediction before testing – Transport-link frequency

**Date:** 17 November 2026

I expect the most frequently selected transport links to change as the value of time increases.

1. **At λ = £0:** I expect coach links, particularly FlixBus services L18, L19 and L20, to feature prominently in the top ten because ticket price is the only factor in the generalised cost.

2. **As λ increases:** I expect rail services to become more prominent and coach services to become less frequent in the selected routes, because journey time has an increasing influence on generalised cost.

3. **At λ = £30:** I expect faster rail connections, including Eurostar links L01, L03 and L04 and DB link L12, to feature more prominently. I also predict that Lyon–Milan rail link L25 may replace the slower coach link L24 in the most frequently selected links.

These are predictions, not established results. The frequency analysis will determine whether they are supported by the program output.
## T06b – Full-network lambda sensitivity analysis

**Date:** 17 November 2026

**Objective:** Examine how changing the value of time (λ) affects route selection across the complete ten-city transport network.

**Method:** The program tested five lambda values (£0, £5, £10, £20 and £30 per hour) across all 90 ordered pairs of distinct cities. This produced 450 route calculations. For each calculation, the selected route and its generalised cost were recorded.

### Prediction before testing

Before running the analysis, I predicted that coach links would dominate at λ = £0 because journey time has no cost at this value. I expected rail links to become more prominent as λ increased, because faster journeys would become more attractive.

I also predicted that L24 would be replaced by L25 in the top ten at λ = £30.

### Actual results

**Total route calculations:** 450

**Route changes between lambda values:**

| Lambda interval | Number of route changes |
|---|---:|
| £0 to £5 | 44 |
| £5 to £10 | 12 |
| £10 to £20 | 36 |
| £20 to £30 | 12 |

There were **66 ordered city pairs** with at least one route change across the lambda values, representing **33 unique unordered city pairs**.

### Coach and rail links in the top ten

| λ (£/hour) | Coach links | Rail links |
|---:|---:|---:|
| 0 | 6 | 4 |
| 5 | 4 | 6 |
| 10 | 3 | 7 |
| 20 | 2 | 8 |
| 30 | 1 | 9 |

The results show a clear increase in the proportion of rail links in the top ten as the value of time increases. Coach links decreased from six at λ = £0 to one at λ = £30.

### Most frequently selected links

The ten most frequently selected links at each lambda value were:

**λ = £0/hour**

| Link | Mode | Selections |
|---|---|---:|
| L19 | Coach | 38 |
| L18 | Coach | 36 |
| L20 | Coach | 26 |
| L27 | Rail | 22 |
| L23 | Coach | 22 |
| L06 | Rail | 20 |
| L16 | Coach | 18 |
| L24 | Coach | 14 |
| L15 | Rail | 12 |
| L10 | Rail | 10 |

**λ = £5/hour**

| Link | Mode | Selections |
|---|---|---:|
| L18 | Coach | 30 |
| L09 | Rail | 24 |
| L06 | Rail | 22 |
| L11 | Rail | 20 |
| L23 | Coach | 16 |
| L01 | Rail | 14 |
| L24 | Coach | 12 |
| L15 | Rail | 10 |
| L19 | Coach | 8 |
| L21 | Rail | 8 |

**λ = £10/hour**

| Link | Mode | Selections |
|---|---|---:|
| L09 | Rail | 26 |
| L18 | Coach | 26 |
| L06 | Rail | 22 |
| L11 | Rail | 20 |
| L23 | Coach | 16 |
| L01 | Rail | 16 |
| L21 | Rail | 12 |
| L24 | Coach | 12 |
| L15 | Rail | 10 |
| L10 | Rail | 8 |

**λ = £20/hour**

| Link | Mode | Selections |
|---|---|---:|
| L11 | Rail | 28 |
| L06 | Rail | 24 |
| L09 | Rail | 24 |
| L04 | Rail | 20 |
| L27 | Rail | 16 |
| L23 | Coach | 14 |
| L24 | Coach | 10 |
| L02 | Rail | 8 |
| L15 | Rail | 8 |
| L14 | Rail | 8 |

**λ = £30/hour**

| Link | Mode | Selections |
|---|---|---:|
| L11 | Rail | 26 |
| L06 | Rail | 24 |
| L09 | Rail | 24 |
| L04 | Rail | 20 |
| L27 | Rail | 16 |
| L23 | Coach | 12 |
| L25 | Rail | 10 |
| L14 | Rail | 10 |
| L05 | Rail | 8 |
| L02 | Rail | 8 |

These counts represent link uses across 90 ordered journeys at each lambda value. A link may be selected frequently because of its position and importance within the network; frequency does not necessarily mean that it is independently the most attractive service.

### Additional observations

- **Amsterdam–Berlin:** Three different route regimes appeared. L20 was selected at λ = £0 and £5. At λ = £10, the preferred route changed to Amsterdam → Cologne → Berlin using L10 and L21. At λ = £20 and £30, L12 became the preferred route. This demonstrates that the complete network can identify an intermediate route that would be missed by comparing direct links alone.
- **L01:** Appeared in the top ten at λ = £5 (14 selections) and λ = £10 (16 selections). It was outside the top ten at λ = £20 and £30, but the top-12 check showed it ranked 11th at £20 and 12th at £30.
- **L03:** Did not appear in either the top ten or the top twelve at λ = £20 or £30.
- **L12:** Did not appear in any of the five top-ten lists.
- **L24 and L25:** L24 appeared 10 times at λ = £20, while L25 appeared 10 times at λ = £30.

### Interpretation and limitations

The results support the prediction that increasing the value of time generally makes rail links more prominent. However, link frequency also reflects network position and the number of journeys that use a particular connection.

At λ = £0, journey time has no value, and there is no interchange penalty in the current basic model. This can produce long journeys involving several coach services. This provides a reason to investigate the expanded routing model and interchange penalty in T07.

### Result

**Result: PASS.** The full-network sensitivity analysis completed all 450 route calculations. The results showed changes in route selection across the five lambda values and identified differences in the frequency of selected transport links.

**Evidence:**  Output from the T06b sensitivity analysis and link-frequency cells in Graph_Construction.ipynb. Notebook commit: 11e2beb.

**Date:** 18 November 2026

### T06d — Symmetry test

Expected outcome:
All 45 unordered city pairs will have matching generalised costs in both directions (A → B and B → A), within £0.01, across all five λ values (0, 5, 10, 20 and 30).

The graph is undirected, and each transport link has the same price and journey time in both directions. Therefore, the minimum generalised cost should also be the same in both directions. This test does not validate the assumption that real fares and times are equal in both directions; this remains a stated limitation.

### T06e — Monotonicity test

Expected outcome: 
For every ordered city pair, the minimum generalised cost will not decrease as λ increases from £0 to £30 per hour across the five tested scenarios.
The formula is:

**C = P + λ × T**

where:
- C = generalised cost (£)
- P = ticket price (£)
- λ = value of time (£ per hour)
- T = journey time (hours)

Journey time (T) is non-negative. Increasing λ cannot decrease the cost of an individual route. Consequently, the minimum cost across all available routes cannot decrease either.

### T06d — Symmetry test results
- Initial run: 225 comparisons, 1 flagged failure.
- Maximum difference: 0.01000000000000512.
- Cause: floating-point representation made a one-penny difference marginally exceed the 0.01 threshold.
- Corrected run: 225 comparisons, 0 failures.
- Correction: tolerance adjusted to 0.01 + 1e-9.
- Status: PASS.
  
### T06e — Monotonicity test results
- Comparisons: 360.
- Failures: 0.
- Status: PASS.
- Result: Minimum generalised cost did not decrease as λ increased across the five scenarios.
  
### T10 – Starting city equals destination

**Status:** PASS (20 Nov 2026)

**Purpose:** To verify that Dijkstra and `rebuild_route()` correctly handle a journey where the starting city and destination are the same.

**Prediction (written 20 Nov 2026, about 07:30, before the run):** cost 0, route containing only the starting city, no links, for London and Zurich.

**Test procedure:** Dijkstra was run for London → London and Zurich → Zurich. The generalised cost, the `previous` dictionary and the route rebuilt by `rebuild_route()` were checked with assertions.

**Expected result**

- Generalised cost is 0.
- The start city does not appear in `previous`.
- The reconstructed route contains only the starting city.
- The list of transport links is empty.

**Actual result**

| Test case | Cost | Route | Links |
| --- | --- | --- | --- |
| London → London | 0 | ['London'] | [] |
| Zurich → Zurich | 0 | ['Zurich'] | [] |

**Conclusion:** Both cases passed all four assertions. This confirms the system handles a journey with identical origin and destination.

**Evidence:** `Graph_Construction.ipynb`, notebook commit eb4c65a.
### T07a – State-based Dijkstra on tiny test graph (interchange penalty)

**Date written:** Fri 20 Nov 2026, 21:01 (before any code)

**Aim:** Check that the state-based Dijkstra (state = (city, incoming_link_id)) applies the penalty λ × 0.5 h on each service change, and not at the origin.

**Test graph (not Dataset v1):**
| Link | From → To | Price (£) | Time (h) |
|---|---|---|---|
| T1 | A → B | 20 | 2.0 |
| T2 | B → C | 20 | 2.0 |
| T3 | A → C | 42 | 4.2 |

**Prediction before testing (hand calculation, λ = 10):**
- A → B → C without penalty: 20 + 20 + 10 × 4.0 = 80
- Penalty for one change at B: 10 × 0.5 = 5
- A → B → C with penalty: 85
- A → C direct: 42 + 10 × 4.2 = 84
- Expected result: A → C direct wins (84 < 85). Without the penalty, A → B → C would win (80 < 84).

**Prediction (λ = 0):** the penalty is 0. A → B → C costs 40 and wins over direct (42). Links ['T1', 'T2'].

**Prediction (A → A):** returns (0, ['A'], []).

**Expected outcome:**
| Case | Cost | Cities | Links |
|---|---|---|---|
| λ = 10, A → C | 84 | A, C | ['T3'] |
| λ = 0, A → C | 40 | A, B, C | ['T1', 'T2'] |
| λ = 10, A → A | 0 | A | [] |

**Pre-check (Fri 20 Nov, 22:29):**

Test graph built and set_generalised_costs(G_test, 10) run. Link costs T1 = 40.0, T2 = 40.0, T3 = 84.0, matching hand calculation. The first run raised NameError because the graph-building cell had not been run in that session; I ran the cells in order, and it passed. (T07a itself is still Not tested.)

**Actual result (Sat 21 Nov 2026, 13:56):**
| Case | Cost | Cities | Links |
|---|---|---|---|
| λ = 10, A → C | 84.0 | A, C | ['T3'] |
| λ = 0, A → C | 40.0 | A, B, C | ['T1', 'T2'] |
| λ = 10, A → A | 0 | A | [] |

All three matched the predictions written before coding. `set_generalised_costs` was rerun with the matching λ before each case, because the function reads the stored generalised costs.

**Sanity check:** with the penalty set to 0 in a scratch copy, Test 1 returned A→B→C at 80.0, so the test detects a missing penalty.

**Status:** PASS (tiny graph only; Dataset v1 is covered by T07)

**Evidence:** Test log commit 
7ba26b2 code in notebook commit 1c73613
### T06c – Break-even analysis: Lyon to Zurich

**Date written:** Sat 21 Nov 2026 (predictions worked out about 15:23, before the test code)

**Aim:** Verify that my Dijkstra switches from the Milan route to the Paris route at the hand-calculated break-even (about £13.69/hour).

**Candidate routes (stored values):**
| Route | Links | Price (£) | Time (h) |
|---|---|---|---|
| Via Milan | L24 + L15 | 50.66 | 9.366 |
| Via Paris | L06 + L14 | 96.74 | 6.000 |

**Hand-calculated break-even:** λ* = (96.74 − 50.66) / (9.366 − 6.000) = 46.08 / 3.366 ≈ £13.68984 per hour.

**Prediction before testing:**
| λ | Milan cost (£) | Paris cost (£) | Expected winner | Expected links |
|---|---|---|---|---|
| λ* − 0.01 (13.67984) | 178.78538144 | 178.81904 | Milan | L24, L15 |
| λ* + 0.01 (13.69984) | 178.97270144 | 178.93904 | Paris | L06, L14 |
| λ* | equal | equal | no winner predicted | Dijkstra cost equals both route costs within 1e-9 |

The cost gap at 0.01 either side of λ* should be 3.366 × 0.01 = £0.03366 in each direction.

**Note on process:** my first-hand calculations contained two arithmetic slips (a wrong Milan price, 50.634 instead of 50.66, and an addition error). I found them by checking that the gaps on either side of λ* should be equal. The figures above are the corrected ones.

**At λ\*:** the result is not checked for which route wins, because the two costs are equal and the choice depends on tie-breaking and floating-point rounding.

**Actual result – first run (Sat 21 Nov 2026, 15:36):**
| λ (£/hour) | Dijkstra cost (£) | Cities | Links |
|---|---|---|---|
| 13.679840 (λ* − 0.01) | 178.78537743 | Lyon, Milan, Zurich | ['L24', 'L15'] |
| 13.699840 (λ* + 0.01) | 178.93903743 | Lyon, Paris, Zurich | ['L06', 'L14'] |
| 13.689840 (λ*) | 178.87903743 | Lyon, Paris, Zurich | ['L06', 'L14'] |

**Comparison with prediction:** The winning routes and links matched on both sides of the break-even: Milan below, Paris above. The costs differed from the hand-calculated figures by about 4.0 × 10⁻⁶ (Milan) and 2.6 × 10⁻⁶ (Paris). The hand calculation used the rounded break-even (13.68984), and the code used the unrounded value (about 13.6898396), so each λ in the code was lower by about 4.3 × 10⁻⁷; multiplied by each route's time, this accounts for the differences. This was a rounding difference in my prediction, not a fault in the code.

**Assertion run (Sat 21 Nov 2026, 15:47):** An assertion cell compared the Dijkstra output with expected values computed from the stored route totals and the unrounded break-even λ*, using a tolerance of 1e-9:
- λ* − 0.01: links ['L24', 'L15'] (Milan), cost matches the Milan formula.
- λ* + 0.01: links ['L06', 'L14'] (Paris), cost matches the Paris formula.
- λ*: Milan and Paris costs are equal, and the Dijkstra cost equals both.

All assertions passed.

**Sanity check (Sat 21 Nov 2026, 16:04):** The Milan-section assertion (below break-even) was deliberately changed to expect the Paris links ['L06', 'L14']. The cell raised an `AssertionError` on that line, so the test can fail. An earlier attempt had passed because the wrong line had been edited, and it was repeated correctly. The line was restored, and the clean rerun (16:06) passed: all assertions passed.

**Note on process:** My first-hand calculations contained two arithmetic slips (a wrong Milan price, 50.634 instead of 50.66, and an addition error). I found them by checking that the cost gaps on either side of λ* should be equal. The predictions above are the corrected figures, written before any test code was run.

**Status:** PASS

**Evidence** Notebook commits 6eff1f1 (assertions pass) and f34a985 (after the sanity check and clean rerun)
### T11 – Regression check: replace inline route-rebuilding loops with rebuild_route()

**Date written:** Sat 21 Nov 2026, 18:25 (before any code changes)

**Aim:** After replacing the inline route-rebuilding loops in T02, T06 and T06b with `rebuild_route()`, routes and costs are identical to the earlier runs.

**Baseline:** a deep copy of `sensitivity_results` (450 entries) taken before any change, plus the T02 and T06 results recorded in this log.

**Prediction before testing:**
| Test | Expected result after the change |
|---|---|
| T02 | Lyon → Milan → Zurich, links L24 + L15, cost £144.32 |
| T06 | Same five results as the original T06 test (table below) |
| T06b | 450 of 450 entries identical to the baseline (route links and cost to 2 dp): 0 differences |
| T06b link counts | Identical top-ten link counts at λ = 0, 5, 10, 20 and 30 |

**T06 expected results (Lyon to Zurich):**
| λ (£/hour) | Expected route | Links | Cost |
|---|---|---|---|
| 0 | Lyon → Milan → Zurich | L24 + L15 | £50.66 |
| 5 | Lyon → Milan → Zurich | L24 + L15 | £97.49 |
| 10 | Lyon → Milan → Zurich | L24 + L15 | £144.32 |
| 20 | Lyon → Paris → Zurich | L06 + L14 | £216.74 |
| 30 | Lyon → Paris → Zurich | L06 + L14 | £276.74 |

**Method:** new cells use `rebuild_route()` and write to new variables. Results are compared with the baseline entry by entry. The original cells are left unchanged until the comparison passes.

**Actual result (Sat 21 Nov 2026):**
| Check | Time | Result |
|---|---|---|
| Baseline saved: `sensitivity_results_original`, `results_lookup_original` | 18:37 | 450 entries each; first entry Amsterdam → Berlin, ('L20',), £24.49 |
| Reproducibility: original T06b loop rerun in the same session, compared with baseline | 19:39 | 450 / 450 entries, 0 differences |
| T06b refactored with `rebuild_route()`, compared with baseline (lambda, source, target, links, cost) | 19:58 | 450 / 450 entries, 0 differences; assertion passed |
| T06b top-ten link counts at λ = 0, 5, 10, 20, 30 | 20:14 | Identical at all five λ values |
| T02 with `rebuild_route()` | 20:20 | Lyon → Milan → Zurich, ['L24', 'L15'], £144.32 |
| T06 (Lyon–Zurich, five λ values) with `rebuild_route()` | 20:24 | All five results matched the prediction table |
| Structural validation of all 450 city sequences | 20:26 | 0 invalid |

All results matched the predictions written before any code was changed.

**Sanity checks:**
- The comparison's assertion was temporarily changed from `== 0` to `== 1` and raised `AssertionError`, which shows the assertion fires; it does not show the comparison can detect a difference.
- A deliberately corrupted city sequence in a scratch copy (first route's start city replaced with "WrongCity") was reported as 1 invalid sequence out of 450 by the structural validation check.
- The baseline comparison was not separately tested with a deliberately altered result, because the corrupted-city test does not exercise it (the comparison checks links and cost, not city sequences). This is a limitation of the evidence.

**Notes:** `rebuild_route()` was already defined directly after `dijkstra()`, so no cells were moved. The original T06b cell and its results were left unchanged, and the refactored version wrote to a separate list.

**Status:** PASS 

**Evidence:** Notebook commit 8da3e92; test log commit f398019
### T05b: Isolated city (unreachable destination)

**Prediction written (before running any code):** Sun 22 Nov 2026, 19:36

**Setup:** The original `dijkstra` (not `dijkstra_with_transfers`) is run on a scratch copy of `G_test` with an isolated node D added (no links). Dataset v1 is not touched.

**Prediction:**
1. `dijkstra(G_scratch, "A", "D")` returns the `distances` and `previous` dictionaries.
2. `distances["D"]` remains `float("inf")`, because D is unreachable.
3. `previous` is initialised as an empty dictionary and only receives entries when a cheaper route is found, so D is absent from `previous`.
4. Calling `rebuild_route(previous, "A", "D")` raises `ValueError` with the exact message `Destination is unreachable` (checked against the code in `rebuild_route`, no full stop).
5. The guard expected to trigger is `if current not in previous:`.

**Failure conditions:** `rebuild_route()` returns an empty or incorrect route, does not raise the expected `ValueError`, or raises an unrelated error.

**Can-it-fail check:** Deliberately use the incorrect expectation that no error is raised. The resulting failed assertion should show that the test detects the `ValueError`. This checks the test's ability to detect an unexpected outcome. It does not independently prove that the guard works correctly or that it would detect an incorrect route.

**Result:** PASS (Sun 22 Nov 2026, about 20:20)

**Setup notes (found while writing the test, not in the committed prediction):**
- First run of `dijkstra` raised `KeyError: 'generalised_cost'`, because `G_test` only stores `price_gbp` and `time_hours` and `dijkstra` reads the stored cost. This was a setup slip, not a test result. `set_generalised_costs(G_scratch, 10)` was added before `dijkstra`, with λ = 10. D has no links, so λ cannot change the expected outcome.
- The scratch graph was created with `G_test.copy()` and D added with `add_node("D")`. Checked: scratch cities A, B, C, D; 3 links; original `G_test` still A, B, C.

**Observed:**
1. `dijkstra(G_scratch, "A", "D")` returned both dictionaries without error.
2. `distances["D"]` = `inf`.
3. `"D" in previous_scratch` = `False`.
4. `rebuild_route(previous_scratch, "A", "D")` raised `ValueError` with the message `Destination is unreachable`.

**Prediction 5 (guard line):** consistent with the `if current not in previous` guard. The line that fired was not observed separately; it is inferred from the matching exception type and message.

**Can-it-fail result:** The same call was run with the wrong expectation (no error raised). It failed with `AssertionError: Expected no error but got ValueError`, so the test can detect the `ValueError`. This does not prove the guard is correct, or that a wrong route would be detected.

**Limitation:** Tested on a 3-city scratch graph with one isolated city and the original `dijkstra` only. `dijkstra_with_transfers` and the real Dataset v1 are not covered by this test.

**Evidence:** Prediction commit 79f8d70; notebook commit ab16fb5 and test log commit fc22d2d
### T07: Interchange model on real Dataset v1 vs brute force

**Predictions worked out (before running any code):** Fri 27 Nov 2026, between about 08:20 and 09:10

**Dataset:** Dataset v1 (git tag `dataset-v1`). Link prices and times are the stored values (times to three decimals).

**Cost rule being tested:** total cost = sum over links of (price_gbp + λ × time_hours) + 0.5λ × (number of links − 1). No penalty at the origin or the destination. Every link is its own service, so every change of link is a service change.

**Function under test:** `dijkstra_with_transfers(G, start, destination, λ)`. It will be compared with a brute-force enumeration of every simple route, trying every parallel link on each hop. The brute force will be written after this prediction is committed.

**Sample:** 8 ordered pairs (source → target, one direction only), λ = 0, 5, 10, 20, 30 £/hour. Four pairs have full numerical predictions (below). Four have a predicted route plus one cost.

**Assumption:** routes that are both dearer and slower than a competing route with at least as few interchanges cannot win. The brute force checks every route, so this is tested.

---

#### 1. Lyon → Zurich (full numerical)

Both candidate routes have two links, so each pays one penalty of 0.5λ. The penalty cannot change the winner. The switch from Milan to Paris stays at about £13.69/h (as in T06c), and every cost is its T06 value plus 0.5λ.

| Route | Links | Price | Time | Cost with penalty |
| --- | --- | --- | --- | --- |
| Via Milan (coach) | L24 + L15 | £50.66 | 9.366 h | 50.66 + 9.866λ |
| Via Milan (rail) | L25 + L15 | £83.38 | 8.016 h | 83.38 + 8.516λ |
| Via Paris | L06 + L14 | £96.74 | 6.000 h | 96.74 + 6.5λ |

| λ | Via Milan L24 + L15 | Via Milan L25 + L15 | Via Paris L06 + L14 | Predicted winner |
| ---: | ---: | ---: | ---: | --- |
| 0 | £50.66 | £83.38 | £96.74 | Milan, L24 + L15 |
| 5 | £99.99 | £125.96 | £129.24 | Milan, L24 + L15 |
| 10 | £149.32 | £168.54 | £161.74 | Milan, L24 + L15 |
| 20 | £247.98 | £253.70 | £226.74 | Paris, L06 + L14 |
| 30 | £346.64 | £338.86 | £291.74 | Paris, L06 + L14 |

---

#### 2. Berlin → Cologne (full numerical)

One-link route against a two-link route, so the penalty can change the winner.

| Route | Links | Price | Time | Interchanges |
| --- | --- | --- | --- | ---: |
| Direct | L21 | £9.99 | 6.400 h | 0 |
| Via Frankfurt | L27 + L11 | £29.16 | 5.067 h | 1 |

| λ | Winner without penalty | Cost | Winner with penalty | Cost |
| ---: | --- | ---: | --- | ---: |
| 0 | Direct (L21) | £9.99 | Direct (L21) | £9.99 |
| 5 | Direct (L21) | £41.99 | Direct (L21) | £41.99 |
| 10 | Direct (L21) | £73.99 | Direct (L21) | £73.99 |
| 20 | Via Frankfurt (L27 + L11) | £130.50 | Direct (L21) | £137.99 |
| 30 | Via Frankfurt (L27 + L11) | £181.17 | Via Frankfurt (L27 + L11) | £196.17 |

**Critical case, λ = 20:** the penalty adds 20 × 0.5 = £10 to the Frankfurt route (£130.50 → £140.50), which reverses the winner (Direct £137.99). The crossover is at about λ ≈ 14.4 without the penalty and λ ≈ 23.0 with it.

L26, L13 and L22 are expected never to win.

---

#### 3. Amsterdam → Paris (full numerical)

| Route | Links | Price | Time | Interchanges |
| --- | --- | --- | --- | ---: |
| Direct | L05 | £35.50 | 3.483 h | 0 |
| Via Brussels (coach, coach) | L19 + L18 | £16.98 | 6.750 h | 1 |
| Via Cologne and Brussels | L10 + L09 + L18 | £61.02 | 8.433 h | 2 |
| Via London (coach, coach) | L17 + L16 | £77.48 | 19.833 h | 1 |

The other three Brussels combinations (L19 + L04, L07 + L18, L07 + L04) are expected never to win. The Cologne and London routes are dearer and slower than L19 + L18 with at least as many interchanges, so they cannot win.

| λ | Winner without penalty | Cost | Winner with penalty | Cost |
| ---: | --- | ---: | --- | ---: |
| 0 | Via Brussels (L19 + L18) | £16.98 | Via Brussels (L19 + L18) | £16.98 |
| 5 | Via Brussels (L19 + L18) | £50.73 | Direct (L05) | £52.915 |
| 10 | Direct (L05) | £70.33 | Direct (L05) | £70.33 |
| 20 | Direct (L05) | £105.16 | Direct (L05) | £105.16 |
| 30 | Direct (L05) | £139.99 | Direct (L05) | £139.99 |

**Critical case, λ = 5:** without the penalty Via Brussels costs £50.73 against Direct £52.915. With the penalty, Via Brussels costs £53.23, so Direct wins. The margin is small (£0.315). The winner changes with the penalty for λ between about 4.92 and 5.67.

---

#### 4. Lyon → Cologne (full numerical)

Lyon connects only to Paris and Milan, so every route to Cologne has at least three links. This pair tests penalty accumulation. The winner is the same with and without the penalty at these λ values. With two changes, each cost is the no-penalty cost plus exactly λ.

| λ | Winning cities | Winning links | Changes | Predicted cost |
| ---: | --- | --- | ---: | ---: |
| 0 | Lyon → Paris → Brussels → Amsterdam → Cologne | L06, L18, L19, L10 | 3 | £59.51 |
| 5 | Lyon → Paris → Brussels → Cologne | L06, L18, L09 | 2 | £104.27 |
| 10 | Lyon → Paris → Brussels → Cologne | L06, L18, L09 | 2 | £148.35 |
| 20 | Lyon → Paris → Brussels → Cologne | L06, L04, L09 | 2 | £214.52 |
| 30 | Lyon → Paris → Brussels → Cologne | L06, L04, L09 | 2 | £276.68 |

At λ = 0, the penalty is zero, and the predicted winner is a four-link route with a runner-up only about £0.68 behind (L06, L18, L09). The Brussels–Paris leg switches from L18 to L04 between λ = 10 and λ = 20.

---

**Failure conditions:** Dijkstra and the brute force disagree on cost (tolerance 1e-9) or on the winning links where the cost is not tied, any prediction above does not match the code, or the function raises an error.

**Can-it-fail check:** change the penalty in the brute force on purpose (for example, to 0.25λ). The comparison should fail on the cases where the penalty matters, such as Berlin → Cologne at λ = 20.

---

#### 5. Frankfurt → Berlin (route + one cost; parallel links)

Single-link routes, so no penalty applies. This pair tests the choice among three parallel links. L27 is cheaper and faster than L13, and cheaper than L22 (£9.99 against £22.49), so it is expected to win at every λ. The only multi-link route (via Cologne, L11 + L21, £29.16, 7.550 h) is dearer and slower than L27.

| λ | Predicted winning route | Link | Predicted cost |
| ---: | --- | --- | ---: |
| 0 | Frankfurt → Berlin | L27 | £9.99 |
| 5 | Frankfurt → Berlin | L27 | £29.575 |
| 10 | Frankfurt → Berlin | L27 | £49.16 |
| 20 | Frankfurt → Berlin | L27 | £88.33 |
| 30 | Frankfurt → Berlin | L27 | £127.50 |

---

#### 6. London → Paris (route + one cost; parallel links)

Single-link routes, so no penalty applies. Rail (L01, £58.00, 2.333 h) and coach (L16, £28.49, 8.333 h) are equal at λ ≈ 4.92. Coach wins below that and rail above it. At λ = 5, rail wins by only £0.49. No indirect route beats the winning direct link at any λ (the cheapest, via Amsterdam and Brussels at λ = 0, costs £65.97).

| λ | Rail L01 | Coach L16 | Predicted winner |
| ---: | ---: | ---: | --- |
| 0 | £58.000 | £28.490 | Coach, L16 |
| 5 | £69.665 | £70.155 | Rail, L01 |
| 10 | £81.330 | £111.820 | Rail, L01 |
| 20 | £104.660 | £195.150 | Rail, L01 |
| 30 | £127.990 | £278.480 | Rail, L01 |

---

#### 7. Lyon → Paris (control; route + one cost)

Direct rail link L06 is expected to win at all five λ values because every alternative is far longer and more expensive. No penalty applies (one link). Predicted cost at λ = 10: £20.85 + 10 × 1.933 = **£40.18**.

---

#### 8. Zurich → Frankfurt (control; route + one cost)

Direct coach link L23 is expected to win at all five λ values, because every alternative is far longer and dearer. No penalty applies (one link). Predicted cost at λ = 10: £16.99 + 10 × 6.333 = **£80.32**.

# Session summary: Mon 30 Nov 2026

## T07: interchange Dijkstra vs brute force (Dataset v1)

| Hash | Message | Role |
|---|---|---|
| `5e7d6f1` | Document test cases for interchange model on Dataset v1 | Test-case design |
| `2430e5a` | T07 Prediction (before running) | Hand predictions, committed before any results |
| `463ede6` | Fix minor typos in FYP_Test_Log.md | 
| `d030ed3` | Complete T07 brute-force reference implementation and tests | tested on G_test |
| `63c3c45` | 40-case comparison run | Comparison cells and output |

### What was done
- Prediction was committed before the comparison was run.
- Wrote `compare_one_case` (sets λ, runs Dijkstra and brute force, compares cost within 1e-9, checks Dijkstra's links are in the optimal set).
- Added Dijkstra cities/links and all optimal routes to the result dictionary for diagnosis.
- Tested on Lyon→Zurich at λ = 10: £149.32, route L24 + L15 via Milan. This matches the hand prediction and the brute force.
- Wrote the 40-case loop (8 pairs × 5 λ) with `try/except`, separate pass/fail/error counts, and a completeness check.

### Result
- **40 passed, 0 failed, 0 errors.** Dijkstra agrees with the brute force on cost and links in every case

### Issues 
- `test_pairs` was overwritten by an earlier route-total cell (3-tuples, e.g. `('Lyon', 'Milan', 564)`). This caused `ValueError: too many values to unpack`. Fixed by renaming to `t07_pairs` and `t07_lambdas`.
- Every case had exactly one optimal route, so tie handling was never exercised (limitation).
- Costs have 3 decimals (e.g. 52.915), so nothing is rounded to 2 decimals.
### Can-it-fail check: prediction (written before running)

**Date written:** Tue 1 Dec 2026, before the scratch run.

**Change under test:** in a scratch copy of the brute force only, the interchange penalty is changed from 0.5λ per change to 0.25λ per change. Dijkstra and the real brute-force functions are not touched. The comparison should fail wherever the penalty matters.

**Expected result: 11 failures out of 40.**

| Pair | λ values expected to fail | Count | Type of failure | Reason |
|---|---|---|---|---|
| Lyon → Zurich | 5, 10, 20, 30 | 4 | Cost only | Both candidate routes have two links, so the penalty cancels in the choice and the winner stays the same, but its cost is lower by 0.25λ in the scratch brute force |
| Berlin → Cologne | 20 | 1 | Cost and route | Frankfurt route: £130.50 + 0.25 × 20 = £135.50, which beats Direct L21 at £137.99. The brute-force winner changes |
| Berlin → Cologne | 30 | 1 | Cost only | The winner (L27 + L11) has one change, so its cost is lower by 0.25λ |
| Amsterdam → Paris | 5 | 1 | Cost and route | Via Brussels: £50.73 + 0.25 × 5 = £51.98, which beats Direct L05 at £52.915. The brute-force winner changes |
| Lyon → Cologne | 5, 10, 20, 30 | 4 | Cost (route may also change) | The winning routes have two changes, so their costs differ; the route is not predicted either way |
| Frankfurt → Berlin | none | 0 | | Winning route is a single link, so no penalty applies |
| London → Paris | none | 0 | | Winning route is a single link |
| Lyon → Paris | none | 0 | | Winning route is a single link |
| Zurich → Frankfurt | none | 0 | | Winning route is a single link |

**Totals:**
- Expected failures: **11**
- Expected passes: **29**
- Expected errors: **0**
- Expected failures at λ = 0: **0**
- Expected failures on single-link pairs: **0**

**How the result will be checked:** the set of failing (pair, λ) cases will be compared with the 11 listed above, not only the count. Any difference will be recorded in the log.

**After the run:** the scratch change is removed, the real functions are rerun, and 40/40 is confirmed again.

### T07 – Results

**Date run:** Mon 30 Nov 2026 (first run); Tue 1 Dec 2026 (rerun after a Colab runtime reset, hand-prediction comparison and can-it-fail experiment)

**Result: PASS**

**What was tested:** `dijkstra_with_transfers` (expanded-state Dijkstra, 30-minute interchange penalty) against an independent brute-force enumeration on Dataset v1, for 8 ordered city pairs × 5 values of λ (0, 5, 10, 20, 30) = 40 cases.

**Method**
- City paths come from my own depth-first search of simple paths. I cross-checked it against `nx.all_simple_paths` on three pairs.
- Parallel links are tried on every hop with `itertools.product`.
- The brute-force cost is computed from raw `price_gbp` and `time_hours`, independent of the stored generalised costs: total = Σ(price + λ × time) + 0.5λ × (links − 1).
- The brute force returns the minimum cost and every route within 1e-9 of it. A case passes if the costs agree within 1e-9 and Dijkstra's links are one of the optimal routes.
- `set_generalised_costs(G, λ)` is called before every Dijkstra run, so no stale costs are used.
- Expected route counts (564, 324 and 906 for three pairs) were computed by an independent script written with AI assistance and compared with my own code.
- Negative λ raises `ValueError` in the brute force, consistent with T08.

**Results**
- 40 of 40 cases passed: cost and links matched, 0 failed, 0 errors.
- Every case had exactly one optimal route, so tie handling was not exercised.
- Costs show floating-point tails (e.g. 99.99000000000001), so neither function rounds its result.

**Comparison with hand predictions (committed 27 Nov, `2430e5a`)**
- 40 of 40 predicted link sequences and 32 of 32 predicted costs matched. Links were compared exactly, and costs were compared with a tolerance of 0.005.
- The prediction values were typed into the comparison cell after the 40-case run had been seen. They were transcribed from the committed log, which is the fixed reference.

**Can-it-fail check**
- Prediction committed before running (`e23ca91`): with a deliberately wrong penalty of 0.25λ per change in a scratch copy of the brute force, 11 of 40 cases should fail.
- Result: exactly those 11 failed, with no unexpected failures and none missing. 9 were cost-only failures and 2 were cost-and-route failures (Berlin → Cologne at λ = 20 and Amsterdam → Paris at λ = 5), as predicted.
- The cost gaps equalled 0.25λ × the number of changes (e.g. Lyon → Zurich: 1.25, 2.5, 5, 7.5; Lyon → Cologne: 2.5, 5, 10, 15), so the comparison detects the penalty.
- The real functions were not edited. The real 40-case comparison was rerun afterwards and passed 40/40.

**Problems during the test (not algorithm failures)**
- A variable name clash: an earlier cell overwrote `test_pairs` with 3-tuples, causing `ValueError: too many values to unpack`. I renamed the T07 variables to `t07_pairs` and `t07_lambdas`.
- The Colab runtime reset between sessions. The first rerun of the loop recorded 40 `NameError`s because the functions were not defined. The cells were rerun in order, and the rerun reproduced the earlier results.

**Limitations**
- 8 directed pairs on a 10-city, 27-link graph; this is a sample, not every pair.
- No ties between optimal routes, so the tie-handling logic was not exercised.
- The brute force uses the same penalty rule as Dijkstra, so this test checks that the algorithm implements the rule correctly. It does not check that the rule matches real-world interchange behaviour.

**Evidence (commits):**
- `5e7d6f1` – test-case design
- `2430e5a` – prediction, before running
- `463ede6` – typo fixes only
- `d030ed3` – brute-force reference implementation
- `63c3c45` – 40-case comparison run
- `50ea8d4` – hand-prediction comparison
- `e23ca91` – can-it-fail prediction, before running
- `6334ad3` – can-it-fail experiment and final rerun
## T12 — Lexicographic comparison (fewest changes, then price)

**Purpose:** compare the λ-based interchange Dijkstra with a separate search that minimises the number of changes first and then the total ticket price, on the same graph. Decisions: D21 and D22. Journey time is recorded but does not affect the choice, and λ is not used.

**Method:**
- Key = (changes, price in whole pence). A change is any switch of link between consecutive hops; there is no change at the origin.
- Equal keys are treated as equally optimal, with no further tie-break.
- The search is `dijkstra_lexicographic`, a copy of the interchange Dijkstra with the key in place of the cost.

### T12a — Tiny graph (A–B–C)

**Prediction (written 4 Dec 2026, before running):**

Graph: T1 A→B £20.00, 2.0 h; T2 B→C £20.00, 2.0 h; T3 A→C £42.00, 4.2 h.

| Journey | Expected key (changes, pence) | Cities | Links | Time (links only) |
|---|---|---|---|---|
| A → C | (0, 4200) | A → C | T3 | 4.2 h |
| A → B | (0, 2000) | A → B | T1 | 2.0 h |
| B → C | (0, 2000) | B → C | T2 | 2.0 h |

For A → C, the route via B has key (1, 4000): cheaper and shorter, but one change, so the lexicographic method rejects it. At λ = 0 the existing method is predicted to choose A → B → C (£40 against £42). Journey time is the sum of link times only; the 30-minute interchange allowance is not included.

**Results (4 Dec 2026):**

| Journey | Key | Cities | Links | Time | Matches prediction |
|---|---|---|---|---|---|
| A → C | (0, 4200) | A → C | T3 | 4.2 h | Yes |
| A → B | (0, 2000) | A → B | T1 | 2.0 h | Yes |
| B → C | (0, 2000) | B → C | T2 | 2.0 h | Yes |

All three lexicographic results matched the predictions. For A → C, the direct link was chosen over the cheaper route via B, which has key (1, 4000), because it has fewer changes.

Old method at λ = 0: A → B → C via T1 and T2, cost £40.00 (the cheapest by ticket price, since time and the interchange penalty have no weight at λ = 0). Lexicographic method: A → C via T3, key (0, 4200). The two methods choose different routes, as predicted.

**Status:** T12a PASS (3 of 3 lexicographic predictions and the old-method prediction matched).

**Commit:** `7200b81` (results)

### T12b — Dataset v1: predictions and reference check

**Prediction (written 5 Dec 2026, before running):**

Key = (changes, price in whole pence). Times are the sum of the link times only (no interchange allowance). I made predictions by finding the fewest-change routes in the dataset, then the cheapest among those; I checked each prediction against the CSV before I ran any code.

| Pair | Key (changes, pence) | Cities | Links | Time |
|---|---|---|---|---|
| Lyon → Zurich | (1, 5066) | Lyon → Milan → Zurich | L24, L15 | 9.366 h |
| Berlin → Cologne | (0, 999) | Berlin → Cologne | L21 | 6.400 h |
| Amsterdam → Paris | (0, 3550) | Amsterdam → Paris | L05 | 3.483 h |
| Lyon → Cologne | (2, 6019) | Lyon → Paris → Brussels → Cologne | L06, L18, L09 | 7.816 h |
| Frankfurt → Berlin | (0, 999) | Frankfurt → Berlin | L27 | 3.917 h |
| London → Paris | (0, 2849) | London → Paris | L16 | 8.333 h |
| Lyon → Paris | (0, 2085) | Lyon → Paris | L06 | 1.933 h |
| Zurich → Frankfurt | (0, 1699) | Zurich → Frankfurt | L23 | 6.333 h |

No ties are expected in any pair. Zurich → Frankfurt (L23, £16.99) is the edge where `int(p*100)` and `round(p*100)` differ (1698 vs 1699).

**Prediction commit:** `228fbf6`

**Reference method:** **Reference method:** exhaustive enumeration, independent of `dijkstra_lexicographic`. City paths are enumerated with `nx.all_simple_paths` on a simple copy of the graph (`nx.Graph(G)`), and every combination of parallel links along each city path is generated from the original `G` with `itertools.product`. It does not use Dijkstra's distance table, priority queue, change test or scoring. For each route, it computes changes and price (in whole pence) from the link IDs and edge prices, and keeps every route that shares the smallest key, so ties don't depend on discovery order. Changes are cross-checked as links − 1. Assumption: routes visit each city at most once, since a repeated city only adds price.

**Finding during reference build (5 Dec 2026):** the first version of the reference used `nx.all_simple_paths` directly on the MultiGraph. For Berlin → Cologne, it returned two identical optimal routes (L21 twice) instead of one, because the city path is returned once per parallel link (L21 and L26). The key was correct, but a tie would have been reported falsely. Fixed by enumerating city paths on a simple copy of the graph (`nx.Graph(G)`) and reading the links from the original `G`.After the fix: Berlin → Cologne gives (0, 999) with one route (L21); Lyon → Zurich gives (1, 5066) with one route (L24, L15); the tiny graph A → C gives (0, 4200) with one route (T3).

**Results (5 Dec 2026):** all 8 pairs PASS (64 of 64 checks), 0 FAIL, 0 ERROR.

For each pair, the following eight checks passed: reference key matches the prediction; no ties (exactly one optimal route); predicted links are reference-optimal; Dijkstra key matches the reference; Dijkstra links are reference-optimal; Dijkstra time matches the reference route; Dijkstra time matches the prediction (tolerance 1e-6); predicted cities match Dijkstra's route.

**What this shows and does not show:** on these 8 pairs `dijkstra_lexicographic` agrees with the exhaustive reference on key, route and time. The predictions matched too, but they were checked against the CSV by AI before running, so that agreement is weaker evidence than the Dijkstra-versus-reference agreement, which is independent. The 8 pairs are the same as in T07 and are a small sample of the 90 ordered pairs. No tie cases occurred, so the "equally optimal" rule was not exercised on this dataset.

**Commit:** `7c97f74` (results)

### T12c — Can it fail? (key order swapped)

**Prediction (written 5 Dec 2026, before running):**

Experiment: in a scratch copy of `dijkstra_lexicographic` (the real function is left unchanged), swap the key order to (price in pence, changes), so the search minimises price first and changes second. The tuple is then written (price, changes). Compare with the lexicographic predictions from T12b.

Predicted: exactly 2 of the 8 pairs change route; the other 6 keep the same route (their cheapest route is also their fewest-change route).

| Pair | Predicted swapped key (pence, changes) | Predicted route | Links | Changed from T12b? |
|---|---|---|---|---|
| Lyon → Zurich | (5066, 1) | Lyon → Milan → Zurich | L24, L15 | No |
| Berlin → Cologne | (999, 0) | Berlin → Cologne | L21 | No |
| Amsterdam → Paris | (1698, 1) | Amsterdam → Brussels → Paris | L19, L18 | **Yes** |
| Lyon → Cologne | (5951, 3) | Lyon → Paris → Brussels → Amsterdam → Cologne | L06, L18, L19, L10 | **Yes** |
| Frankfurt → Berlin | (999, 0) | Frankfurt → Berlin | L27 | No |
| London → Paris | (2849, 0) | London → Paris | L16 | No |
| Lyon → Paris | (2085, 0) | Lyon → Paris | L06 | No |
| Zurich → Frankfurt | (1699, 0) | Zurich → Frankfurt | L23 | No |

If the test works as intended, the T12b check must FAIL on exactly these 2 pairs (Amsterdam → Paris and Lyon → Cologne) and PASS on the other 6. Any other result means the T12b check is not sensitive to key order.

As in T12b, the predictions were checked against the CSV by AI before running.

**Prediction commit:** `d795e94`

**Tiny-graph sanity check for the scratch function (prediction written 6 Dec 2026, before running):**

Before running the eight pairs, I check the swapped-key scratch function `dijkstra_swapped` (key = (price in pence, changes)) on the tiny graph A–B–C (T1 A→B £20.00, 2.0 h; T2 B→C £20.00, 2.0 h; T3 A→C £42.00, 4.2 h).

| Call | Expected key (pence, changes) | Cities | Links | Time |
|---|---|---|---|---|
| `dijkstra_swapped(G_tiny, "A", "C")` | (4000, 1) | A → B → C | T1, T2 | 4.0 h |

Reason: price is compared first, so the £40.00 route via B beats the £42.00 direct route, even though it has one change. This is the opposite of the real lexicographic result for A → C, which is (0, 4200) via T3.

**Results (6 Dec 2026):**

Tiny-graph check (prediction `cecf71a`): `dijkstra_swapped(G_tiny, "A", "C")` returned key (4000, 1), cities A → B → C, links T1, T2, time 4.0 h. Matches the prediction.

Eight pairs (prediction `d795e94`): all 8 pairs matched the T12c predictions for the swapped function (key, cities, links): 8 PASS, 0 FAIL, 0 ERROR.

Can-it-fail check: converting the swapped key back to (changes, price), the T12b comparison differed for exactly Lyon → Cologne and Amsterdam → Paris, and the route changed for exactly those two pairs. The other six pairs were unchanged. This is the predicted set, with no extra and no missing pairs, so the T12b comparison is sensitive to key order.

| Pair | Swapped route (price first) | Changed from T12b? |
|---|---|---|
| Amsterdam → Paris | Amsterdam → Brussels → Paris (L19, L18), 1698 p, 1 change | Yes (T12b: direct L05, 3550 p, 0 changes) |
| Lyon → Cologne | Lyon → Paris → Brussels → Amsterdam → Cologne (L06, L18, L19, L10), 5951 p, 3 changes | Yes (T12b: L06, L18, L09, 6019 p, 2 changes) |
| Other six pairs | same route as T12b | No |

**Status:** T12c PASS.

**Commit:** `eb52015` (results). Predictions: `d795e94` (eight pairs), `cecf71a` (tiny graph).

### T12 summary

| Check | Result |
|---|---|
| T12a tiny graph | PASS |
| T12b Dataset v1 vs reference | PASS |
| T12c can-it-fail | PASS |

**Limitations:**

- T12b and T12c use 8 pairs out of 90 ordered pairs, the same pairs as T07. No pair had tied best keys, so the "equally optimal" rule was not exercised on Dataset v1.
- The predictions were checked against the CSV by AI before running (T12b and T12c), so agreement with the predictions is weaker evidence than the Dijkstra-versus-reference agreement.
- The lexicographic rule is my adaptation of the principle in Del Mundo et al. (2026), not an exact implementation. Journey time is recorded but not optimised, and λ is not used.
- The reference assumes routes visit each city at most once.
- T12c tests that the T12b comparison is sensitive to key order. It does not test every other possible bug.

**AI use:** AI helped me design the comparison and review my reasoning; I wrote the search code and the tests myself.

## T13 — Side-by-side comparison: λ-based interchange Dijkstra vs lexicographic rule

**Purpose:** show, for the 8 test pairs and λ = 0, 5, 10, 20, 30, where the λ-based method (`dijkstra_with_transfers`, cost = price + λ × time + 0.5λ per change) and the lexicographic method (`dijkstra_lexicographic`, key = (changes, price)) choose the same route and where they differ. This is the comparison requested at the 27 Nov supervisor message.

**Prediction (written 6 Dec 2026, before running):** "same" means the two methods choose the same sequence of links.

| City pair | λ=0 | λ=5 | λ=10 | λ=20 | λ=30 |
|---|---|---|---|---|---|
| Lyon → Zurich | SAME | SAME | SAME | DIFFERS | DIFFERS |
| Berlin → Cologne | SAME | SAME | SAME | SAME | DIFFERS |
| Amsterdam → Paris | DIFFERS | SAME | SAME | SAME | SAME |
| Lyon → Cologne | DIFFERS | SAME | SAME | DIFFERS | DIFFERS |
| Frankfurt → Berlin | SAME | SAME | SAME | SAME | SAME |
| London → Paris | SAME | DIFFERS | DIFFERS | DIFFERS | DIFFERS |
| Lyon → Paris | SAME | SAME | SAME | SAME | SAME |
| Zurich → Frankfurt | SAME | SAME | SAME | SAME | SAME |

Expected totals: 29 SAME, 11 DIFFERS. The lexicographic route does not depend on λ. The predictions were derived from the T07 and T12b predictions and AI-checked against the CSV before running.

**Results (6 Dec 2026):** T13 PASS. 40 comparison rows (8 pairs × 5 λ values); 29 SAME and 11 DIFFERS, as predicted; 0 prediction mismatches; 0 search errors; 0 consistency failures (the λ-based search cost equals the independently computed generalised cost in all 40 rows, and the lexicographic key equals the helper's changes and price for all 8 pairs); 0 invariant failures (the lexicographic route never costs less than the λ-based route in generalised cost, never has more changes, and for equal changes is never more expensive in price; identical routes have identical metrics). Full table: `results/t13_comparison.csv`.

**Findings:** The 40-row comparison produced 29 SAME and 11 DIFFERS, with no prediction mismatches, consistency failures, invariant failures or search errors. No ties occurred in the tested routes.

Across the 11 differing rows, the lexicographic method never used more changes than the λ-based method (Δchanges was either 0 or −1). At λ=0, the lexicographic route was faster and had fewer changes, but cost more in the two differing cases: Lyon → Cologne by £0.68 and Amsterdam → Paris by £18.52.

At λ≥20 (and from λ=5 for London → Paris), the lexicographic route was cheaper but slower in every differing case. For London → Paris, lexicographic selected L16 (£28.49, 8.333 h), while the λ-based method selected L01 (£58.00, 2.333 h). The λ-based route's cost advantage was £0.49 at λ=5 and grew to £150.49 at λ=30. The switch occurs at approximately £4.92/h (£29.51 ÷ 6 h).

Berlin → Cologne at λ=30 was the one differing case where the λ-based method accepted an extra change, paying £19.17 more to save 1.333 hours. The change penalty is λ × 0.5 per change, so its monetary value varies with λ; it is not a fixed charge.

The lexicographic method prioritises fewer changes, then lower ticket price. The λ-based method minimises generalised cost, combining ticket price and journey time, including the λ-dependent change penalty. Across all 40 rows, Δcost (lex − λ) was non-negative, as expected.

**Limitations:** 8 pairs out of 90 ordered pairs, with 5 λ values; the same pairs as T07 and T12. No ties occurred, so the tie rule was not exercised. The comparison is between two objectives on one small dataset (10 cities, 27 links, fares and times from single days in November 2026), so it shows how the rules behave and is not evidence about other networks. I checked the predictions against the CSV before running.

**Commit:** 49e0fca. Prediction commit: 3998045.
## T14 – routing.py reproduces the T13 results (regression check)

**Purpose:** show that moving the routing functions from the notebook into `routing.py` has not changed any result.

**Prediction (written 9 Dec 2026, before running):** a script that imports `routing.py`, loads Dataset v1 and repeats the 8 city pairs × 5 λ values will reproduce all 40 rows of `results/t13_comparison.csv`: the same λ-based links, the same lexicographic links, and the same price, time, changes and generalised cost (price and cost to 2 decimal places, time to 3). Expected: 40 of 40 rows match, 0 mismatches.

**Can-it-fail check (prediction):** if the interchange allowance in `routing.py` is temporarily changed from 0.5 to 0.4 hours, every row where either route has at least one change and λ > 0 will show a different generalised cost, so the check should report mismatches in those rows. Rows where both routes have 0 changes, and all rows at λ = 0, should still match.

**Results:**

Script: `test_t14_regression.py`. It loads Dataset v1 (10 cities, 27 links), reads `results/t13_comparison.csv` read-only, and re-runs all 40 T13 comparisons (8 city pairs × λ ∈ {0, 5, 10, 20, 30}) through `routing.py`. For each row it checks 10 values against the CSV: links, price, time, changes and generalised cost, for both the λ-based and the lexicographic route.

- **First full run: 39 / 40 PASS, 1 FAIL.** The failing row was Row 12 (Amsterdam → Paris, λ = 5). Only the two generalised-cost checks differed by £0.01 (mine £52.91, CSV £52.92). The links, price, time and changes all matched.
- **Cause: rounding, not routing.** The route is L05, price £35.50, time 3.483 h, 0 changes, so the cost is 35.50 + 5 × 3.483 = 52.915, exactly on a half-penny. Python's `round(52.915, 2)` gives 52.91, while pandas/numpy `round(…, 2)` gives 52.92 (checked in both). The T13 notebook rounded with pandas, so the CSV holds 52.92.
- **Change to the test.** The cost and price checks compared rounded values for exact equality, which is stricter than a CSV stored to 2 decimal places can support. I changed the rule to compare the unrounded value with the CSV value within half a penny (price and cost: ≤ 0.005; time: ≤ 0.0005; each plus 1e-9 for floating-point error). Links and changes remain exact matches. This change was made after seeing the failure, and is recorded here for that reason.
  
- **Final run: 40 / 40 PASS, 0 FAIL.** `routing.py` reproduces every T13 result.
  
**Can-it-fail result:** with `INTERCHANGE_HOURS` temporarily set to 0.4, the script reported **30 / 40 PASS, 10 FAIL**, so the check can fail. Nine of the failures were the 9 rows predicted from the CSV (rows 2, 3, 4, 5, 10, 17, 18, 19, 20: a change in either route and λ > 0), all showing different generalised costs. One failure was outside the predicted set: Row 12 (Amsterdam → Paris, λ = 5), where both T13 routes have 0 changes. My prediction was wrong for that row. At 0.4, the λ-based search chose `L19 → L18` (£16.98, 6.75 h, 1 change, cost 52.73) instead of `L05` (£35.50, 3.483 h, 0 changes, cost 52.915). At 0.5 the same alternative costs 53.23, so `L05` wins. A smaller interchange allowance can change the optimal route, not only the cost. The allowance was restored to 0.5, `git diff routing.py` was empty, and a re-run gave 40 / 40 PASS.

**Limitations:**

- This is a regression test: it shows `routing.py` still gives the same answers as T13. It does not show T13's answers are correct. That rests on the T07, T12 and T13 predictions, which were written before running.
- The comparison uses a half-penny tolerance on price and cost (and 0.0005 h on time), because the CSV stores 2 and 3 decimal places. Any error smaller than that would go undetected.
- It covers Dataset v1, 8 city pairs and 5 values of λ only.
- The comparison rule was changed once, after the first run (see above).

**Commit:** Prediction: 1399c61. `routing.py`: 3f3a127. Test script: e09dc78. Results: 40e06a3.

## T15 - Streamlit interface shows the T13 results and meets the interface requirements

**Purpose:** show that the Streamlit app (`app.py`) displays the same routes and costs as `routing.py` and the T13 results, and that the interface behaves as described in `UI_Requirements.md`.

**Prediction (written 26 Dec 2026, before running):** The app code was already complete when these predictions were written. Three route values were taken from `results/t13_comparison.csv` (λ-based columns), not from the app; times were converted to hours and minutes by hand. T15.1 and T15.3 were not seen in the app before these predictions were written. T15.2 and T15.4 to T15.9 were already seen on screen during development (including T15.9, where the CSV filename was temporarily changed and the error message was observed), so for those tests the run confirms the final committed version of the app and records the evidence; it is not an independent prediction.

| Test | Journey | λ | Price | Time | Changes | Generalised cost |
|---|---|---|---|---|---|---|
| T15.1 | Lyon → Zurich | £10 | £50.66 | 9 h 22 min | 1 | £149.32 |
| T15.2 | Berlin → Cologne | £30 | £29.16 | 5 h 04 min | 1 | £196.17 |
| T15.3 | Lyon → Cologne | £10 | £60.19 | 7 h 49 min | 2 | £148.35 |

| Test | Check | Predicted behaviour |
|---|---|---|
| T15.4 | Default λ | The λ control opens at £10/hour. It offers only £0, £5, £10, £20 and £30, and the caption "Available values: £0 \| £5 \| £10 \| £20 \| £30 per hour" is shown. |
| T15.5 | Same origin and destination | The warning "Please choose two different cities." is shown, and no route, table, cards or expander appear below it. |
| T15.6 | Data notice | The text "Indicative fares for Thu 3 Dec 2026, one adult, direct services only. Fares collected 5–6 Nov 2026." is shown under the title. |
| T15.7 | Calculation expander | For Lyon → Cologne at £10 the expander shows the formula "Generalised cost = price + λ × (travel time + 0.5 × changes)" and the example £60.19 + £10 × (7.816 + 0.5 × 2) = £148.35, matching the generalised cost card. |
| T15.8 | Legs table | For Lyon → Cologne at £10, the leg prices add up to £60.19 and the leg times add up to 7.816 h, matching the cards (£60.19, 7 h 49 min). |
| T15.9 | Missing dataset | With the CSV filename temporarily wrong, the message "Route data could not be loaded. Please contact the developer." is shown and no inputs appear. |
| T15.10 | No route found | Cannot be triggered with Dataset v1, because every city pair has a route. The message "No route found between these cities." is checked by code inspection only. |

**Can-it-fail check (prediction):** use Berlin → Cologne with the selector at £30/hour. Expected result with the correct app: route `L27` then `L11`, £29.16, 5 h 04 min, 1 change, generalised cost £196.17. If λ is temporarily hard-coded to 10 in `app.py` for both the search and the cost, the search should choose the direct route `L21` instead: £9.99, 6 h 24 min, 0 changes, generalised cost £73.99. The check should then show a mismatch with T15.2 on route, price, time, changes and cost. This tests whether the selected λ reaches the routing calculation. The hard-coded value will be removed afterwards and `git diff app.py` checked.

**Results (run 26 Dec 2026, `app.py` version `01770c7`):**

| Test | Predicted | Observed | Result |
| --- | --- | --- | --- |
| T15.1 | £50.66, 9 h 22 min, 1, £149.32 | Same (L24 + L15) | PASS |
| T15.2 | £29.16, 5 h 04 min, 1, £196.17 | Same (L27 + L11) | PASS |
| T15.3 | £60.19, 7 h 49 min, 2, £148.35 | Same (L06 + L18 + L09) | PASS |
| T15.4 | Default £10, five values, caption | Same | PASS |
| T15.5 | Warning only | Same | PASS |
| T15.6 | Data notice text | Same | PASS |
| T15.7 | Expander worked example, Lyon → Cologne | £60.19 + £10 × (7.816 + 0.5 × 2) = £148.35 | PASS |
| T15.8 | Legs table sums | £60.19 and 7.816 h | PASS |
| T15.9 | Data-not-loaded message, nothing below it | Same; filename restored, `git diff app.py` empty | PASS |
| T15.10 | Code inspection only | `except ValueError` on line 46 of `app.py`; not triggerable | Not run |

**Can-it-fail:** with `lam = 10` added after the slider, Berlin → Cologne at £30 returned direct L21, £9.99, 6 h 24 min, 0 changes, £73.99, as predicted. The expander also showed £10. Change reverted; `git diff app.py` empty.

**Limitations:**
- T15.10 (the "No route found" message) could not be triggered, because all 10 cities are connected and the same-city case is handled first. It was checked by code inspection only (`except ValueError`, line 46 of `app.py`).
- T15.2 and T15.4 to T15.9 were seen on screen during development before the predictions were written, so for those tests the run confirms the final version and records the evidence; it is not an independent prediction. Only T15.1 and T15.3 were unseen.
- The expected route values were taken from `results/t13_comparison.csv`, which comes from `routing.py`, not from an independent source. The test checks that the app shows what `routing.py` produces, not that the routes are the best possible.
- The graph is cached and shared, and `set_generalised_costs` changes it on each search. This is fine for one user, but two users searching at the same time could affect each other's results.
- Only the display and logic were tested, in one browser and one screen size. No other browsers, mobile screens or accessibility checks were done.
- Only three routes were checked in the app. The other 37 T13 cases are covered by the T14 regression script, not by T15.
- No users tested the interface. Usability was not evaluated.

**Commit:** Prediction: 709415a (the commit message says "results and predictions", but it contains predictions only; no test had been run). `app.py`: 01770c7. Results: 6819bf8.

**Note added after the run (26 Dec 2026):** the T15 Purpose says the interface meets `UI_Requirements.md`, but the predictions covered only the behaviours listed above. Comparing the app with the requirements afterwards found requirements that were not tested because they were not built (placeholder, disabled Find Route button) or amended (link ID as a column, decimal hours in the legs table, λ control as five values). These are recorded in `UI_Requirements.md` and D28. The T15 results above are unchanged.

## T16 - λ-aware lexicographic search matches its predicted behaviour

**Purpose:** show that `dijkstra_lexicographic_lambda` (fewest changes first, then the lowest price + λ × time) behaves as designed, and compare it with the λ-based and original lexicographic methods on the same 40 cases as T13.

**Status when the predictions were written (28 Dec 2026):** the function was drafted and committed (`d428b11`, "drafted, not yet run") before these predictions, and has not been run on any city pair. `test_t14_regression.py` was re-run after adding it: 40 / 40 PASS (it does not call the new function). A syntax error from pasting the function was caught by `py_compile` and fixed before any run.

**Method:** the key is `(changes, 60 × price_pence + rate × duration_min)` with `rate = round(λ × 100)`. This equals 60 × (price + λ × time) in pence, so all arithmetic is in integers. The 0.5 hour change allowance is left out of the key, because routes with the same number of changes get the same allowance.

**Prediction (written 28 Dec 2026, before running):** the predictions come from the T13 table (`results/t13_comparison.csv`). For each of the 40 rows:

- **Case A:** T13 says SAME (λ-based route = lexicographic route). The variant gives that route.
- **Case B:** T13 says DIFFERS and the two routes have the same number of changes. The variant gives the λ-based route.
- **Case C:** T13 says DIFFERS and the λ-based route has more changes. The variant gives the route with the fewest changes and the lowest price + λ × time. At λ = 0 this is always the lexicographic route.

**Assumption:** no two routes have exactly equal cost. If they do, the tie-break may differ.

| Prediction | Expected result |
| --- | --- |
| P1: at λ = 0, all eight pairs match T12 | 8 / 8 |
| P2: the SAME rows match T13 (T07 = T12) | 29 / 29 |
| P4: variant equals T07 | 37 / 40 |
| P4: variant equals T12 | 32 / 40 |

**P3: the 11 rows where T13 says DIFFERS**

| City pair | λ | Case | Predicted route | Price | Time (h) | Changes |
| --- | --- | --- | --- | --- | --- | --- |
| Lyon → Zurich | 20 | B | L06 → L14 | £96.74 | 6.000 | 1 |
| Lyon → Zurich | 30 | B | L06 → L14 | £96.74 | 6.000 | 1 |
| Berlin → Cologne | 30 | C | L21 | £9.99 | 6.400 | 0 |
| Amsterdam → Paris | 0 | C | L05 | £35.50 | 3.483 | 0 |
| Lyon → Cologne | 0 | C | L06 → L18 → L09 | £60.19 | 7.816 | 2 |
| Lyon → Cologne | 20 | B | L06 → L04 → L09 | £90.20 | 5.216 | 2 |
| Lyon → Cologne | 30 | B | L06 → L04 → L09 | £90.20 | 5.216 | 2 |
| London → Paris | 5 | B | L01 | £58.00 | 2.333 | 0 |
| London → Paris | 10 | B | L01 | £58.00 | 2.333 | 0 |
| London → Paris | 20 | B | L01 | £58.00 | 2.333 | 0 |
| London → Paris | 30 | B | L01 | £58.00 | 2.333 | 0 |

**Berlin → Cologne at λ = £30 (case C), manual comparison.** The two direct links are L21 (£9.99, 384 min, 6.400 h) and L26 (£55.99, 334 min, 5.567 h). Both have zero changes.

- L21: £9.99 + 30 × 6.4 = £201.99
- L26: £55.99 + 30 × 334/60 = £222.99

L21 wins. T07's route has one change, whereas T12 and the variant choose a direct route.

**P5: predicted keys (checks the integer scaling)**

| City pair | λ | Predicted key |
| --- | --- | --- |
| Berlin → Cologne | 30 | (0, 1211940) = 60 × 999 + 3000 × 384 |
| London → Paris | 10 | (0, 488000) = 60 × 5800 + 1000 × 140 |

**Can-it-fail prediction:** the check is to temporarily remove `60 *` before `price_pence` in `edge_cost` in `dijkstra_lexicographic_lambda`. This makes time count 60 times more heavily relative to price. At λ = 0, the time part is zero, so the route choices should be unchanged.

Berlin → Cologne at λ = £5 (rate = 500 pence per hour). Both direct links have zero changes, so the second part of the key decides:

| Link | Correct key (with `60 *`) | Faulty key (without `60 *`) |
| --- | --- | --- |
| L21 (999 pence, 384 min) | 60 × 999 + 500 × 384 = 251,940 | 999 + 500 × 384 = 192,999 |
| L26 (5,599 pence, 334 min) | 60 × 5,599 + 500 × 334 = 502,940 | 5,599 + 500 × 334 = 172,599 |

The correct function chooses L21 (lower key). The faulty function has the lower key for L26, so it should choose L26.

Predicted T13 SAME failure: Berlin → Cologne at λ = £5. T07 and T12 both select L21, but the faulty function is expected to select L26. Other SAME rows at λ > 0 may also fail; this is the one predicted row.

**Results:**

**First run (28 Dec 2026, after the predictions commit `4f3fe86`):** spot check with `t16_spotcheck.py` on the two P5 cases.

| Case | Predicted key | Observed key | Route | Result |
| --- | --- | --- | --- | --- |
| Berlin → Cologne, λ = 30 | (0, 1211940) | (0, 1211940) | L21 | PASS |
| London → Paris, λ = 10 | (0, 488000) | (0, 488000) | L01 | PASS |

**Comparison run (28 Dec 2026):** `test_t16_comparison.py` on the 40 rows of T13, saved as `results/t16_comparison.csv`.

| Prediction | Predicted | Observed | Result |
| --- | --- | --- | --- |
| P1: at λ = 0, variant matches T12 | 8 / 8 | 8 / 8 | PASS |
| P2: SAME rows match T07 | 29 / 29 | [29 / 29 from your screenshot] | PASS |
| P3: the 11 DIFFERS rows (route, price, time, changes) | 11 / 11 | 11 / 11 | PASS |
| P4: variant equals T07 | 37 / 40 | 37 / 40 | PASS |
| P4: variant equals T12 | 32 / 40 | 32 / 40 | PASS |

Overall: `T16 RESULT: 5 / 5 checks PASS, 0 FAIL`. The predictions were not changed after the run.

**Can-it-fail result:** with `60 *` removed from `edge_cost` (time weighted 60 times more heavily against price), the script reported `T16 RESULT: 1 / 5 checks PASS, 4 FAIL`:

| Check | Correct function | With the fault |
| --- | --- | --- |
| P1 (λ = 0) | 8 / 8 PASS | 8 / 8 PASS |
| P2 (SAME rows match T07) | [your correct count] | 22 / 29 FAIL |
| P3 total | 11 / 11 PASS | 8 / 11 FAIL |
| P4 equals T07 | 37 / 40 PASS | 28 / 40 FAIL |
| P4 equals T12 | 32 / 40 PASS | 24 / 40 FAIL |

As predicted, Berlin → Cologne chose L26 instead of L21 at λ = 5 (and at λ = 10, 20, and 30), and at λ = 0 nothing changed. More rows failed than the one predicted: 7 of the 29 SAME rows changed route. The fault was removed afterwards; `git diff routing.py` was empty, and the script returned to 5/5 PASS.

**Limitations:**

- The predictions and the 40 cases both come from T13, so this checks the variant against T13's routes, not against an independent implementation.
- Only the 8 city pairs and 5 values of λ in T13 were tested.
- The no-ties assumption was not checked separately; no result contradicted the predictions.
- The key uses minutes (`duration_min`), while the other methods use the rounded `time_hours`; all prices, times and changes in the table were measured with `evaluate_route`.
- The expected routes for P3 are hard-coded in the script, copied from the predictions above.
- The can-it-fail check tests one kind of fault (a scaling error), so it does not show that no other bug exists.
- The variant is not part of the app (D24).

**Commit:** Function: d428b11 (before the predictions; not run). Predictions: 4f3fe86. Spot check script: 63a0381. Comparison script and table: ea33c53. Results: a5397b9.
