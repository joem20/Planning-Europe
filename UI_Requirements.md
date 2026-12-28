# UI requirements: Planning Europe My Way

Status: updated 26 Dec 2026 after building and testing the app (T15). Scope decision: D24 (λ-based method only). Changes from the 6 Dec draft are marked "Amended" or "Not built", with reasons (see D28).

## Purpose
A simple web interface (Streamlit, built from a Figma prototype, D23) that lets a user choose an origin, a destination and a value of time (λ), and see the route found by the λ-based interchange Dijkstra on Dataset v1.

## 1. Inputs

| Input | Purpose | Notes |
| --- | --- | --- |
| Origin city | Starting city | Dropdown. Amended 26 Dec: no placeholder; the list opens on the first city (Amsterdam). Reason: simpler for the prototype; the same-city case is handled by a warning (section 3). |
| Destination city | Arrival city | Dropdown. Amended 26 Dec: as for origin. |
| λ (£/hour) | Value of time | Five fixed values (£0, £5, £10, £20, £30) on a slider, default £10, with a caption listing the values (D25). Only these values were tested (T07, T13). Negative λ is rejected in `routing.py` (T08) and cannot be chosen in the interface. |

Cities: London, Paris, Brussels, Amsterdam, Cologne, Frankfurt, Berlin, Lyon, Zurich, Milan.

Not built (26 Dec): the Find Route button is always enabled, instead of being disabled until both cities are selected. If both cities are the same, the warning is shown (T15.5).


## 2. Outputs (Frame 1: single route result)
| Output | Detail |
| --- | --- |
| Route | City-to-city sequence |
| Legs | For each leg: from, to, operator, mode, price, travel time. Amended 26 Dec: the link ID is a table column ("Link ID"), not small text, so each leg can be traced to the dataset. Leg times are decimal hours so they match the worked example in the expander. |
| Travel time | Summary card in hours and minutes. Amended 26 Dec: the card is labelled "Travel time"; the exclusion of waiting at changes (Dataset v1 has no waiting times) is stated in the "How was this calculated?" section. |
| Total price | £, two decimal places |
| Changes | Number of service changes |
| Generalised cost | £, at the selected λ, including the change penalty of 0.5 × λ per change |
| How was this calculated? | Collapsible section, closed by default. Shows the formula (generalised cost = price + λ × (travel time + 0.5 × changes)) with the values used, for example £58.00 + £10 × (2.333 + 0.5 × 0) = £81.33. Explains that each change adds 0.5 hours of travel time, valued at λ. |

Data notice shown on the screen: "Indicative fares for Thu 3 Dec 2026, one adult, direct services only. Fares collected 5–6 Nov 2026." (PLESI: honest labelling of prices.)

## 3. Errors and validation (Frame 3)
| Situation | Expected behaviour | Notes |
| --- | --- | --- |
| Same origin and destination | "Please choose two different cities." | UI rule. The routing function itself accepts this and returns cost 0 (T10). |
| No route available | "No route found between these cities." | Catch `ValueError("Destination is unreachable")`. All 10 cities are connected in Dataset v1, so test with a modified graph (as in T05). |
| No origin or destination selected | Not applicable in the built version | No placeholder (see section 1). |
| Invalid λ | Not applicable in the built version | The slider offers only the five tested values. Negative λ raises ValueError in `routing.py` (T08). |
| Route data could not be loaded | "Route data could not be loaded. Please contact the developer." | Tested in T15.9 (wrong filename). Start-up check on 27 links and 10 cities: not built. `load_graph` does not check the dataset size; the dataset is fixed, and the T14 regression script checks that it has 10 cities and 27 links. |


## 4. Out of scope (this version)
- The lexicographic method is not in the UI. The comparison is reported in the experiments chapter (T13, `results/t13_comparison.csv`) and can be shown in the demo.
- Weather, other travel dates, multiple passengers, booking.

## 5. Differences from the Figma design (26 Dec 2026)

The Figma frames were a draft (D23). The built app follows their content and order; the differences are below.

| Figma | Built | Decision and reason |
| --- | --- | --- |
| Origin and destination side by side | Stacked | Kept; Streamlit default layout. |
| Slider labels 0, 5, 10, 20, 30 under the track | Caption listing the values | Kept; Streamlit does not show tick labels for this slider. |
| Helper text "How much is one hour of your time worth?" | Not built | Not built; the label "Value of time (£ per hour)" is used. |
| Tagline "Cheapest route that values your time" | Not built | Not built; the route is the lowest generalised cost, not the cheapest. |
| Find Route button beside the slider, blue | Below the slider, default style | Kept; cosmetic. |
| Heading "London → Paris" | "Route: A → B → C" line | Kept; shows every stop on routes with changes. |
| Link ID as small text | Table column | Kept; easier to trace legs to the dataset. |
| Data notice at the bottom | Under the title | Kept; visible before searching. |
| "No route found" shown as a warning (yellow) | Shown as an error (red) | Kept; it cannot occur in Dataset v1 (T15.10). |
| Separate detailed breakdown page (Frame 2) | One page with the table, summary cards and expander | Kept; the same content on one page. |
| Interchange penalty as its own line | Included in the formula and worked example | Kept; the formula covers it. |


## 6. Ethics
Any user testing needs ethics approval before it starts. Not yet checked.
