# FYP Supervision Log

| Date | Type | Key points | Decisions / feedback | Actions |
| --- | --- | --- | --- | --- |
| 6 Oct 2026 | First meeting  | My initial idea: a route planner covering all of Europe, balancing cost, journey time, and weather. Discussed keeping an FYP development and decision log. | Supervisor advised the project was too big, and the scope should be reduced. Weather and Europe-wide coverage were dropped before my first proposal. | Reduce scope; write and submit the proposal; start a decision log. |
| Fri 23 Oct 2026, 1:00 pm UK (Teams) | Meeting | Prototype demonstration; project scope, datasets and feedback on direction. | Approved to explore available datasets for the project.  | |
| 11 Nov 2026 |  email| Dataset and routing methodology. | Lambda must be non-negative, because Dijkstra needs non-negative edge costs. The lambda range and the interchange allowance both need justifying. The routing must account for the incoming service, using a state such as (city, incoming_link_id). | Add the negative-lambda check (T08). Research a source for the lambda range. Build the expanded interchange model. |
| Thu 19 Nov 2026 | Meeting (about 10 minutes) | Progress: dataset v1 frozen (27 links, 10 cities); own Dijkstra validated against NetworkX (450 of 450 match); lambda sensitivity analysis; interchange model; direction of links; literature gaps. | 30-minute interchange allowance accepted. Undirected links accepted, with the one-direction data collection stated as a limitation; return-direction data optional if time allows. Supervisor advised researching gaps and comparing with the state of the art. | Build the interchange model and test it (T07). Literature review: gaps and comparison with existing planners; find a source for the lambda range. Finish the route-rebuild function, T06c and T10. Update README and logs. |
| Thu 3 Dec 2026 | Meeting (about 15 minutes) | Progress: T07 complete (interchange Dijkstra matched brute force on 8 pairs × 5 λ values, 40 of 40); λ sweep and break-even result; table of how other papers set cost-function parameters; draft gap (user-chosen λ vs a fixed interchange penalty); questions on same datasets, running other papers' code, and word count. | Compare my method with one other approach; one is enough, more only if time allows. Evolutionary algorithms (PSO, genetic algorithm) mentioned as algorithms to look at. Next step: design and implement the UI. Answers (email, 7 Dec): (1) other papers' datasets may be used; (2) other papers' code may be run, with the report stating that their implementation (available at [source]) was used for the comparison; (3) word count: not sure, to ask the module leader; he would assume it includes the abstract, tables and captions, and normally excludes references.  | Run the comparison with one other algorithm on Dataset v1 and show the results side by side. Start the UI. |
| Mon 7 Dec 2026 | Email (sent to Dr Hamid) | Three questions from the 3 Dec meeting: (1) whether I can evaluate on the same datasets as other papers; (2) whether I can run other papers' code for comparison, and how to describe it in the report; (3) what the report word count includes. Also reported the λ-based vs lexicographic comparison (T13) and that the UI is next. |Reply received the same day (next row)  | Done |
| Mon 7 Dec 2026 | Email (reply from Dr Hamid) | Answers to the three questions (see 3 Dec row). | Word count to be confirmed with the module leader. His assumption: abstract, tables and captions included, references excluded. | Ask the module leader what the word count includes and tell Dr Hamid. |
| Fri 18 Dec 2026 | Meeting | Progress since 3 Dec: T13 comparison, Figma UI design and requirements, routing module complete, T14 regression test in progress. Word count confirmed with the module leader (abstract, tables and captions not included). | Progress good. Start writing the report. Suggested adding CO2 emissions to the lexicographic method (not adopted; see D26). | Start writing the report. Finish T14, then build the Streamlit UI. Prepare the poster in January. |

## Notes
- 19 Nov: the meeting was short, so I emailed a follow-up summary on 19 Nov 2026.
- Weather is not pursued and is recorded as future work (see decision log).
- A full reverse-direction dataset was judged impractical; an optional sample check is planned if time allows.
  
### Supervisor email: feedback on meeting summary (received Thu 26 Nov 2026)

**From:** Dr Hamid  (email, reply to my post-meeting summary)

**Feedback:**
- Freezing Dataset v1 with clear documentation, verifying my Dijkstra against NetworkX (450 comparisons) and the initial λ sensitivity analysis gave the project "a very solid footing".
- Agreed to proceed with the flat 30-minute interchange allowance using the expanded state-space model.
- Keeping links undirected is fine for now, with the single-direction fare collection noted as a limitation. Adding return fares later is optional if time permits.
- Asked me to tell him once the interchange model is running, or if I hit any snags.

**Actions:** Run the real-network check (T07, interchange model vs brute force) and then report back to him. Record the undirected-links decision and the limitation in the decision log, with his approval.

**Status:** tiny-graph test T07a passed (21 Nov). T07 in progress.

---

### Supervisor email: read more research papers (received Thu 26 Nov 2026)

**From:** Dr Hamid  (email)

**Request:** As mentioned in the last meeting, read more research papers related to the problem before the next meeting (Thu 3 Dec 2026).

**Actions:** Read the key papers in full and write notes; keep the source tracker and search log up to date.

**Status:** source tracker built (about 25 entries, most only skimmed so far); full reads in progress.

---

### Supervisor message: further guidance (received, Fri 27 Nov 2026)

**From:** Dr Hamid (message)

**Guidance:**
- Compare other papers' methods with mine, using the same datasets where possible for a fair comparison.
- Try to find a research gap I can improve.
- Good practice (suggestion): find other papers' code on GitHub, run it, compare with my results, and try to improve aspects of it.
- Write a short report of my experiments and results to discuss at the next meeting.
- For the cost function, find out how other papers implement it, which parameters they use, and how they optimise the weights.
- If all of that is done, design and implement a UI and share it for feedback.

**Actions/questions for the next meeting:**
- Finish T07 and write the short experiments report.
- Build a table of cost-function parameters and weight-setting methods from papers I have read.
- Ask: what does "same datasets" mean here, given public timetable code uses data without fares while Dataset v1 has fares?
- Ask: is running other papers' code expected or optional?
- Ask: do the reference list, tables, figures and headings count toward the 8,000 words? (The brief says only that appendices are excluded.)

**Status:** not started, except T07 in progress.
- 3 Dec: I chose a lexicographic rule (fewest changes, then lowest price) as the one comparison, rather than the evolutionary algorithms. I recorded this in the decision log (D21, D22). Evolutionary algorithms are noted as future work.
  
