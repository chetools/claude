# Flow records — heat exchanger network page (locked 2026-12-03, before drafting)

Project records for the revision under the WASM educational page skill (§2A).
These records are not page content.

## Audience contract

- Floor: a BS chemical engineering student who has completed heat transfer
  (energy balances, log-mean temperature difference, overall coefficients)
  and thermodynamics, but has not studied process synthesis: pinch analysis,
  LP/MILP/NLP optimisation and simulated annealing are new.
- Working band: a student in a process design course who has met the pinch
  and the problem table once, and reads Python.
- Ceiling: the instructor assigning the page — judges whether the sequence
  teaches the sequential synthesis method and whether the numbers and limits
  are stated at the points where a reader would act on them.

## Panel map (order after this revision)

Landing (page header) → Theory → App → Python (Code) → Rust → Rust vs Python
→ Performance → Benchmarks.

| Step | Panel | Question it answers | Question it hands on |
|---|---|---|---|
| Landing | header intro + metrics | What is designed here, why does it cost money, and what does the default case give? | What relations produce those numbers? |
| 1 | Theory | What is the problem, what does a network cost, and how do the LP, MILP and NLP steps compute a design in sequence? | Can the reader run the steps and change the inputs? |
| 2 | App | What do the steps give for a chosen case, and what does a hand-built or annealed network cost? | How is the calculation implemented in Python? |
| 3 | Python (Code) | How does the reference implementation carry out each step, cell by cell? | How does the same calculation run at browser speed? |
| 4 | Rust | How does the Rust solver mirror the Python, and why is it fast? | Do the two implementations agree? |
| 5 | Rust vs Python | Do the page and the Python reference agree at the reader's inputs? | How large is the speed difference, measured? |
| 6 | Performance | How large is the speed-up, and can a GPU help? | How do the page's results compare with published optima? |
| 7 | Benchmarks | How close does the page's optimizer come to published results? | — (closing panel; refers back to the Theory key points) |

## Prerequisite ledger (first introduction → later uses)

| Concept / symbol | First introduced | Later uses |
|---|---|---|
| hot/cold stream, supply/target temperature $T^\text{in}, T^\text{out}$ | Landing (words), Theory §1 (symbols) | everywhere |
| heat-capacity flow rate $F$ [kW/K], duty $Q = F\lvert\Delta T\rvert$ [kW] | Theory §1 | §§4–8, walkthrough steps 1, 5–8 |
| exchanger minimum approach temperature, EMAT [K] | Landing (words: minimum approach temperature), Theory §1 (name + symbol) | sidebar ($\Delta T_\text{min}$ label), §§4, 6, 7, App |
| total annualised cost, TAC [\$/yr] | Landing (words), Theory §1 (equation) | §§5, 7, 8, App metrics, Benchmarks |
| forbidden match; material incompatibility; penalty factor | Landing (words), Theory §1 | App matches grid, §§4–5 |
| area $A$ [m²], overall coefficient $U$, $\Delta T_\text{lm}$ | Theory §2 | §§6–7, walkthrough steps 3, 8 |
| cost laws, CEPCI, annualisation factor AF, $i$, $n$ | Theory §2 | sidebar, walkthrough step 3 |
| operating hours $H$, energy prices, utility price build-up | Theory §3 | sidebar price box, walkthrough step 2 |
| problem table, pinch, $Q_{H,\min}$, $Q_{C,\min}$ | Theory §4 | walkthrough step 5, App charts |
| transshipment LP (linear programming), $q_{ijk}$, $R_{ik}$ | Theory §4 | walkthrough step 6, App step 1 |
| MILP (mixed-integer linear programming), $y_{ab}$, $U_{ab}$, $w_{ab}$ | Theory §5 | walkthrough step 7, App step 2 |
| stage-wise superstructure, stages $K$, stage temperatures $t_{i,k}$ | Theory §6 | walkthrough step 8, App grid/optimizer |
| barrier NLP (nonlinear programming), $\varphi$, scale $s$, barrier weight $\tau$, slacks $\sigma_c$, penalty weight $\mu$ | Theory §7 | walkthrough steps 9–10 |
| simulated annealing, acceptance $\min(1, e^{-\Delta/T})$ | Theory §8 | walkthrough step 11, App optimizer, Performance |
| sequential step 3 (placement) | Theory §9 | App step 3 |

Known first-use defects at lock time (to fix in revision): EMAT used in
Theory §1 before its name is expanded; LP/MILP/NLP used unexpanded in the
landing intro; CEPCI, COP and L-BFGS unexpanded at first use; the NLP scale
$s$ in Theory §7 undefined; the sidebar label uses $\Delta T_\text{min}$
where the text uses EMAT without stating the two are the same quantity.

## Carried-through example

The default case (oxidation unit, illustrative) is carried through the
landing, the Theory roadmap and the walkthrough: EMAT 10 K; LP utility cost
target with restrictions 69,975 \$/yr; restriction penalty 49,859 \$/yr;
MILP fewest matches 7. Guided first look: set EMAT to 5 K in the sidebar and
the LP utility cost target falls to 56,680 \$/yr (computed with the page's
own model, 2026-12-03). EMAT 20 K is infeasible for this case and is not used
as an example change.
