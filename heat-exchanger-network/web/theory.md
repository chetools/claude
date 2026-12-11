## Introduction

A heat exchanger network moves heat from the hot streams of a process to its cold streams, so that less heat is
bought from utilities and less is rejected to cooling. The design decides which streams exchange heat, in how
many exchangers, and at what loads. Two features of the page's problem make the design more than a search for
the cheapest arrangement. Some pairings are forbidden outright, on safety grounds, and some pairs of fluids
share no tube material that suits both, so they cannot be paired at all. Exchanger cost also depends on the
material of construction, not on area alone, and utility cost is built up from fuel, electricity and carbon
prices rather than taken as a single tariff. Computation follows the sequential method (utility
targets from a linear programme, the fewest matches from a mixed-integer linear programme, and the loads of
the resulting network from a nonlinear programme), and the result is then checked against a direct search over
network topologies and against published optima.

Five points organise what follows:

1. A utility target computed with the forbidden and material-incompatible matches removed exceeds the
   unrestricted target; the difference is the energy penalty of the restrictions. In the App, run the
   sequential steps on the default case and read the penalty in the metrics: 49,859 \$/yr of a 69,975 \$/yr
   utility cost target.
2. The minimum approach temperature trades energy against area: a smaller approach recovers more heat and
   lowers the utility target, at the price of larger exchangers. Set the approach from 10 K to 5 K in the App,
   on the default case: the utility cost target falls from 69,975 \$/yr to 56,680 \$/yr, before any network is
   drawn.
3. The sequential method decomposes the design: utility loads are fixed first, then the number of
   exchangers, then their arrangement and loads, and each step takes the previous step's result as data.
4. An exchanger is priced by a cost law with a material factor, and a pair of fluids with no common tube
   material cannot be matched. The matches grid of the App shows, for every pair, the material the page
   selects or the reason the pair is excluded.
5. Simulated annealing (§9) over the stage-wise superstructure (§6) explores arrangements the sequential
   route does not reach; the Benchmarks panel compares the outcomes with published results.

In the App panel the same steps are applied to a case the reader selects; the Python panel works
through them in code, on the default case.

## 1. The problem

Hot process streams $i$ must be cooled from $T^{\mathrm{in}}_i$ to $T^{\mathrm{out}}_i$ and cold streams $j$ heated from
$T^{\mathrm{in}}_j$ to $T^{\mathrm{out}}_j$; $F$ [kW/K] is the heat-capacity flow rate, so a stream's duty is
$Q = F\,|T^{\mathrm{in}}-T^{\mathrm{out}}|$. Heat goes from hot to cold streams in exchangers ("matches"); whatever is left is
supplied by hot utilities (steam, a fired heater) and removed by cold utilities (cooling water, seawater,
refrigeration). Every exchanger must keep a temperature difference of at least the **exchanger minimum
approach temperature**, **EMAT** [K], at both ends; EMAT is the quantity the sidebar labels
$\Delta T_{\mathrm{min}}$. The target is the lowest **total annualised cost**,

$$\mathrm{TAC} = \sum_{\mathrm{units}} C_{\mathrm{ann}}(A) \;+\; \sum_{\mathrm{utilities}} c_u\,Q_u \qquad (1)$$

where $C_{\mathrm{ann}}(A)$ [\$/yr] is the annualised cost of one exchanger of area $A$ [m²] (§2), $c_u$
[\$/(kW·yr)] is the price of utility $u$ (§3) and $Q_u$ [kW] is its load.

Two kinds of restriction are hard constraints:
- **forbidden matches**, e.g. an oxygen-rich stream and a hydrocarbon stream, where a tube leak would bring them together;
- **material incompatibility**: both fluids touch the tubes, so the tube material must suit both; the shell only touches the
  shell-side fluid. If no shell/tube pair of the cost table suits both fluids (HF needs Monel, seawater titanium or brass),
  the pair cannot be matched.

A hazardous but allowed pair can be given a **penalty factor** that multiplies its exchanger cost.

## 2. Exchanger area and cost

For a counter-current exchanger with end differences $\Delta T_1$ and $\Delta T_2$,

$$A = \frac{Q}{U\,\Delta T_{\mathrm{lm}}},\qquad \Delta T_{\mathrm{lm}} = \frac{\Delta T_1-\Delta T_2}{\ln(\Delta T_1/\Delta T_2)},\qquad
\frac{1}{U} = \frac{1}{h_{\mathrm{hot}}} + \frac{1}{h_{\mathrm{cold}}} \qquad (2)$$

(Clean coefficients, no fouling; when $\Delta T_1 \approx \Delta T_2$ the page uses the series $\Delta T_{\mathrm{lm}} \approx m - d^2/(12m)$,
$m$ the mean and $d$ the difference.) The area in the two correlation laws below is not in the same unit in
both: the Seider law takes $A$ in ft² and the Turton law takes $A$ in m², as stated with each law.

A purchased cost is escalated by the Chemical Engineering Plant Cost Index, CEPCI, from the index value of
its source year to the index value the reader supplies, and annualised by the annualisation factor
$\mathrm{AF} = \dfrac{i(1+i)^n}{(1+i)^n-1}$, the capital recovery factor, where $i$ is the interest rate
[fraction/yr] and $n$ the plant life [yr]. The constants of the two laws are correlation data, fitted by
their sources; the page uses them as given and does not derive them.

Three cost laws are available:

| law | annualised cost of one exchanger | source |
|---|---|---|
| paper (benchmarks) | $c_f + c_v A^\beta$ in \$/yr ($c_f$ a fixed charge, $c_v$ a coefficient and $\beta$ an exponent, as published for each benchmark) | the benchmark's source |
| Seider et al. | $\mathrm{AF}\,\dfrac{\mathrm{CEPCI}}{567}\, C_B(A)\,\big(F_{\mathrm{BM}} + F_L F_P F_M(A) - 1\big)$ | Seider, Seader, Lewin et al., *Product and Process Design Principles*, as coded in BioSTEAM |
| Turton (CAPCOST) | $\mathrm{AF}\,\dfrac{\mathrm{CEPCI}}{397}\, C_p^0(A)\,(B_1 + B_2 F_M F_P)$ | Turton et al., *Analysis, Synthesis and Design of Chemical Processes*, App. A |

**Seider.** $C_B = \exp(c_0 + c_1\ln A + c_2\ln^2 A)$, where $C_B$ [\$] is the purchased cost of the unit before the
module factors, $A$ is in ft², and $c_0$, $c_1$, $c_2$ [dimensionless] are the fitted constants of the correlation
(floating head 12.0310, −0.8709, 0.09005; fixed head 11.4185,
−0.9228, 0.09861; U tube 11.5510, −0.9186, 0.09790), at CE = 567, where CE [dimensionless] is the Chemical
Engineering Plant Cost Index value of the correlation's base year. Material factor $F_M = a + (A/100)^b$ (Seider Eq. 16.44), pressure
factor $F_P = 0.9803 + 0.018\,(P/100) + 0.0017\,(P/100)^2$ with $P$ in psig, tube-length factor $F_L$ (8 ft 1.25, 12 ft 1.12, 16 ft 1.05,
20 ft 1.00) and bare-module factor $F_{\mathrm{BM}} = 3.17$. The bare-module rule $C_B(F_{\mathrm{BM}} + F_L F_P F_M - 1)$ is BioSTEAM's
installed-cost rule. The correlation is meant for 150–12,000 ft²; below 150 ft² the page charges the cost of a 150 ft² unit,
above 12,000 ft² it extrapolates. (BioSTEAM lists the 1.12 length point at 13 ft; the page's factor table
places it at 12 ft, as in the sidebar's tube-length choices.)

| shell / tube | $a$ | $b$ | | shell / tube | $a$ | $b$ |
|---|---|---|---|---|---|---|
| CS / CS | 0 | 0 | | CS / Cr-Mo | 1.55 | 0.05 |
| CS / brass | 1.08 | 0.05 | | Cr-Mo / Cr-Mo | 1.70 | 0.07 |
| CS / SS | 1.75 | 0.13 | | SS / SS | 2.70 | 0.07 |
| CS / Monel | 2.10 | 0.13 | | Monel / Monel | 3.30 | 0.08 |
| CS / Ti | 5.20 | 0.16 | | Ti / Ti | 9.60 | 0.06 |

(CS/CS gives $F_M = 0 + (A/100)^0 = 1$; the 100 in $F_M$ is in ft², the unit of $A$ in this law.) "auto" picks, for each pair of fluids, the shell/tube pair with the lowest cost at
100 m²: areas are in m² throughout the page's model, and each cost law converts to its own area unit
internally, so the 100 m² reference area and the 100 ft² of $F_M$ are different quantities.

**Turton.** Floating head: $\log_{10} C_p^0 = 4.8306 - 0.8509\log_{10}A + 0.3187\log_{10}^2 A$ ($A$ in m², 10–1000 m², CEPCI 397;
below 10 m² the cost is clamped at the 10 m² value, so the derivative of the annualised cost $C$ [\$/yr] with
respect to area, $\mathrm{d}C/\mathrm{d}A$ [\$/yr per m²], is zero there),
$B_1 = 1.63$, $B_2 = 1.66$, $\log_{10}F_P = 0.03881 - 0.11272\log_{10}P + 0.08183\log_{10}^2P$ ($P$ in barg, 5–140; $F_P = 1$ below 5 barg).
These constants agree with the independent implementation *eqcost* (its test case, 100 m² CS at 20 barg, is reproduced in the tests).
Only same-material factors were available to check (CS 1.00, SS 2.73, Ni alloy 3.73, Ti 11.4; Monel is mapped to Ni alloy), so the
Turton law prices a CS-shell / alloy-tube unit at the all-alloy factor of its tube material (conservative), and has no brass or Cr-Mo.

**Escalation.** CEPCI is an input: the current value is paywalled, so the default 800 is a placeholder.
Absolute TAC values inherit that placeholder; comparisons between networks at one CEPCI value do not.

**Accuracy.** Correlations of this kind are study-level estimates; expect roughly ±30–50&#8239;% (an expectation, not a computed
error bar). They are not vendor quotes.

## 3. Utility prices from energy prices

One kW over a year of $H_{\mathrm{op}}$ [h/yr] operating hours is $E = 3600H_{\mathrm{op}}/10^6$ GJ, where $E$ [GJ]
is that energy. With a natural-gas price $p_g$ [\$/MMBtu], electricity $p_e$
[\$/kWh] and a carbon price $c$ [\$/t], and with emission factors $e_g$ = 52.91 kg CO₂/MMBtu for gas and $e_e$ = 0.367 kg/kWh
for grid electricity (EIA), the price of each utility follows; the factor $10^{-3}$ converts each emission factor from
kg to t, and the divisor 1.055 is the energy content of one MMBtu in GJ. In the table, $\eta_b$ and $\eta_f$
[dimensionless] are the boiler and furnace
efficiencies, $w_s$ [\$/t] is the cost of treated steam water, $P_{\mathrm{pump}}$ and $P_{\mathrm{fan}}$ [kW per kW of cooling duty]
are the cooling-water pump and tower-fan powers, $V_{\mathrm{mu}}$ [m³/yr per kW] is the cooling-water make-up volume,
$p_w$ and $p_{\mathrm{chem}}$ [\$/m³] are the water and chemical prices, $T_s$ [°C] is the steam temperature, $T_e$ [°C] is the refrigeration evaporator temperature
and $T_{\mathrm{cond}}$ [°C] is the refrigeration condenser temperature:

| utility | price [\$/ (kW·yr)] |
|---|---|
| steam at $T_s$ | $E\left[\dfrac{p_g + 10^{-3} c\,e_g}{1.055}\,\dfrac{h_g - h_{\mathrm{fw}}}{h_g - h_f}\,\dfrac{1}{\eta_b} + w_s\,\dfrac{10^3}{h_g-h_f}\right]$ |
| fired heater / hot oil | $E\,\dfrac{p_g + 10^{-3} c\,e_g}{1.055\,\eta_f}$ |
| cooling water | $H_{\mathrm{op}}\,(P_{\mathrm{pump}} + P_{\mathrm{fan}})\,(p_e + 10^{-3} c\,e_e) + V_{\mathrm{mu}}\,(p_w + p_{\mathrm{chem}})$ |
| seawater (once-through) | $H_{\mathrm{op}}\,P_{\mathrm{pump}}\,(p_e + 10^{-3} c\,e_e)$ |
| refrigeration at $T_e$ | $H_{\mathrm{op}}\,(p_e + 10^{-3} c\,e_e)/\mathrm{COP}$, $\ \mathrm{COP} = f\,\dfrac{T_e + 268.15}{T_{\mathrm{cond}} - T_e + 5}$ |

$h_f$ [kJ/kg] and $h_g$ [kJ/kg] are the saturated-liquid and vapour enthalpies (IAPWS-IF97), and
$h_{\mathrm{fw}} = 440.21$ kJ/kg is the enthalpy of the feed water at 105 °C: the boiler also heats the
feed water, so a GJ of condensing heat costs more than a GJ of fuel. COP [dimensionless] is the coefficient of performance of the refrigeration
cycle, written as a fraction $f$ [dimensionless] of the Carnot value; in the COP formula $T_e$ and $T_{\mathrm{cond}}$
enter in °C, the evaporator temperature is reduced by a 5 K approach, and the additive constants convert the
result to the kelvin ratio the Carnot value requires. Cooling water: the mass flow per kW of duty is
$m = 1/(c_p\,\Delta T_{\mathrm{cw}})$ kg/s, where $m$ [kg s⁻¹ kW⁻¹] is that flow, $c_p = 4.18$ kJ/(kg·K) is the
specific heat capacity of water and $\Delta T_{\mathrm{cw}}$ [K] is the cooling-water temperature rise; the pump
power per kW of duty is $P_{\mathrm{pump}} = m g h_{\mathrm{head}} / (10^3 \eta_p)$ [kW/kW], where $g = 9.81$ m/s²
is the gravitational acceleration, $h_{\mathrm{head}}$ [m] is the pump head, $\eta_p$ [dimensionless] is the pump
efficiency and the factor $10^3$ converts W to kW; evaporation is $1/2400$ kg/s per kW, where 2400 kJ/kg is the
latent heat of vaporisation of water, and make-up is evaporation $\times\,N/(N-1)$ for $N$ [dimensionless] cycles of
concentration. Boiler and furnace efficiency, water prices, pump head, fan power, cycles and the COP fraction $f$ are assumptions,
editable in the sidebar. The benchmarks keep the utility prices published with them.

## 4. Targets: problem table and the transshipment LP

Shift the cold temperatures up by EMAT and cut the range at every supply and target temperature. On the shifted
scale a zero temperature difference is an EMAT difference on the real scale, so a heat cascade whose flows are
never negative corresponds to a network in which every approach is at least EMAT. Cascading each interval's
surplus downwards gives the minimum hot utility $Q_{H,\min}$ (the most negative cumulative flow, from the problem
table of Linnhoff & Hindmarsh (1983)) and
$Q_{C,\min} = Q_{H,\min} + \sum Q_{\mathrm{cold}} - \sum Q_{\mathrm{hot}}$, where $Q_{C,\min}$ [kW] is the minimum
cold utility, $Q_{H,\min}$ [kW] is the minimum hot utility, and $\sum Q_{\mathrm{cold}}$ [kW] and
$\sum Q_{\mathrm{hot}}$ [kW] are the total cold-stream and hot-stream duties. The **pinch** is the shifted temperature at which the
cascade, with $Q_{H,\min}$ added at the top, first reaches zero: the point of closest approach between the hot and cold
streams, which divides the problem into a part above and a part below it. The composite and grand composite curves on the
App panel come from this cascade. On the cold end (left), the hot composite overhangs the cold composite by the
minimum cold utility $Q_{C,\min}$; on the hot end (right), the cold composite overhangs the hot composite by the
minimum hot utility $Q_{H,\min}$.

The problem table cannot see forbidden matches. The **expanded transshipment model** (Papoulias & Grossmann 1983) can: with
$q_{ijk}$ the heat from hot $i$ to cold $j$ in interval $k$ and $R_{ik}$ the heat hot $i$ carries down to interval $k+1$,

$$R_{ik} - R_{i,k-1} + \sum_j q_{ijk} = Q_{ik}^{\mathrm{H}},\qquad \sum_i q_{ijk} = Q_{jk}^{\mathrm{C}},\qquad q, R \ge 0 \qquad (3)$$

where $Q_{ik}^{\mathrm{H}}$ [kW] is the heat hot stream $i$ releases in interval $k$ and $Q_{jk}^{\mathrm{C}}$ [kW] is the heat cold stream $j$
requires in interval $k$, and where hot utilities are hot "streams" with an unknown load spread over their temperature range (all at one level if isothermal),
and cold utilities likewise. A forbidden or material-incompatible pair has no $q_{ijk}$, utility–utility pairs none either.
Minimising $\sum_u c_u Q_u$ gives the utility cost target **with** the restrictions; the difference to the unrestricted LP is
the energy penalty of the restrictions. Solved by HiGHS: highs-js in the page, scipy's HiGHS in Python.

## 5. Fewest matches: the MILP

With the utility loads fixed at their LP values, a binary $y_{ab}$ [dimensionless] marks that hot $a$ and cold $b$ (process streams or utilities)
exchange any heat: $y_{ab} = 0$ forces the pair's heat to zero, and $y_{ab} = 1$ lets it take up to the bound below:

$$\sum_k q_{abk} \le U_{ab}\, y_{ab},\qquad U_{ab} = \min(Q_a, Q_b),\qquad \min \sum w_{ab}\, y_{ab} \qquad (4)$$

Here $U_{ab}$ [kW] is an upper bound on the heat the pair can exchange, the smaller of the two stream duties $Q_a$
[kW] and $Q_b$ [kW], and not the overall coefficient $U$ of §2; $w_{ab}$ [dimensionless] is the weight of the pair
in the objective. Fewest matches is a step of its own because the LP of §4 fixes only the
utility loads: how many exchangers realise those loads is decided here, before any arrangement exists.

$w = 1$ counts units; the "weighted" option uses each pair's exchanger cost at 100 m² relative to a carbon-steel unit, so
expensive materials and penalty factors are avoided where possible. The model does not split the problem at the pinch; it counts
each pair once, as Letsios et al. (2018) do.

## 6. The network: stage-wise superstructure

The network model is the stage-wise superstructure of Yee & Grossmann (1990), with **isothermal mixing**. There are $K$ stages
(default $\max(N_H, N_C)$, where $N_H$ is the number of hot streams and $N_C$ the number of cold streams); in stage $k$ any hot $i$ may meet any allowed cold $j$, and a stream with several matches in a stage
is split, all branches leaving at the stage temperature. With loads $q_{ijk}$ (the index $k$ now counts stages, not
the temperature intervals of §4), the temperatures follow from energy balances,

$$t_{i,k+1} = t_{i,k} - \frac{1}{F_i}\sum_j q_{ijk},\qquad t_{j,k} = t_{j,k+1} + \frac{1}{F_j}\sum_i q_{ijk} \qquad (5)$$

with $t_{i,1} = T^{\mathrm{in}}_i$ and $t_{j,K+1} = T^{\mathrm{in}}_j$, where $t_{i,k}$ [°C] is the temperature of
hot stream $i$ entering stage $k$ and $t_{j,k}$ [°C] is the temperature of cold stream $j$ leaving stage $k$.
Match $(i,j,k)$ has end differences
$t_{ik} - t_{jk} \ge \mathrm{EMAT}$ and $t_{i,k+1} - t_{j,k+1} \ge \mathrm{EMAT}$. A cooler sits at the cold end of each hot stream
and a heater at the hot end of each cold stream, with loads $F_i(t_{i,K+1} - T^{\mathrm{out}}_i) \ge 0$ and
$F_j(T^{\mathrm{out}}_j - t_{j1}) \ge 0$; a utility may be switched off, and the stream must then meet its target exactly. Each stream
uses one utility, chosen among those whose temperatures fit its target (part of the topology).

## 7. The loads: a barrier NLP

For a fixed topology the loads minimise

$$\varphi(q) = \frac{\mathrm{TAC}(q)}{C_0} - \tau\sum_c \ln \sigma_c(q) + \mu\sum_{s \in \mathcal{S}_{\mathrm{off}}} \left(\frac{Q_s}{Q_s^{\mathrm{duty}}}\right)^2 \qquad (6)$$

where $\varphi$ [dimensionless] is the barrier objective, $q$ [kW] is the vector of match loads, $C_0$ [\$/yr] is the TAC at the starting point (or 1 \$/yr, if that is larger), so that the first term is of
order one, the slacks $\sigma_c$ are the loads [kW], the end differences minus EMAT [K] and the loads of switched-on utilities [kW] (all linear in
$q$), and the last sum drives the utility load of switched-off streams to zero; in that sum
$\mathcal{S}_{\mathrm{off}}$ is the set of streams whose utility is switched off, $s \in \mathcal{S}_{\mathrm{off}}$
indexes those streams, $Q_s$ [kW] is the utility load of switched-off stream $s$, $Q_s^{\mathrm{duty}}$ [kW] is
that stream's duty, and their ratio $r_s = Q_s/Q_s^{\mathrm{duty}}$ [dimensionless] is the
relative load that §9 uses. $\tau$ [dimensionless] goes from $10^{-3}$ to $10^{-9}$ and $\mu$ [dimensionless]
from $10$ to $10^7$ in seven levels, the solver's fixed continuation settings; each level is an L-BFGS run
(L-BFGS is a limited-memory quasi-Newton method; memory 8, Armijo backtracking line search) whose steps never leave the
interior: because the slacks are linear, the largest safe step is $\min\{-\sigma_c/\Delta\sigma_c : \Delta\sigma_c < 0\}$, and the
step is capped at 0.99 of it. The gradient is exact: the cost sensitivities to every stage temperature are collected and sent
back through the temperature recurrences in reverse (an adjoint), checked against finite differences in the tests. A start
point with infeasible loads is scaled down by the largest factor that makes it feasible (bisection).

Concave costs ($\beta < 1$) make this NLP non-convex, so it finds a local optimum for the topology it is given;
the sequential step of §8 works within the MILP topology, and the search of §9 explores other topologies.

## 8. The sequential route, step 3

The MILP gives matches and loads but no arrangement. Step 3 gives each MILP process match its own stage, ordered by the
load-weighted mean temperature of its exchange, $\sum_k q_{abk}\bar T_k / \sum_k q_{abk}$ with $\bar T_k$ the midpoint
temperature of interval $k$ on the hot scale (hotter first), gives each stream the utility the MILP used, optimises the loads
(§7), and then greedily moves single matches to other stages and switches single utilities, keeping any change that lowers
the TAC. Step 3 minimises the TAC from the LP/MILP initialisation with no constraint on the utility loads, so the
final utility loads can exceed the LP target when extra utility buys a larger reduction in exchanger area: on the
default case the Step 3 utility cost is 92,356 \$/yr against the LP target of 69,975 \$/yr. The App panel runs
steps 1–3 in sequence; the annealing search of §9 is the alternative to step 3's fixed starting arrangement.

## 9. Topology: simulated annealing

A move adds a random allowed match $(i,j,k)$, removes one, moves one to another stage, or changes one stream's utility (or
switches it off). The candidate's loads are optimised (warm start: surviving matches keep their loads) and it is accepted with
probability $\min(1, e^{-\Delta/T_{\mathrm{SA}}})$, where $\Delta$ [\$/yr] is the change of the annealing objective
(TAC plus a penalty of
ten times the starting TAC multiplied by the sum of the relative missed-target residuals $r_s$ of §7) and
$T_{\mathrm{SA}}$ [\$/yr], the annealing temperature, has cost units, not kelvin: $T_{\mathrm{SA}}$ falls
geometrically from 5&#8239;% to 0.01&#8239;% of the starting TAC. On the page several chains run in parallel Web Workers; after each
epoch all chains restart from the best network found, at a starting $T_{\mathrm{SA}}$ of 1&#8239;% of the starting TAC.

## 10. Discussion

The sequential method returns a network whose unit count is the MILP minimum of §5 and whose loads are locally
optimal for its arrangement (§§7–8). Its utility cost is not the LP target of §4: Step 3 trades extra utility
against smaller exchanger area (§8), so the restriction penalty of point 1 is a property of the target, visible
before any exchanger is drawn, not of the finished network. Two
limits bound that result. Load optimisation is local (§7), and the sequential arrangement is one starting
topology among many; the annealing search of §9 addresses both limits at the cost of computation time, and the
Benchmarks panel measures what the search achieves against published optima. Every cost in the comparison is
a study-level estimate (§2): the ranking of two networks at one set of inputs is the page's result, not the
absolute TAC. On the default case the sequential route composes as the steps promise: the LP target of
69,975 \$/yr and the 7 MILP matches become a network at a TAC of 260,449 \$/yr after step 3, a value the
Python panel reproduces in its load-optimisation step. The App panel applies the same steps to the case selected
in the sidebar; its four metrics are the LP
utility cost target and the restriction penalty of §4, the MILP match count of §5, and the lowest TAC found
by the methods of §§7–9.


## References

- Linnhoff, B. and Hindmarsh, E. (1983). The pinch design method for heat exchanger networks. *Chemical
  Engineering Science*, 38(5), 745–763. DOI: 10.1016/0009-2509(83)80185-7.
- Papoulias, S. A. and Grossmann, I. E. (1983). A structural optimization approach in process synthesis — II.
  Heat recovery networks. *Computers & Chemical Engineering*, 7(6), 707–721. DOI: 10.1016/0098-1354(83)85023-6.
- Yee, T. F. and Grossmann, I. E. (1990). Simultaneous optimization models for heat integration — II. Heat
  exchanger network synthesis. *Computers & Chemical Engineering*, 14(10), 1165–1184.
  DOI: 10.1016/0098-1354(90)85010-8.
- Letsios, D., Kouyialis, G. and Misener, R. (2018). Heuristics with performance guarantees for the minimum
  number of matches problem in heat recovery network design. *Computers & Chemical Engineering*, 113, 57–85.
  DOI: 10.1016/j.compchemeng.2018.03.002.
- Furman, K. C. and Sahinidis, N. V. (2004). Approximation algorithms for the minimum number of matches problem
  in heat exchanger network synthesis. *Industrial & Engineering Chemistry Research*, 43(14), 3554–3565.
- Seider, W. D., Lewin, D. R., Seader, J. D., Widagdo, S., Gani, R. and Ng, K. M. *Product and Process Design
  Principles*, 4th edition. Wiley, 2017. (Exchanger cost correlations and the material factor of Eq. 16.44,
  §16.5, pp. 449–469, as coded in BioSTEAM.)
- Turton, R., Bailie, R. C., Whiting, W. B., Shaeiwitz, J. A. and Bhattacharyya, D. *Analysis, Synthesis and
  Design of Chemical Processes*, 5th edition. Prentice Hall, 2018. (CAPCOST exchanger cost correlations,
  Appendix A, pp. 1283–1310.)
