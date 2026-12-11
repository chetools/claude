## 1. The physical picture

A multitubular fixed-bed reactor is a bundle of narrow tubes packed with catalyst and
surrounded by a coolant (often molten salt) at temperature $T_{\mathrm{c}}$, the coolant
temperature in kelvin (K). A strongly exothermic
reaction, here the partial oxidation of o-xylene to phthalic anhydride, releases heat
at a rate that can exceed the rate of heat removal through the tube wall. The temperature
reaches a maximum, the
**hot spot**, a short distance into the bed. Further down, the reactant is depleted and heat
removal exceeds heat release, so the temperature decreases again.

The reaction rate grows exponentially with temperature (Arrhenius), and that exponential
feedback sets the severity of the hot spot. If the feed is a little richer or the coolant a
little hotter, the hot spot can grow from tens of kelvin to hundreds. That jump is **runaway**: catalyst
damage, loss of selectivity (here, total combustion to CO₂), and a safety hazard. Near the
boundary the hot-spot temperature is **parametrically sensitive**: a small change in an
input produces a large change in the output. This page computes that sensitivity directly
and maps it over the operating conditions.

## 2. The 2D pseudo-homogeneous model

The model rests on four assumptions:

1. **Steady state.**
2. **Pseudo-homogeneous.** Gas and catalyst share one temperature and composition locally, so there are no interphase gradients.
3. **Plug flow with radial dispersion.** The superficial mass flux $G$, the mass flow rate per unit tube cross-section in kilograms per square metre per second (kg m$^{-2}$ s$^{-1}$), is uniform over the cross-section. The superficial velocity is $u = G/\rho_{\mathrm{g}}$, where $\rho_{\mathrm{g}}$ is the gas density in kilograms per cubic metre (kg m$^{-3}$) and $u$ is in metres per second (m s$^{-1}$). Mixing in the radial direction is described by effective transport coefficients:
   - an effective radial conductivity $\lambda_{\mathrm{er}}$ in watts per metre per kelvin (W m$^{-1}$ K$^{-1}$) and an effective radial dispersivity $D_{\mathrm{er}}$ in square metres per second (m$^{2}$ s$^{-1}$), which lump conduction through the solid, the gas and radiation;
   - a wall coefficient $\alpha_{\mathrm{w}}$ in watts per square metre per kelvin (W m$^{-2}$ K$^{-1}$), which captures the extra resistance next to the wall where the packing is looser.
4. **Axial dispersion neglected.** The bed length $L$ in metres (m) and the particle diameter $d_{\mathrm{p}}$ in metres (m) give $L/d_{\mathrm{p}} = 3/0.003 = 1000$ for the base case, well above the value of about 50 at which axial dispersion ceases to affect the temperature field at the accuracy sought here.

Consider a ring of radius $r$ in metres (m), thickness $dr$ (the differential of $r$, in m) and length $dz$ (the differential of the axial coordinate $z$, in m). Balancing convection in and out, radial
dispersion in and out, and generation by reaction, with reactant carried into the ring by the flow, gives:

$$
\frac{G}{M_{\mathrm{m}}}\frac{\partial y}{\partial z} = \frac{\rho_{\mathrm{g}} D_{\mathrm{er}}}{M_{\mathrm{m}}}\,\frac{1}{r}\frac{\partial}{\partial r}\!\left(r\frac{\partial y}{\partial r}\right) - \rho_{\mathrm{B}}\, r_{\mathrm{A}}(p, T) \tag{1}
$$

where $y = p/P$ is the reactant mole fraction (dimensionless), $p$ is the reactant partial pressure in atmospheres (atm), $P = 1$ atm is the total pressure, $M_{\mathrm{m}}$ is the mean molar mass of the gas in kilograms per kilomole (kg kmol$^{-1}$), $T$ is the temperature in kelvin (K), $\rho_{\mathrm{B}}$ is the catalyst bulk density in kilograms per cubic metre (kg m$^{-3}$), and $r_{\mathrm{A}}(p, T)$ is the reaction rate per kilogram of catalyst in kilomoles per kilogram of catalyst per second (kmol kg$_{\mathrm{cat}}^{-1}$ s$^{-1}$).

$$
G c_{p} \frac{\partial T}{\partial z} = \lambda_{\mathrm{er}}\,\frac{1}{r}\frac{\partial}{\partial r}\!\left(r\frac{\partial T}{\partial r}\right) + (-\Delta H)\,\rho_{\mathrm{B}}\, r_{\mathrm{A}}(p, T) \tag{2}
$$

where $c_{p}$ is the gas heat capacity in joules per kilogram per kelvin (J kg$^{-1}$ K$^{-1}$) and $-\Delta H$ is the heat released per kilomole reacted in joules per kilomole (J kmol$^{-1}$), positive for this exothermic reaction. The rate is Froment's pseudo-first-order law, with a large excess of oxygen (the oxygen partial pressure $p_{\mathrm{O_2}}$ in atm held constant):

$$
r_{\mathrm{A}} = k(T)\,p\,p_{\mathrm{O_2}}, \qquad k(T) = \exp\!\left(\ln A - \frac{E/R}{T}\right) \tag{3}
$$

where $k(T)$ is the rate constant in kilomoles per kilogram of catalyst per hour per square atmosphere (kmol kg$_{\mathrm{cat}}^{-1}$ h$^{-1}$ atm$^{-2}$), $\ln A$ is the natural logarithm of the pre-exponential factor in the same units as $k(T)$ (dimensionless as written), and $E/R$ is the activation temperature in kelvin (K), with $E$ the activation energy and $R$ the gas constant.

The boundary conditions are:
- **Inlet** ($z = 0$): $T = T_{\mathrm{in}}$, the inlet temperature in kelvin (K), and $p = p_0$, the inlet reactant partial pressure in atm.
- **Axis** ($r = 0$): symmetry, $\partial/\partial r = 0$.
- **Wall** ($r = R$), where $R$ is the tube radius in metres (m): no mass flux, and the heat conducted to the wall equals the heat passed to the coolant:

$$
-\lambda_{\mathrm{er}}\left.\frac{\partial T}{\partial r}\right|_{R} = \alpha_{\mathrm{w}}\,(T_{R} - T_{\mathrm{c}}). \tag{4}
$$

where $T_{R}$ is the temperature at the wall in kelvin (K).

## 3. Dimensionless form

The scaled variables are $\xi = z/L$ (dimensionless axial coordinate), $\rho = r/R$ (dimensionless radial coordinate), the conversion $x = 1 - p/p_0$ (dimensionless), and the
**Frank-Kamenetskii temperature**:

$$
\theta = \gamma\,\frac{T - T_0}{T_0}, \qquad \gamma = \frac{E}{R\,T_0}, \qquad T_0 = T_{\mathrm{in}}. \tag{5}
$$

where $\theta$ is the dimensionless temperature and $\gamma$ is the dimensionless Arrhenius number. This choice of $\theta$ makes the Arrhenius factor exact and compact. Since $T/T_0 = 1 + \theta/\gamma$,

$$
\frac{k(T)}{k(T_0)} = \exp\!\left[\gamma\left(1 - \frac{T_0}{T}\right)\right] = \exp\!\left(\frac{\theta}{1 + \theta/\gamma}\right) \;\xrightarrow{\;\gamma\to\infty\;}\; e^{\theta}. \tag{6}
$$

One unit of $\theta$ is $T_0^2 R/E = T_0/\gamma = 28.6$ K for o-xylene at $T_0 = 625$ K: in the limit $\gamma \to \infty$ it is the temperature rise that multiplies the
rate by $e$. At the finite $\gamma = 21.8$ of the base case the multiplier per unit of $\theta$ is $\exp(1/(1 + 1/\gamma)) = 2.60$, below $e = 2.718$; the $28.6$ K figure and the factor $e$ are the $\gamma \to \infty$ values. Substituting gives

$$
\frac{\partial x}{\partial \xi} = a_{\mathrm{m}}\,\nabla_\rho^2 x + \mathrm{Da}\,r(x,\theta) \tag{7}
$$

$$
\frac{\partial \theta}{\partial \xi} = a_{\mathrm{h}}\,\nabla_\rho^2 \theta + S\,\mathrm{Da}\,r(x,\theta), \tag{8}
$$

$$
r(x,\theta) = (1 - x)\,\exp\!\left(\frac{\theta}{1 + \theta/\gamma}\right), \qquad
\nabla^2_\rho = \frac{1}{\rho}\frac{\partial}{\partial\rho}\rho\frac{\partial}{\partial\rho}, \tag{9}
$$

where $a_{\mathrm{m}}$ and $a_{\mathrm{h}}$ are the dimensionless radial mass-dispersion and heat-conduction coefficients, $\mathrm{Da}$ is the Damköhler number, $S$ is the dimensionless heat-of-reaction coefficient, $r(x,\theta)$ is the dimensionless rate, and $\nabla^2_\rho$ is the radial Laplacian in $\rho$; the groups are defined in the table below. The wall condition is $\partial\theta/\partial\rho = -\mathrm{Bi}\,(\theta - \theta_{\mathrm{w}})$ at $\rho = 1$, where $\mathrm{Bi}$ is the Biot number and $\theta_{\mathrm{w}}$ is the coolant temperature on the $\theta$ scale.

| group | definition | meaning |
|---|---|---|
| $\gamma$ | $E/(R T_0)$ | temperature sensitivity of the rate |
| $S$ | $\gamma\,\Delta T_{\mathrm{ad}}/T_0$, with $\Delta T_{\mathrm{ad}} = (-\Delta H)\,p_0/(P M_{\mathrm{m}} c_{p})$ the adiabatic temperature rise in kelvin (K) | heat potential of the feed, in units of $\theta$ |
| $\mathrm{Da}$ | $L\,M_{\mathrm{m}} \rho_{\mathrm{B}} P\, k(T_0)\, p_{\mathrm{O_2}}/G$ | reaction speed at the inlet relative to throughput |
| $a_{\mathrm{h}}$ | $\lambda_{\mathrm{er}} L/(G c_{p} R^2)$ | radial conduction relative to axial convection |
| $a_{\mathrm{m}}$ | $D_{\mathrm{er}} L/(u R^2)$ | radial mass dispersion relative to axial convection |
| $\mathrm{Bi}$ | $\alpha_{\mathrm{w}} R/\lambda_{\mathrm{er}}$ | radial conduction resistance relative to wall heat-transfer resistance |
| $\theta_{\mathrm{w}}$ | $\gamma (T_{\mathrm{c}} - T_0)/T_0$ | coolant temperature |

The **heat-of-reaction coefficient** $S\,\mathrm{Da}$ follows from dividing the energy balance by
$G c_{p} T_0/(\gamma L)$ and using $p = p_0 (1 - x)$. The feed partial pressure appears **only in S**: doubling $p_0$
doubles the heat released per unit conversion.

## 4. The 1D model and the link to 2D

When radial gradients are ignored, one cross-sectional average temperature remains, and the
wall resistance and bed resistance combine into one overall coefficient $U$, the overall heat-transfer coefficient in watts per square metre per kelvin (W m$^{-2}$ K$^{-1}$):

$$
\frac{\mathrm{d}x}{\mathrm{d}\xi} = \mathrm{Da}\,r(x,\theta) \tag{10}
$$

$$
\frac{\mathrm{d}\theta}{\mathrm{d}\xi} = S\,\mathrm{Da}\,r(x,\theta) - \mathrm{St}\,(\theta - \theta_{\mathrm{w}}), \qquad
\mathrm{St} = \frac{2UL}{R\,G\,c_{p}}, \qquad
\frac{1}{U} = \frac{1}{\alpha_{\mathrm{w}}} + \frac{R}{4\lambda_{\mathrm{er}}}. \tag{11}
$$

where $\mathrm{St}$ is the Stanton number of the 1D model. Equation (10) is the 1D species balance: with radial gradients ignored, the dispersion term of Eq. (7) drops out and conversion advances by reaction alone.

The term $R/(4\lambda_{\mathrm{er}})$ comes from the conduction resistance of a cylinder with a uniformly
distributed heat source: the parabolic radial profile has a mean-to-wall difference of
$q R^2 /(8 \lambda_{\mathrm{er}})$ per unit volumetric source $q$, the volumetric heat-release rate in watts per cubic metre (W m$^{-3}$). It is the standard 1D–2D
correspondence.

**Why 2D runs hotter.** In the 2D model heat released at the axis must first cross the bed
by conduction before the wall can remove it. The axis runs hotter than the radial average that the
1D model tracks. Because the rate is exponential in temperature, the hotter core reacts faster still.
The 2D model predicts higher hot spots and runaway at milder conditions than the 1D
model with the "equivalent" $U$. The difference grows with $\mathrm{Bi}$ and with tube diameter.

## 5. Method of lines: finite volumes in the radius

The axial coordinate behaves like time: information only travels downstream. The discretization
covers **only** $\rho$, and the resulting ODE system is integrated in $\xi$. This is the
*method of lines*.

Divide $0 \le \rho \le 1$ into $N$ annular cells of width $d = 1/N$, where $N$ is the number of radial cells (dimensionless count). Cell $i$ (index $i = 0, \dots, N-1$) has faces
$\rho_{\mathrm{w}} = i\,d$ and $\rho_{\mathrm{e}} = (i+1)\,d$, the dimensionless radii of its inner (west) and outer (east) faces, and area per radian $V_i = (\rho_{\mathrm{e}}^2 - \rho_{\mathrm{w}}^2)/2$, the dimensionless cell area per radian. Let $\psi$ denote a generic scalar field on the bed (either $x$ or $\theta$).
Integrating $\nabla^2_\rho \psi$ over the cell turns it into a difference of fluxes. This step is exact; only
the face gradients are approximated:

$$
\int_{\rho_{\mathrm{w}}}^{\rho_{\mathrm{e}}} \frac{1}{\rho}\frac{\partial}{\partial\rho}\Big(\rho\frac{\partial \psi}{\partial \rho}\Big)\rho\,d\rho
= \Big[\rho \frac{\partial \psi}{\partial\rho}\Big]_{\rho_{\mathrm{w}}}^{\rho_{\mathrm{e}}}
\;\Rightarrow\;
(\nabla^2 \psi)_i \approx \frac{1}{V_i}\left[\rho_{\mathrm{e}}\frac{\psi_{i+1}-\psi_i}{d} - \rho_{\mathrm{w}} \frac{\psi_i - \psi_{i-1}}{d}\right]. \tag{12}
$$

where $\psi_i$ is the value of $\psi$ at the centre of cell $i$.

- **Axis.** The innermost face has $\rho_{\mathrm{w}} = 0$, so the flux vanishes there automatically. Symmetry is built in,
  and there is no $1/\rho$ singularity to treat.
- **Wall.** The wall temperature $\theta_{R}$, the dimensionless temperature at the wall, is an unknown that lives half a cell from the last
  centre. Writing $\partial\theta/\partial\rho \approx (\theta_{R} - \theta_{N-1})/(d/2)$, where $\theta_{N-1}$ is the dimensionless temperature at the centre of the last cell, and equating to
  $-\mathrm{Bi}(\theta_{R} - \theta_{\mathrm{w}})$ eliminates $\theta_{R}$:

$$
\rho\frac{\partial \theta}{\partial\rho}\Big|_{1} = -\mathrm{Bi}_{\mathrm{eff}}\,(\theta_{N-1} - \theta_{\mathrm{w}}), \qquad
\mathrm{Bi}_{\mathrm{eff}} = \frac{\mathrm{Bi}}{1 + \mathrm{Bi}\,d/2}. \tag{13}
$$

where $\mathrm{Bi}_{\mathrm{eff}}$ is the effective Biot number of the last cell. The scheme is conservative, meaning the heat leaving one cell enters the next, and it is second-order accurate.
The test suite checks the order on a grid sequence and compares with the exact Bessel-series
solution for cooling without reaction.

## 6. Why the system is stiff, and the Rosenbrock method

Stacking the unknowns as $y = [x_0, \theta_0, x_1, \theta_1, \dots]$, where $y$ is the state vector and $x_i$, $\theta_i$ are the conversion and dimensionless temperature in cell $i$, gives
$dy/d\xi = f(y)$ with $2N$ equations, where $f$ is the right-hand-side function of the discretized model. The Jacobian $J = \partial f/\partial y$ has two kinds of entries:
- **Dispersion.** It couples each cell to its neighbours with entries of order $a_{\mathrm{h}} N^2$, which is large for fine grids.
- **Reaction.** It couples $x$ and $\theta$ within a cell through $\partial r/\partial\theta \propto e^{\theta}$, which becomes enormous at the hot spot.

The eigenvalues of $J$ span many orders of magnitude, and the problem is **stiff**. An explicit method
would need $h \lesssim 2/|\lambda_{\max}|$ everywhere, even where nothing is happening, where $h$ is the step size in $\xi$ and $\lambda_{\max}$ is the eigenvalue of $J$ of largest magnitude.

A **Rosenbrock method** is an implicit Runge–Kutta method linearized once per step. Each
stage solves a linear system with the same matrix $W = I - h\,d_{\mathrm{R}}\,J$, where $I$ is the identity matrix and $d_{\mathrm{R}} = 1/(2+\sqrt2)$ is the Rosenbrock coefficient, so there are no Newton iterations. The method used here is the
two-stage, order 2 method with an embedded order-3 error estimate of Shampine & Reichelt
(MATLAB's `ode23s`), with $d_{\mathrm{R}} = 1/(2+\sqrt2)$ and $e_{32} = 6+\sqrt2$:

$$
\begin{aligned}
W k_1 &= f(y_n)\\
W (k_2 - k_1) &= f\!\left(y_n + \tfrac12 h k_1\right) - k_1\\
y_{n+1} &= y_n + h\,k_2\\
W k_3 &= f(y_{n+1}) - e_{32}\left(k_2 - f(y_n + \tfrac12 h k_1)\right) - 2\left(k_1 - f(y_n)\right)\\
\mathrm{err} &= \tfrac{h}{6}\,(k_1 - 2k_2 + k_3).
\end{aligned} \tag{14}
$$

where $y_n$ is the state at step $n$, $k_1$, $k_2$ and $k_3$ are the stage increments, and $\mathrm{err}$ is the embedded error estimate. The step is accepted if $\max_i |\mathrm{err}_i|/(\mathrm{atol} + \mathrm{rtol}\,|y_i|) \le 1$, where $\mathrm{atol}$ and $\mathrm{rtol}$ are the absolute and relative error tolerances. The next step is
$h \leftarrow h\cdot\min(5, \max(0.2, 0.8\,\mathrm{err}^{-1/3}))$, with $\mathrm{err}$ here the scaled maximum error of the step just taken. Near the hot spot the steps shrink
automatically to resolve the steep front, and afterwards they grow again.

With interleaved unknowns $W$ is **block-tridiagonal** with $2\times2$ blocks: reaction within a
cell, dispersion to the two neighbours. Block Gaussian elimination (block Thomas) solves
it in $O(N)$ operations instead of $O(N^3)$. Python uses LAPACK's banded solver for the same
structure (bandwidth 2).

## 7. Locating the hot spot

The peak almost never coincides exactly with an accepted step. Between steps $n$ and $n+1$ both the
values $\theta_n$ and the slopes $\theta'_n = f_\theta(y_n)$ are known, where $f_\theta$ is the $\theta$ component of $f$, so the solution there is a cubic
Hermite polynomial. Maximising it analytically amounts to finding where its derivative, a quadratic, has a root. A plain
parabola through three samples fails at the sharp "corner" a runaway hot spot develops,
where the slope jumps from very large to slightly negative. The interpolation is applied bracket by bracket only while the hottest cell is unchanged within the bracket; a bracket in which the hottest cell changes is skipped, because the value and slope sequences then belong to different cells.

For the *sensitivity* of the peak the **envelope theorem** applies. At the maximum,
$\partial\theta/\partial\xi = 0$, so, with $\theta^*$ the peak value of $\theta$, $\xi^*$ the axial position of the peak, and $\phi$ a generic input parameter,

$$
\frac{d\theta^*}{d\phi} = \frac{d}{d\phi}\,\theta\big(\xi^*(\phi);\phi\big)
= \underbrace{\frac{\partial\theta}{\partial\xi}\Big|_{\xi^*}}_{=0}\frac{d\xi^*}{d\phi} + \frac{\partial \theta}{\partial \phi}\Big|_{\xi^*}
= \frac{\partial \theta}{\partial \phi}\Big|_{\xi^*}. \tag{15}
$$

The peak location can be frozen when differentiating.

## 8. Parametric sensitivity

The **normalized sensitivity** of an output $y_{\mathrm{out}}$ (here the hot-spot temperature $T^*$, the maximum temperature in kelvin) to an input
$\phi$ is

$$
s(y_{\mathrm{out}};\phi) = \frac{\phi}{y_{\mathrm{out}}}\,\frac{\partial y_{\mathrm{out}}}{\partial \phi} = \frac{\partial \ln y_{\mathrm{out}}}{\partial \ln \phi}, \tag{16}
$$

the percentage change of $y_{\mathrm{out}}$ per percentage change of $\phi$. It is dimensionless and comparable across
inputs.

**Sensitivity equations.** Differentiating the model $y' = f(y,\phi)$ with respect to $\phi$ gives a
linear ODE for $w = \partial y/\partial\phi$, the sensitivity of the state:

$$
w' = J(y)\,w + \frac{\partial f}{\partial \phi}, \qquad w(0) = \frac{\partial y(0)}{\partial\phi}. \tag{17}
$$

Near runaway $J$ has a large positive eigenvalue, from the reaction feedback outrunning cooling.
$w$ is then amplified exponentially, and that amplification is the sensitivity.

**Three ways to compute $\partial\theta^*/\partial\phi$** (all three are on this page):

1. **Finite differences** (the Python code): $[\theta^*(\phi+h) - \theta^*(\phi-h)]/2h$. This needs two extra
   solves. It is also fragile exactly where it matters: a large $h$ smears the steep curve, while a small $h$
   amplifies the solver's tolerance noise, of relative size about $\mathrm{rtol}/h$. The Python breakdown shows this
   V-shaped error.
2. **Sensitivity equations**, integrated alongside the model.
3. **Forward-mode automatic differentiation** (the Rust code). Every number is paired with a second
   component, $v + \dot v\,\varepsilon$ with $\varepsilon^2 = 0$, where $v$ is the value and $\dot v$ is its derivative with respect to the seeded input, and every arithmetic operation applies the chain
   rule exactly:
   $(a + \dot a\varepsilon)(b + \dot b \varepsilon) = ab + (\dot a b + a \dot b)\varepsilon$ and
   $e^{a + \dot a\varepsilon} = e^a + \dot a e^a \varepsilon$.

   Seeding the chosen input with $\dot\phi = 1$ and running the *same* Rosenbrock code once yields the exact
   derivative of the discrete solution. This is equivalent to option 2, because the dual parts satisfy the
   discretized sensitivity equations, but with no extra code. Two details make it accurate:
   - the step sizes are plain numbers, so they are not differentiated;
   - the error test also checks the derivative parts (scaled by their largest component), so the
     sensitivities are resolved as well as the solution.

## 9. Using the page

- **App → Hot spot**: the 2D temperature and conversion fields for the sidebar inputs, with axial
  and radial profiles and the 1D model for comparison.
- **App → Sensitivity sweep**: $T^*$ and $s$ along one input, for the 2D and the 1D model, where $s$ is the normalized sensitivity of Eq. (16).
- **App → Sensitivity map**: $\log_{10}|s|$ and $T^*$ over coolant temperature × feed partial pressure,
  with the operating point.

## References

- G. F. Froment, *Fixed bed catalytic reactors – current design status*, Ind. Eng. Chem. 59(2), 18–27 (1967).
- G. F. Froment, K. B. Bischoff, J. De Wilde, *Chemical Reactor Analysis and Design*, 3rd ed., Wiley (2011), Ch. 11, §11.7, p. 565.
- D. A. Frank-Kamenetskii, *Diffusion and Heat Transfer in Chemical Kinetics*, 2nd ed., Plenum (1969), Ch. VII.
- L. F. Shampine, M. W. Reichelt, *The MATLAB ODE suite*, SIAM J. Sci. Comput. 18, 1–22 (1997).
