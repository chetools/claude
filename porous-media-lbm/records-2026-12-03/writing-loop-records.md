# Writing-loop records — porous-media-lbm revision of 2026-12-03

## Invariants (locked before revision)

- Fact base: the pre-revision page (records-2026-12-03/pre-revision-page.html) and its sources at chetools/claude origin/master f1f354d. Every number, equation, citation, and result in the pre-revision prose is invariant unless a logged finding requires a change; baseline numbers extracted to baseline-numbers.txt (1,079 numeric tokens across theory.md, gpu_guide.md, why_gpu.md, walkthrough.py, template.html).
- Numerics invariant: python/lbm.py, web/lbm.wgsl, web/render.wgsl, web/cpu.js, web/bed.js, web/gpu.js are not modified. web/app.js is modified only for the native progress element (setBar writes to <progress> value) — no calculation changes.
- Baseline knowledge contract: flow-records.md, audience contract.
- Explicit exclusions: no new correlations, no new presets, no change to default inputs (BASE in app.js), no change to benchmark or test values.

## Decision log

Accepted and rejected findings are appended here by pass, with the triggering reader and the reason.

## Traversal 1 (2026-12-03) — professor reader: triage

Accepted and fixed:
- P1 (Blocker, inconsistency): symbol collision for φ in Theory §2 — φ used both as an unnamed function of ε and as the solid fraction. Fixed: the dimensional-analysis function is now F(ε, shape, arrangement); φ keeps only the solid-fraction meaning.
- P2 (Blocker, inconsistency): Péclet basis in Theory §9 — Pe defined on bed length L, then used as 2/Pe in the two-detector relation, which requires Pe on the detector separation Δx (as the walkthrough writes it). Fixed: §9 now states at the two-detector relations that Pe = uΔx/D_L there, with D_L the same coefficient.
- P3 (Friction, repetition): App notes repeated the Theory §11 experiment tour (vorticity/block-a-channel, raise Pe_m, Taylor–Aris) without added depth. Fixed: App Flow-field and RTD notes trimmed to operational content with a pointer to Theory §11; §11 carries the experiment map.
- P4 (Friction, inconsistency): App Flow-field note said "particles leaving one edge re-enter" and omitted the tracer's non-periodicity. Fixed: fluid re-enters; tracer exception stated with a §8 pointer.
- P5 (Friction, inconsistency): MLUPS typical figures (App/Performance) vs bandwidth ceilings (Why-the-GPU) unreconciled. Fixed: both places now name the distinction (typical measured vs ceiling).
- P6 (Friction, inconsistency): "60 bytes per cell" (storage) vs "~200 bytes per cell per step" (traffic) undistinguished in Why-the-GPU §4. Fixed: storage/traffic distinction stated.
- P7 (Friction, transition): walkthrough's last step ended pointing back to the App. Fixed: step 12 prose now closes by handing to WebGPU, GPU vs Python, and Performance (the template's Python-panel transition already existed below the sub-panels).
- P8 (Friction, prerequisite): kinetic-theory load at Theory §3 with no bridge. Fixed: a bridge paragraph states the two kinetic-theory results used, that the Chapman–Enskog expansion is quoted not derived, and that nothing later depends on its steps.
- P9 (Friction, use-before-definition): landing's k/d² unglossed. Fixed: glossed at first use in the landing (permeability k in units of d²); ε and Re_p were already named in words.
- P10 (Nitpick→accepted): walkthrough equilibrium written with 1/c_s² coefficients vs Theory's 3, 9/2, 3/2. Fixed: step 3 prose states the coefficients reduce to those values at c_s² = 1/3.
- P11 (Nitpick→accepted): a_s defined as perimeter/area in the walkthrough vs surface/volume in Theory §2. Fixed: walkthrough now names it as the 2D form of the §2 definition.

Rejected:
- R1: "§2 → §3 detail jump is a Blocker." Partially accepted via P8's bridge; the jump itself is inherent to the page's subject (correlations, then the method that replaces them) and is the order the skill's flow prescribes (qualitative picture and continuum theory before the algorithm in depth). Logged as rejected in its Blocker form.
- R2: forward references to sweeps/presets in Theory §§1–2. These are signposted roadmap references of the kind §2 of the skill requires (the Theory names the App experiments each key point uses); not defects.

Deterministic gate: lint_prose.py / check_draft.py run on theory.md, gpu_guide.md, why_gpu.md. Flags in the new passages (two consecutive 'The' openings in §11; 'therefore' frame + repeated 'The' openings in the guide's new closing) were fixed and re-linted. Remaining flags are pre-existing density patterns in carried-over text (single items, not clusters, in the ai-check sense) and two pre-existing symbol-form notes in §9 (h, U in the Taylor–Aris passage, both defined in their sentences' context: h as the wall separation, U as the channel mean velocity in Pe_h).

Browser-QA finding (not a reader finding): document scrollWidth 7,374 px in the sandbox was traced to the CDN mirror serving katex.min.css and KaTeX fonts with application/octet-stream, which Chromium refuses for stylesheets/fonts; with the MIME types corrected in the QA harness only, scrollWidth is 1,440 px at desktop and 390 px at phone width, and the mathematics renders with fraction rules. The pre-revision page shows the same artefact (7,134 px), so it is not a page defect and no page change was made for it. The Gebart result was nevertheless promoted from inline to displayed form in §2, where a named check result belongs.

## Traversal 1 (continued) — floor and working-band readers: triage

Accepted and fixed:
- F1 (Blocker, floor + working band): the two-detector Δx in Theory §9 and walkthrough step 11 denoted the detector separation while Δx denotes the lattice spacing everywhere else — a reader substituting the cell size obtains a wrong D_L. Fixed: the separation is Δℓ in both places, defined at first use in each.
- F2 (Blocker, floor): g vs F for the driving force unstated, and g_i (tracer populations) colliding with g. Fixed: Theory §4 states the g/F relation; Theory §8 distinguishes g_i at first use; walkthrough step 6 states the same relation for F.
- F3 (Friction, both): S_i^± used in walkthrough step 6 without the split being written. Fixed: step 6 now gives S_i^± = (S_i ± S_ī)/2 and Guo's closed forms, matching collide_trt in lbm.py exactly.
- F4 (Friction, both): the μ and ν forms of k in walkthrough step 8 printed as interchangeable. Fixed: step 8 and Theory §7 state that the forms agree because the lattice density is 1.
- F5 (Friction, working band): Kozeny–Carman result asserted without the substitution. Fixed: Theory §2 now carries the tube-flow step (u_pore, the factor 2, U_s = ε u_pore (L/L_e)) before the collected result. Derivation checked: k = ε r_h²/(2(L_e/L)²) = ε³/(K a_s²(1−ε)²) with K = 2(L_e/L)².
- F6 (Friction, floor): why nine velocities suffice not stated. Fixed: Theory §3 states that the Navier–Stokes quantities are finite population sums and that D2Q9 matches the Maxwellian moments through the fourth order the momentum flux requires.
- F7 (Friction, both): vorticity used as an App view, never defined. Fixed: defined in Theory §11 (ω = ∂u_y/∂x − ∂u_x/∂y, with units) at its first use as a view.
- F8 (Friction, floor): WGSL guide used P before the Uniforms section, and the workgroup size changed 128 → 256 without remark; the reductions section assumed workgroup memory and barriers. Fixed: a P gloss at first use, per-kernel group sizes stated, and workgroup memory/barrier defined before the reduction steps.
- F9 (Friction, working band): "about a hundred separate passes" for numpy is not countable from the page. Fixed: "loops over the nine directions and makes dozens of separate passes".
- F10 (Nitpick→accepted): walkthrough step 2 uses δ_αβ and fourth-order index sums without a gloss. Fixed: Kronecker-delta gloss added.
- F11 (Nitpick→accepted): landing "driving force" for a pressure gradient was dimensionally loose, and Re_p carried no pointer to its definition. Fixed: "driving force per unit volume"; Re_p glossed with its §6 definition.

Rejected:
- R3: floor violation claims for Theory §§1–2 restating Darcy/Ergun. The Darcy statement is the definition point for k and U_s in the prerequisite ledger; one displayed equation is the minimum the page's own definitions require. Not a defect.
- R4: "D used before definition in §4" — the §4 phrase is "at D ≈ 20 cells per diameter", which carries the definition in place.
- R5: App panel's closing pointer ordering. The panel-end transitions run App → Python → WebGPU → GPU vs Python → Performance in panel order in the built page; the reader's extraction flattened the Performance panel's closing note (which mentions the WebGPU panel's explanation) into the App notes.
- R6: Why-the-GPU opening "leans on a companion page". The reactor foil is summarised on this page (§1 of that panel: ~60 unknowns per axial step, a dependent chain, a small linear solve per step); the working-band reader found that sufficient.
- R7: §3's closing locality paragraph repeated in §10 (both student readers). §10's occurrence is the implementation section's own statement and carries the bandwidth/structure-of-arrays content; judged repetition with added depth at panel scale, retained.

## Traversal 2 — regression (2026-12-03)

Two fresh clean-context readers (professor; floor student) re-traversed the revised page in full from page-text-for-readers-v2.md. Both returned the explicit verdict NO MATERIAL DEFECT. The professor confirmed each traversal-1 Blocker resolved in the text itself (φ/F collision, Pe basis, g/F relation, g_i distinction, Δℓ separation, App/§11 repetition, MLUPS typical-vs-ceiling, storage-vs-traffic bytes, walkthrough closing handoff). The floor reader's remaining guesses were checked; five were closed by one-line glosses after the traversal (d = d_p and u interstitial in §6; g_lat; T and c̄_T in §9; U in Pe_h; kinematic viscosity named at §3's relation; wp/wm/gx/gy glossed in the guide's Uniforms section), and two by patches already made after the v2 extraction (E(t) written with c̄(t); U_s in the final walkthrough step). The rest are standard-notation items for the stated floor (μ, ρ, ν as symbols) that both readers judged recoverable in place.

§2A gate: PASSED on traversal 2 of a maximum of 3. Writing loop: blind readers, triage, fresh-writer revision (by the coordinator as fresh writer on the edit briefs above), deterministic gate, and regression verification are all recorded in this file.

## §8 verification summary (2026-12-03)

- pytest python/test_lbm.py: 14 passed (baseline and final build; includes the JavaScript-parity test via node).
- marimo check notebook/walkthrough_molab.py: exit 0; the notebook executes end to end (exit 0). The notebook is regenerated by build.py from walkthrough.CELLS; its diff against the pre-revision notebook contains exactly the walkthrough prose revisions.
- Numerics invariance: python/lbm.py, web/lbm.wgsl, web/render.wgsl, web/cpu.js, web/bed.js, web/gpu.js byte-identical to the pre-revision tree. web/app.js differs only in setBar (writes <progress> value instead of a div width).
- Number invariance: of 1,079 baseline numeric tokens in the prose sources, the only one removed is the 0.15 s CSS transition of the retired div progress bar. Added tokens are section cross-references and values copied from the page's own text (16K, /210, h²/12), the documented defaults in the landing (ε ≈ 0.65, ε ≈ 0.55, Re_p = 1), the Δℓ/Pe restatements, and CSS layout values.
- Browser QA (Playwright + Chromium under xvfb, CDN through the local mirror with corrected MIME types): Theory is the first visible panel; tab order Theory, App, Python, WebGPU, GPU vs Python, Performance; Theory TOC 12 links / 12 heading ids; walkthrough TOC 12 links / 12 step ids; guide TOC 9 links; 3 native <progress> elements and 0 div progress bars; document scrollWidth 1,440 px at a 1,440 px viewport and 390 px at a 390 px viewport, on both the Theory and App panels; canvas backing 480 × 192 cells displayed at 1,047 × 418 px; Pyodide boots ("Python is ready") and the walkthrough's Run-live control enables. Screenshots in shots/ (v2-desktop-theory/app/python, v2-phone-theory/app) inspected: landing, TOC side columns, tab bar, and phone layout render as intended.
- Not verified in the sandbox: the live WebGPU run to steady state. Headless SwiftShader presents a WebGPU device but loses it during the run (mapAsync "external Instance" errors), so the permeability metric does not populate in the sandbox; the bed generation and initial metrics (porosity 0.647, pressure gradient 2.73 Pa/m) do populate before the loss, and the pre-revision page behaves identically in the same harness. GPU/CPU parity is covered by the pytest suite's JS-parity test and by test_lbm.py's solver checks, not by a live GPU run.
- Pre-existing condition, unchanged by this revision and not introduced by it: the Theory References list functions partly as a bibliography — Succi, Levenspiel, Fogler, Bird et al. and Delgado are listed without an in-text name mention, and Bouzidi, Forchheimer and Burke–Plummer are named in text without entries. No reference was added, removed, or altered in this revision; the factual layer of Hard Rule 7 for the existing entries rests on the original page build.
