# Triage and decision log — traversal loop 1 (2026-12-03)

Readers: floor student, working-band student, professor (blind, reading copy
v0, current panel order). Triage against the locked flow records, the writing
skill (Rules 1–37) and the code (`hen.py`, the fact base). Invariants:
`pre-revision-numbers.json` (numbers in prose must not change unless a logged
finding requires it); `solver/ref.json` sha256 prefix 341c43cb220c8782
(unchanged — solver not touched).

## Accepted

- A1 Panel order: Theory first, App second (all three readers; skill §2).
- A2 Landing rewritten: LP/MILP/NLP expanded at first use; stakes quantified
  on the default case; guided first look (EMAT 10 K → 5 K, LP utility cost
  target 69,975 → 56,680 $/yr, computed with the page model).
- A3 EMAT expanded at first use (Theory §1) and identified with the sidebar's
  ΔTmin.
- A4 TAC symbols $C_\text{ann}$, $c_u$, $Q_u$ defined in prose at the equation.
- A5 §2: AF, $i$, $n$, CEPCI defined before the cost-law detail; $c_f$, $c_v$,
  $\beta$ glossed; ft²/m² switch flagged at the area equation.
- A6 §3: $e_g$, $e_e$, $w_s$, $T_\text{cond}$, $V_\text{make-up}$,
  $P_\text{pump}$, $P_\text{fan}$ defined before the price table.
- A7 §4: pinch defined; the reason for shifting cold temperatures by EMAT
  stated; $Q^H_{ik}$, $Q^C_{jk}$ defined.
- A8 §5: $U_{ab}$ flagged as a load bound, not the overall coefficient.
- A9 §7 and walkthrough: $s$ defined (TAC at the starting point, floored at
  1 $/yr; `optimize_loads` in hen.py).
- A10 §6: $k$ in $q_{ijk}$ flagged as a stage index (an interval index in §4).
- A11 §6: $N_H$, $N_C$ defined (numbers of hot and cold streams).
- A12 Theory order: sequential step 3 moved before simulated annealing
  (§8 step 3, §9 annealing); cross-references updated.
- A13 Walkthrough: $r_s$ corrected to the relative utility load
  (`residuals` in hen.py divides by the stream duty) — agrees with Theory §7.
- A14 Walkthrough: `cheapest_pair` stated to compare at 100 m² reference area
  (`A_ref = 100.0` in hen.py).
- A15 Walkthrough: the inlet admissibility test distinguished from the EMAT
  end-difference condition of the network model.
- A16 §9 (annealing): missed-target penalty stated in the form the code uses
  (`objective`: TAC + 10 × starting TAC × Σ|r_s|).
- A17 §8 (step 3): mean temperature defined
  ($\sum_k q_{abk}\bar T_k/\sum_k q_{abk}$, $\bar T_k$ the interval midpoint,
  hot scale; hen.py line 595 comment and code).
- A18 Rust guide and Python-panel caption: hen.py sections named by content
  (Problem, Targets, Network, Loads, Topology — the file's sections 2, 3,
  5–7), matching the function map, which includes the problem table.
- A19 §§2–3 detail jump: mitigated by the Theory roadmap (key points and the
  role of each section) and a sentence in §2 stating the constants are
  correlation data used as given. See R1.
- A20 §7: τ/μ schedules identified as the solver's fixed continuation
  settings (TAUS/MUS in hen.py).
- A21 §4: "(computed in Rust)" removed from the Theory (implementation detail
  belongs to the implementation panels; writing Rule 6).
- A22 Theory closing discussion added, referring back to the key points.
- A23 References added to the Theory panel (entries verified 2026-12-03:
  Papoulias & Grossmann 1983, Comput. Chem. Eng. 7(6), 707–721;
  Yee & Grossmann 1990, 14(10), 1165–1184; Letsios, Kouyialis & Misener
  2018, Comput. Chem. Eng. 113, 57–85, DOI 10.1016/j.compchemeng.2018.03.002;
  Linnhoff & Hindmarsh 1983, Chem. Eng. Sci. 38(5), 745–763 — the problem
  table source named in the text).
- A24 Tables of contents and heading fragment identifiers for the Theory and
  Code panels; SA and race progress bars converted to native <progress>
  elements with labels.
- A25 Walkthrough $F_M$ written as in Theory ($A$ in ft² stated in words).
- A26 Walkthrough MILP step: $y_{ij}$ identified with Theory's $y_{ab}$.

## Rejected, with reasons

- R1 (professor) Demote §§2–3 costing detail to after the synthesis route.
  Rejected: the Theory derives what the page computes in the order the
  computation needs it; TAC (§1) cannot be evaluated, and the App cannot be
  read, without the cost laws and utility prices. Moving them after §9 would
  break the prerequisite ledger. Mitigation A19 accepted instead.
- R2 (floor) A hand-worked numerical cascade in the Theory. Rejected as a
  separate element: the walkthrough is the carried-through worked example —
  its problem-table step prints $Q_{H,\min}$, $Q_{C,\min}$ and the pinch for
  the default case — and the landing now carries the default case's LP and
  MILP results. A second, hand-computed cascade would duplicate computed
  values and risk drift.
- R3 (floor) The inlet admissibility test as a Theory omission. The test is
  the Model compilation rule; clarified in the walkthrough (A15). Theory §1's
  EMAT statement governs exchanger end differences, the quantity it defines.

## Writing loop

The same three reports served as the writing loop's blind-reader round for
the Theory, guides and walkthrough prose (floor/ceiling calibration,
prerequisite order, comprehension). The deterministic gate
(lint_prose.py, check_draft.py) runs on every revised prose file; the final
ai-check pass and the regression traversal (loop 2, fresh readers on the
revised page) follow the rebuild.

## Deterministic gate adjudication (2026-12-03)

lint_prose.py / check_draft.py run on theory.md, rust_guide.md, why_fast.md.
Pre-revision theory.md: lint 11 flags, check_draft 38 flags. Revised:
lint 26, check_draft 38 (unchanged count; the symbol flags do not recognise
the page's definition forms — definitions stand in prose with units, e.g.
"$F$ [kW/K] is the heat-capacity flow rate" — and fired identically before
the revision). Of the lint delta: opening-variety flags in the new roadmap,
key points and §10 were genuine and were fixed; the remaining new flags are
unit-space flags in the new prose, which follows the page's standing pattern
(plain space between number and unit, as in the original §1 and §3, which
carry the same flags), and opening/range flags inside the References list,
which is bibliographic data, not prose. "carries" (house list) is the
transshipment model's own verb for residual heat ($R_{ik}$) and stands.

## Traversal loop 2 (fresh readers, revised copy v1) — triage

All three readers: no numerical contradiction anywhere; every meaning
change (k, U, T, y_ab->y_ij) flagged at its point of use. Professor:
"would assign the page". Fixes implemented from loop 2:
- r_s named in Theory section 7 (r_s = Q_s/Q_s^duty), closing the
  section 9 / walkthrough forward reference (all three readers).
- 100 m2 reference area vs 100 ft2 in F_M reconciled in Theory section 2
  and in the walkthrough cost step: areas are carried in m2 and each law
  converts internally (verified in hen.py unit_cost).
- F_L: page's factor table places the 1.12 point at 12 ft (sidebar
  choices), stated against the BioSTEAM 13 ft note.
- Key point 5 signposts (sections 6, 9) added; section 5 states the
  y_ab = 0 / 1 mechanism in words.
- Metric label expanded: "Lowest total annualised cost (TAC) so far".
- Section 10 now gives the finished default-case result: sequential
  TAC 260,449 $/yr (walkthrough step 10; App sequential run 260.4 k$/yr).
- App step 3 heading "network and loads"; Rust glossed in its caption.
- Walkthrough cells 2 and 3 swapped to Theory order (cost, then prices);
  annealing step defines Delta as the section-9 objective.
- Rust guide: hen.py numbering parenthetical removed.
- why_fast: float32/float64 agreement reported with the timing.
- Benchmarks intro names the Furman-Sahinidis problems.
Rejected / copy artefacts, with reasons:
- Sections 2-3 detail jump (all three readers, all judged survivable
  given the framing): R1 stands. The sections are prerequisites of the
  TAC of section 1 and cannot follow the method that uses them; the
  Introduction, key points and the correlation-data sentence frame them
  as data used as given. Logged as the page's one standing known item.
- "hen module not introduced" (floor reader): artefact of the reading
  copy; the live Python panel's intro paragraph names hen.py and the
  Code panel's TOC covers it.
- Benchmark problems "named nowhere": artefact of the summarised
  panels 5-7 in the reading copy; the panel's tables and text name them,
  and the intro now does too.

## Final verification (post loop-2 fixes, rebuilt v2)

- cargo test --release: 7 passed. pytest: 79 passed, 0 skipped.
- solver/ref.json sha256 prefix 341c43cb220c8782 — unchanged.
- Notebook regenerated: cost step precedes utility-price step; the
  annealing Delta definition is present; marimo check clean (prior run).
- Browser QA (records/qa_driver.py, Python Playwright + CDN mirror):
  no page/console errors; Theory first tab, App hidden at load; boot
  metrics 70.0 k$/yr LP, 49.9 penalty, 20.1 unrestricted, MILP 7
  (proven optimal); TOC counts 12/11/3 and fragment navigation works;
  sequential run ends at TAC 260.4 k$/yr; SA bar is a native PROGRESS
  element reaching value 1; live Pyodide walkthrough re-ran all 11
  steps with no cell errors; charts at full container width (1009 px);
  390 px scrollWidth = 390 on Theory/App/Python/Benchmarks; sticky tab
  bar verified at top after scroll; guided look verified by keyboard
  entry (EMAT 10 -> 5 K moves LP metric 70.0 -> 56.7 k$/yr).
- Loop 2 closed: no material defect remains. The sections 2-3 density
  item stands as the logged, adjudicated R1 decision (see above).
