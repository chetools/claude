# Flow records — porous-media-lbm revision of 2026-12-03

Project records under §2A of the general WASM educational page skill. Locked before drafting the revision. None of this appears on the page.

## Audience contract

- Floor: a BS chemical engineering student who has completed transport phenomena through Darcy flow and pressure drop in packed beds (Ergun), and an introductory numerical-methods course in Python/numpy. No prior lattice-Boltzmann, kinetic-theory beyond the Maxwellian as a named distribution, or GPU programming knowledge is assumed.
- Working band: the floor reader who has worked through the Theory panel in order and run the App on the default case.
- Ceiling: the same student ready for the TRT parametrization, the two-detector dispersion analysis, and WGSL read against numpy.

## Panel map (panel order after the revision)

Landing (head of page) — What is this page, why does it matter, and what will the default case show? Hands to Theory: how are the continuum quantities obtained from a pore-scale simulation?
1. Theory — How does a pore-scale lattice-Boltzmann simulation produce permeability, channeling and the residence-time distribution, and how are those compared with Darcy, Kozeny–Carman and Ergun? Hands to App: run the default case and the guided change, then explore.
2. App — What do the measured permeability, the flow field and the RTD do as the bed and the driving change? Hands to Python: how is the same calculation written step by step in numpy?
3. Python (step by step) — How does the reference implementation compute, step by step, and how is it checked? Hands to WebGPU: how is the same algorithm expressed for the GPU?
4. WebGPU — How does the WGSL implementation map onto the Python, and why is the GPU fast here? Hands to GPU vs Python: do the two implementations agree?
5. GPU vs Python — Do the GPU and Python implementations agree on the same case, cell by cell? Hands to Performance: what does the speed difference amount to on this machine?
6. Performance — How fast is each implementation on identical work, and what sets the ceiling? Closing panel.

## Prerequisite ledger (first introduction → later use)

- Porosity ε, superficial velocity U_s, permeability k, pressure gradient −dp/dx: Theory §1–§2 (landing uses them qualitatively only, with plain-language glosses). Used in App metrics, §7, sweeps, walkthrough steps 8–9.
- Hydraulic radius r_h, specific surface a_s, Kozeny constant K: Theory §2. Used in §7 (measured K), porosity sweep.
- Friction factor f′ and modified Reynolds number Re′: Theory §2. Used in Reynolds sweep.
- Distribution f, populations f_i, D2Q9 velocities c_i, weights w_i, sound speed c_s: Theory §3. Used in §§4–5, walkthrough steps 2–3, WGSL guide.
- Relaxation time τ, viscosity ν = c_s²(τ − 1/2), Mach number Ma: Theory §3. Used in §5, sidebar, walkthrough steps 5–7.
- Halfway bounce-back, body force g, Guo forcing: Theory §4. Used in walkthrough steps 5–6, WGSL.
- TRT, even/odd rates ω⁺ and ω⁻, Λ: Theory §5. Used in Reynolds sweep note, walkthrough step 7, sidebar collision select.
- Lattice units, D cells per diameter, Re_p, Pe_m: Theory §6 (sidebar labels use Re_p and Pe_m with their defining ratios printed in the label). Used in App, walkthrough steps 1 and 11.
- D2Q5 tracer lattice, molecular diffusivity D_m: Theory §8. Used in RTD sub-panel, walkthrough steps 10–11.
- E(t), mean t̄, variance σ², F(t), axial dispersion D_L, Péclet number Pe = uL/D_L, tanks in series N: Theory §9. Used in RTD sub-panel and walkthrough step 11.
- Detector separation Δℓ (not the lattice spacing Δx): Theory §9 two-detector relations, where Pe = uΔℓ/D_L. Used in walkthrough step 11. (Renamed from Δx in traversal 1: Δx is the lattice spacing everywhere else.)
- Body force: g (scalar driving gradient) and F (same force in vector form): Theory §4, relation stated there. Tracer populations g_i are a separate, conventional letter, distinguished at first use in Theory §8.
- Vorticity ω = ∂u_y/∂x − ∂u_x/∂y: defined in Theory §11 at its first use as an App view.
- MLUPS (million lattice-cell updates per second): Performance panel, defined in its closing note and in Why the GPU is fast §3. Used in race metrics.
- Walkthrough step numbering verified against the built page: 1 inputs/units, 2 D2Q9, 3 equilibrium, 4 bed, 5 streaming, 6 collision, 7 Poiseuille validation, 8 flow through the bed, 9 Kozeny–Carman/ordered array, 10 tracer pulse, 11 RTD analysis, 12 physical units.

## Decision log (§2A and writing loop)

Kept in writing-loop-records.md in this directory.
