# UI requirements: Planning Europe My Way

Status: draft, 6 Dec 2026. Scope decision: D24 (λ-based method only).

## Purpose
A simple web interface (Streamlit, built from a Figma prototype, D23) that lets a user choose an origin, a destination and a value of time (λ), and see the route found by the λ-based interchange Dijkstra on Dataset v1.

## 1. Inputs
| Input | Purpose | Notes |
| --- | --- | --- |
| Origin city | Starting city | Dropdown with placeholder "Select a city…" |
| Destination city | Arrival city | Dropdown with placeholder "Select a city…" |
| λ (£/hour) | Value of time | [Decision needed: slider £0–£30/h with presets, or five fixed values.] Only £0, £5, £10, £20 and £30/h were tested (T07, T13). Negative λ is rejected (T08). |

Cities: London, Paris, Brussels, Amsterdam, Cologne, Frankfurt, Berlin, Lyon, Zurich, Milan.

The Find Route button stays disabled until both cities are selected.

## 2. Outputs (Frame 1: single route result)
| Output | Detail |
| --- | --- |
| Route | City-to-city sequence |
| Legs | For each leg: from → to, operator, mode, price, travel time. The link ID (for example L06) is shown as small secondary text. |
| Total price | £, two decimal places |
| Travel time | Hours and minutes. Label: travel time, excluding waiting at changes (Dataset v1 has no waiting times). |
| Changes | Number of service changes |
| Generalised cost | £, at the selected λ, including the change penalty of 0.5 × λ per change |
| How was this calculated? | Collapsible section, closed by default. Shows the formula (generalised cost = price + λ × (travel time + 0.5 × changes)) with the values used, for example £58.00 + £10 × (2.333 + 0.5 × 0) = £81.33. Explains that each change adds 0.5 hours of travel time, valued at λ. |

Data notice shown on the screen: "Indicative fares for Thu 3 Dec 2026, one adult, direct services only. Fares collected 5–6 Nov 2026." (PLESI: honest labelling of prices.)

## 3. Errors and validation (Frame 3)
| Situation | Expected behaviour | Notes |
| --- | --- | --- |
| No origin or destination selected | Find Route disabled; no message needed | Placeholder prevents the state |
| Same origin and destination | "Please choose two different cities." | UI rule. The routing function itself accepts this and returns cost 0 (T10). |
| Invalid λ | "Please select a valid λ value." | Only possible with a free number box. A slider or presets cannot produce it. Negative λ raises ValueError (T08). |
| No route available | "No route found between these cities." | Catch `ValueError("Destination is unreachable")`. All 10 cities are connected in Dataset v1, so test with a modified graph (as in T05). |
| Route data could not be loaded | "Route data could not be loaded. Please contact the developer." | Check at start-up that the dataset has 27 links and 10 cities. Retrying does not help. |

## 4. Out of scope (this version)
- The lexicographic method is not in the UI. The comparison is reported in the experiments chapter (T13, `results/t13_comparison.csv`) and can be shown in the demo.
- Weather, other travel dates, multiple passengers, booking.

## 5. Testing the UI (planned as T14)
- Choose input combinations, write the expected screen output first, then compare. Expected values come from the T07 and T13 results for the same inputs.
- Check each error state.
- Predictions are committed before the UI is run.

## 6. Ethics
Any user testing needs ethics approval before it starts. Not yet checked.
