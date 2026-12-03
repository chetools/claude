# PAGE IN PANEL ORDER

## Landing
A fluid flows through a bed of particles, and the design quantities of the bed — the pressure drop it
    costs, the permeability that sets it, and the spread of residence times inside it — are normally taken from
    correlations that average over the pores. This page computes the flow inside the pores instead, around every
    particle, with the lattice-Boltzmann method, and measures those quantities from the simulated field.

The bed is a two-dimensional layer of disks. Flow enters from the left under a uniform driving force per
    unit volume that stands in for the pressure gradient; that gradient is the governing cost of a packed bed, because it is what the pump
    must supply. A few wide, connected pores carry most of the flow (channeling), while narrow throats and the wakes
    behind particles are almost stagnant, and a tracer pulse released at the inlet comes out spread over a long tail.
    The Theory panel derives how the simulation produces the permeability, compares it with Darcy, Kozeny–Carman
    and Ergun, and obtains the residence-time distribution and the axial dispersion coefficient from the same field.

A first look. Open the App panel and let the default case run: a random bed at porosity
    ε ≈ 0.65 and particle Reynolds number Rep = 1 (Rep is defined in Theory §6,
    from the superficial velocity and the particle diameter). The metric cards settle on the bed's
    permeability, reported as k/d&sup2; (the permeability k, in units of the particle diameter d squared). Then change
    one thing — set the Preset in the sidebar to Dense random bed
    (ε ≈ 0.55) — and watch k/d&sup2; fall as the pores narrow. The Theory panel explains what that
    number is and why it moves; the App panel is met again there in full, with sweeps over porosity and Reynolds number.

## Theory panel
## 1. The physical picture

Design work treats a packed bed as a **continuum**. A pressure-drop correlation (Ergun) gives the pumping cost,
and an axial dispersion coefficient $D_L$, or a number of tanks in series, gives the spread of residence times. Both are
averages over a pore structure that the correlations do not resolve.

This page resolves it. The Navier–Stokes equations are integrated **inside the pores**, around every particle,
and the continuum quantities are then *measured* from the result:

- **Permeability.** With the flow known everywhere, the superficial velocity $U_s$ and the driving force give $k$ through Darcy's law (§7).
- **Channeling.** The velocity field is far from uniform. A few wide, connected paths carry most of the flow while
  narrow throats and the wakes behind particles are almost stagnant. The correlations hide this, but it controls dispersion.
- **Residence-time distribution.** A tracer pulse released at the inlet spreads as it moves through the bed. Its spread
  measures $D_L$ (§9).

The bed is **two-dimensional**: a layer of parallel cylinders seen end-on, rather than spheres. 2D keeps the problem
small enough to run live and to look at, and all the ideas carry over. The quantitative differences from 3D are
discussed where they matter (§2, §9). In 2D, touching particles would close the pores completely, so the
particles keep a minimum gap. That is also why 2D beds need higher porosities ($\varepsilon \gtrsim 0.5$) than real
packings ($\varepsilon \approx 0.4$).

## 2. Darcy, Kozeny–Carman and Ergun

**Darcy's law.** In slow flow the pressure gradient is proportional to the superficial velocity:

$$
-\frac{\mathrm dp}{\mathrm dx} = \frac{\mu}{k}\,U_s .
$$

The **permeability** $k$ (units m², or darcy, $1\,\mathrm D \approx 0.987\times10^{-12}\,\mathrm m^2$) is a property of the
geometry alone. Dimensional analysis says $k = d^2\,F(\varepsilon, \text{shape, arrangement})$ for some function $F$, so the page reports
$k/d^2$.

**Kozeny–Carman: the capillary-bundle model.** Replace the pore space by a bundle of tortuous tubes with the same
volume and wetted surface as the pores. Their **hydraulic radius** is pore volume per wetted area:

$$
r_h = \frac{\varepsilon}{a_s(1-\varepsilon)},\qquad a_s = \frac{\text{particle surface}}{\text{particle volume}} =
\begin{cases} 6/d & \text{spheres}\\ 4/d & \text{cylinders (disks in 2D)}\end{cases}
$$

For laminar flow in a tube the mean velocity is $u_{\text{pore}} = \dfrac{r_h^2}{2\mu}\dfrac{\Delta p}{L_e}$, where
$\Delta p$ is the pressure drop (units Pa), $\mu$ is the dynamic viscosity (units Pa·s), $L_e$ is the length of the
tortuous pore path (units m), and the factor 2 is the circular-tube value (another section shape changes it). The
fluid in the pores moves along paths of length $L_e > L$, where $L$ is the bed length (units m), and only the
component along the bed axis drives the through-flow, so the superficial velocity is
$U_s = \varepsilon\,u_{\text{pore}}\,(L/L_e)$. Substituting $r_h$ and comparing with Darcy's law gives the
permeability, with the shape factor and the tortuosity $(L_e/L)^2$ collected into one **Kozeny constant** $K$:

$$
k = \frac{\varepsilon^3}{K\,a_s^2\,(1-\varepsilon)^2}.
$$

For random packings of spheres $K \approx 5$ (Carman). Ergun's value is $K = 150/36 \approx 4.17$, which turns
$a_s = 6/d$ into the familiar **Blake–Kozeny** term $150\,\mu U_s (1-\varepsilon)^2/(\varepsilon^3 d^2)$. The model
captures the strong $\varepsilon^3/(1-\varepsilon)^2$ dependence but not the geometry: $K$ is a fitted number.
For a 2D bed of disks it comes out much larger than 5 (try the porosity sweep). In 2D the flow cannot go *around*
a particle in the third dimension, so the paths are more tortuous and the throats narrower for the same porosity.

**Inertia: Ergun's equation.** As the Reynolds number grows, the fluid must also accelerate through the throats and loses
kinetic energy in the wakes. That adds a term quadratic in velocity (Forchheimer, and Burke–Plummer for spheres):

$$
-\frac{\mathrm dp}{\mathrm dx} = 150\,\frac{\mu U_s(1-\varepsilon)^2}{\varepsilon^3 d^2} + 1.75\,\frac{\rho U_s^2(1-\varepsilon)}{\varepsilon^3 d}.
$$

In terms of a friction factor and a modified Reynolds number this reads

$$
f' \equiv \frac{(-\mathrm dp/\mathrm dx)\,d}{\rho U_s^2}\,\frac{\varepsilon^3}{1-\varepsilon} = \frac{150}{Re'} + 1.75,
\qquad Re' = \frac{\rho U_s d}{\mu(1-\varepsilon)}.
$$

For disks the viscous coefficient becomes $K(a_s d)^2 = 16K$ instead of $36K = 150$. The *Reynolds sweep* fits both
coefficients from the simulation.

**Ordered arrays.** Square arrays of cylinders have accurate results. For dilute arrays there is Sangani & Acrivos's
series in the solid fraction $\phi = 1-\varepsilon$ (cylinder radius $a$):

$$
\frac{k}{a^2} = \frac{1}{8\phi}\left(-\ln\phi - 1.476 + 2\phi - 1.774\phi^2 + 4.076\phi^3\right).
$$

For dense arrays there is Gebart's lubrication result,

$$
k = \frac{16}{9\pi\sqrt2}\left[\left(\phi_{\max}/\phi\right)^{1/2} - 1\right]^{5/2}a^2,
$$

with $\phi_{\max} = \pi/4$. These are used to check the solver (*Tests* tab and the *square array* preset).

## 3. The lattice-Boltzmann method

Instead of discretizing the Navier–Stokes equations, LBM simulates a fictitious gas whose averaged behaviour *is*
Navier–Stokes. Kinetic theory describes a gas by the distribution $f(\mathbf x, \boldsymbol\xi, t)$ of particles with
velocity $\boldsymbol\xi$. With the **BGK** collision model, the Boltzmann equation is

$$
\frac{\partial f}{\partial t} + \boldsymbol\xi\cdot\nabla f = -\frac{1}{\tau}\left(f - f^{\mathrm{eq}}\right),
$$

where collisions relax $f$ towards a local Maxwellian $f^{\mathrm{eq}}$ over a time $\tau$. The density and momentum are
its moments: $\rho = \int f\,\mathrm d\boldsymbol\xi$, $\rho\mathbf u = \int \boldsymbol\xi f\,\mathrm d\boldsymbol\xi$.

Two results from kinetic theory are used in what follows, and no more: that the moments of $f$ are the density and
momentum, and that the Chapman–Enskog expansion quoted below makes those moments obey the Navier–Stokes equations.
The expansion is stated, not derived; Krüger et al. (References) give it in full, and no later result on this page
depends on its steps, only on the viscosity and pressure relations it produces.

LBM keeps only a handful of velocities, chosen so that the moments that matter are still exact. Nine velocities
suffice because the quantities that enter the Navier–Stokes equations — mass, momentum, and the momentum flux — are
finite sums over the populations, and the set below, with its weights, makes those sums equal to the Maxwellian's
moments through fourth order, the order the momentum flux requires. On the **D2Q9** lattice
each cell holds nine populations $f_i$, moving with $\mathbf c_i \in \{(0,0), (\pm1,0), (0,\pm1), (\pm1,\pm1)\}$. With
weights $w_i = 4/9, 1/9, 1/36$ (rest, axis, diagonal), the lattice reproduces the Maxwellian moments up to fourth order
with sound speed $c_s = 1/\sqrt3$. The equilibrium is the Maxwellian expanded to second order in $\mathbf u$:

$$
f_i^{\mathrm{eq}} = w_i\,\rho\left(1 + 3\,\mathbf c_i\cdot\mathbf u + \tfrac92(\mathbf c_i\cdot\mathbf u)^2 - \tfrac32\,\mathbf u\cdot\mathbf u\right).
$$

Discretizing space and time with $\Delta x = \Delta t = 1$ along the characteristics gives the
**lattice-Boltzmann equation**, a collision followed by streaming:

$$
f_i(\mathbf x + \mathbf c_i, t+1) = f_i(\mathbf x, t) - \frac{1}{\tau}\left(f_i - f_i^{\mathrm{eq}}\right) .
$$

A multiscale (Chapman–Enskog) expansion shows that, for small Mach number $\mathrm{Ma} = |\mathbf u|/c_s$, the moments
obey the Navier–Stokes equations with

$$
p = \rho\,c_s^2,\qquad \nu = c_s^2\left(\tau - \tfrac12\right).
$$

The $-\tfrac12$ comes from the second-order accurate time discretization. The density varies by $O(\mathrm{Ma}^2)$,
so the flow is weakly compressible. At $\mathrm{Ma} \lesssim 0.1$ that error is negligible.

Why this suits a GPU: **collision is local** (only the cell's own nine numbers) and **streaming only touches nearest
neighbours**. Each cell can be updated by its own thread with no communication beyond reading eight neighbours.
There is no pressure Poisson equation to solve, unlike in incompressible Navier–Stokes solvers.

## 4. Boundaries and the driving force

**Solid walls: halfway bounce-back.** A population that would stream into a solid cell is reflected back to where
it came from, reversed:

$$
f_{\bar\imath}(\mathbf x, t+1) = f_i^*(\mathbf x, t)\quad\text{if } \mathbf x + \mathbf c_i \text{ is solid},
$$

where $\bar\imath$ is the opposite direction and $^*$ means post-collision. The round trip takes one step, so the
no-slip wall effectively sits **halfway** between the last fluid node and the first solid node. The rule is purely
local, so walls of any shape cost nothing extra. That is why LBM is a natural choice for porous media. Curved surfaces become
staircases at the resolution of the grid, costing a few percent at $D \approx 20$ cells per diameter (the Sangani–Acrivos
check). Interpolated schemes (Bouzidi, Ginzburg) remove most of this error at some cost in simplicity.

**Periodic domain and body force.** The domain is periodic in $x$ (and in $y$ unless walls are chosen). A periodic
domain cannot hold a mean pressure drop, so the flow is driven instead by a uniform **body force** $g$ per unit volume,
which is equivalent to $-\mathrm dp/\mathrm dx$. Guo's scheme adds it to second order. The force is written $g$ where
its scalar (driving-gradient) form is meant, as in §7, and $\mathbf F$ where its vector form enters the Guo source
below; $\mathbf F$ is the same force, directed along the flow. The velocity includes half the
force,

$$
\rho\mathbf u = \sum_i f_i\mathbf c_i + \tfrac12\mathbf F,
$$

and the collision gains a source $\left(1-\tfrac{1}{2\tau}\right)S_i$ with $S_i = w_i\left[3(\mathbf c_i - \mathbf u) + 9(\mathbf c_i\cdot\mathbf u)\mathbf c_i\right]\cdot\mathbf F$.
With TRT the source is split into symmetric and antisymmetric parts just like the populations (§5).

## 5. Accuracy: BGK, TRT and the "magic" parameter

With BGK, one rate $1/\tau$ controls both the viscosity *and* where the bounce-back wall effectively sits. The
effective wall position drifts with $\tau$. In a packed bed this makes the computed **permeability depend on the
viscosity**, which is unphysical. The error is several percent for $\tau \gtrsim 1$ (see Python step 7).

The **two-relaxation-time (TRT)** model separates the two roles. Every pair of opposite populations is split into a
symmetric (even) and an antisymmetric (odd) part,

$$
f_i^{\pm} = \tfrac12\left(f_i \pm f_{\bar\imath}\right),\qquad
f_i^* = f_i - \omega^+\left(f_i^+ - f_i^{\mathrm{eq}+}\right) - \omega^-\left(f_i^- - f_i^{\mathrm{eq}-}\right).
$$

- The even rate $\omega^+ = 1/\tau$ sets the viscosity.
- The odd rate $\omega^-$ is a free parameter. Ginzburg showed that the steady solution depends only on the combination
  $$
  \Lambda = \left(\frac{1}{\omega^+} - \frac12\right)\left(\frac{1}{\omega^-} - \frac12\right).
  $$
  Holding $\Lambda$ fixed while changing $\tau$ therefore gives exactly the same steady flow, and the same permeability.
  - $\Lambda = 3/16$ puts the bounce-back wall exactly halfway for straight channels: plane Poiseuille flow is reproduced to machine precision.
  - $\Lambda = 1/4$ is the most stable choice, and is used for the tracer.
  - BGK is the special case $\omega^- = \omega^+$, so $\Lambda = (\tau - \frac12)^2$ changes with $\tau$.

This freedom is used in the Reynolds sweep. To reach high $Re$ at a safe lattice velocity ($|\mathbf u| \lesssim 0.05$),
the viscosity is lowered, which changes nothing else.

**Stability and the Mach number.** The scheme needs $\tau > \tfrac12$. Close to $\tfrac12$ (low viscosity, high
Reynolds numbers) BGK becomes unstable; TRT is more robust. Compressibility errors scale as $\mathrm{Ma}^2$, so the page
reports $|\mathbf u|_{\max}/c_s$. In a bed the peak pore velocity is often 5–10 times the superficial velocity.

**Float32 on the GPU.** The populations are of order $w_i \approx 0.1$, while velocity information sits in differences
of order $10^{-4}$. Single precision has about 7 digits, so 3–4 of them would be lost. The GPU code therefore stores
$h_i = f_i - w_i$, the deviation from fluid at rest, and writes the equilibrium so that no $O(1)$ terms cancel. The
GPU vs Python tab shows that this keeps the velocity within about $10^{-6}$ of the float64 reference.

## 6. Units and dimensional matching

In lattice units $\Delta x = \Delta t = 1$, the reference density is 1, and a particle spans $D$ cells. A physical bed (diameter $d_p$, fluid
viscosity $\nu_{\mathrm{phys}}$) maps onto the lattice by matching dimensionless groups:

$$
\Delta x = \frac{d_p}{D},\qquad
\Delta t = \frac{\nu_{\mathrm{lat}}\,\Delta x^2}{\nu_{\mathrm{phys}}},\qquad
Re_p = \frac{U_s d}{\nu},\qquad Pe_m = \frac{u\,d}{D_m}.
$$

Any lattice run with the same $Re_p$, $Pe_m$ and geometry represents the physical bed exactly. Lattice speeds must stay
small (low Mach number), so a given $Re_p$ is reached with the largest viscosity the accuracy allows. In creeping flow
($Re_p \ll 1$) only the geometry matters, and $k/d^2$ is universal. The pressure gradient in SI units follows from
$-\mathrm dp/\mathrm dx = \rho\,g_{\mathrm{lat}}\,\Delta x/\Delta t^2$.

## 7. Measuring the permeability

With the body force in the role of the pressure gradient, Darcy's law gives

$$
k = \frac{\nu\,U_s}{g},\qquad U_s = \frac{1}{A}\int_A u_x\,\mathrm dA ,
$$

where $U_s$ is the **superficial** velocity: $u_x$ averaged over the whole domain, solid cells (where $u = 0$) included.
The $\nu$ form of the relation uses the lattice density $\rho = 1$ of §6, under which $\nu = \mu/\rho$ makes it the
same statement as $k = \mu U_s/g$.
Starting from rest, momentum diffuses through the pores in about one viscous time $d^2/\nu$. The page calls the flow
steady when $k$ changes by less than $2\times10^{-4}$ over half a viscous time.

With the *Adjust the driving force* option, $g$ is then rescaled to hit the requested $Re_p$. This is exact in creeping
flow and iterates in a few rounds once inertia matters. Comparing the measured $k$ with Kozeny–Carman defines the bed's
Kozeny constant, $K = \varepsilon^3 / (k\,a_s^2(1-\varepsilon)^2)$.

## 8. Tracer transport

A passive tracer of concentration $c$ obeys the advection–diffusion equation

$$
\frac{\partial c}{\partial t} + \mathbf u\cdot\nabla c = D_m\,\nabla^2 c .
$$

It is solved with its own lattice on the same grid: **D2Q5** (rest plus four neighbours, $w_0 = 1/3$, $w_{1..4} = 1/6$,
$c_s^2 = 1/3$). Its populations are written $g_i$ — the conventional letter for a second distribution, not the body
force $g$ of §4 — with the linear equilibrium

$$
g_i^{\mathrm{eq}} = w_i\,c\,\left(1 + 3\,\mathbf c_i\cdot\mathbf u\right).
$$

Here the *odd* moment carries the advective flux, and the odd relaxation rate sets the diffusivity,
$D_m = c_s^2(1/\omega^- - \tfrac12)$. The even rate follows from $\Lambda = 1/4$. The velocity $\mathbf u$ is read from the
flow solver every step.

The linear equilibrium leaves a small anisotropic error,
$D_{xx}^{\mathrm{eff}} = (c_s^2 - u_x^2)(1/\omega^- - \tfrac12)$, which is under 1 % for $u < 0.05$. The Python tests
check this exactly.

Boundary conditions:
- **Particles** are bounce-back walls for the tracer too, which means zero flux into the solid.
- **Inlet** ($x = 0$): the column is held at equilibrium with the pulse concentration $c_{\mathrm{in}}(t)$, which is 1 for
  $t_p$ steps and 0 afterwards.
- **Outlet**: zero gradient. A population that would come from beyond the outlet is copied from the outlet cell itself.
- Unlike the flow, the tracer is **not periodic** in $x$.

For the scheme to be stable and positive, the grid Péclet number $|\mathbf u|\Delta x/D_m$ should not be too large.
The page warns when $D_m$ falls below about 0.002 lattice units.

## 9. Residence-time distribution and axial dispersion

A detector records the **cup-mixing** (flow-weighted) concentration across a column $x$,
$\bar c(t) = \int u_x c\,\mathrm dy\big/\!\int u_x\,\mathrm dy$, which is what leaves the column per unit flow. Normalising gives the
**exit-age distribution** and its moments:

$$
E(t) = \frac{\bar c(t)}{\int_0^\infty \bar c\,\mathrm dt},\qquad \bar t = \int_0^\infty t\,E\,\mathrm dt,\qquad
\sigma^2 = \int_0^\infty (t - \bar t)^2E\,\mathrm dt,\qquad F(t) = \int_0^t E\,\mathrm dt' .
$$

Two practical corrections are applied:
- **Pulse width.** The input is a square pulse of width $t_p$ rather than a delta. Convolution adds $t_p/2$ to the mean
  and $t_p^2/12$ to the variance, and both are subtracted.
- **Tails.** Fluid trapped behind particles and in dead-end pores releases tracer slowly, giving a long, nearly
  exponential tail. The variance weights late times heavily, so truncating the tail biases it low. Beyond the last
  sample the signal is extended as $\bar c_T\,e^{-(t-T)/\lambda}$, with $\lambda$ fitted to the last quarter of the record.

**The axial dispersion model** treats the bed as plug flow at the interstitial velocity $u$ plus a Fickian dispersion
coefficient $D_L$ that lumps all mixing mechanisms:

$$
\frac{\partial c}{\partial t} + u\frac{\partial c}{\partial x} = D_L\frac{\partial^2 c}{\partial x^2},\qquad Pe = \frac{u L}{D_L}.
$$

Its response to a pulse depends on the boundary conditions at the bed ends (open or closed). The page sidesteps
them with the **two-detector method**. Between two planes *inside* the bed, separated by the distance
$\Delta\ell$ (units m; not the lattice spacing $\Delta x$ of §6), means and variances add, and for the
dispersion model

$$
\Delta\bar t = \frac{\Delta\ell}{u},\qquad \Delta\sigma^2 = \frac{2D_L\,\Delta\ell}{u^3}\quad\Longrightarrow\quad
\frac{\Delta\sigma^2}{\Delta\bar t^{\,2}} = \frac{2}{Pe},\qquad D_L = \frac{\Delta\sigma^2\,\Delta\ell^2}{2\,\Delta\bar t^{\,3}},
$$

whatever happens upstream of the first detector or downstream of the second. In these two-detector relations $Pe$ is
built on the detector separation, $Pe = u\,\Delta\ell/D_L$, not on the bed length $L$ of the dispersion model above;
$D_L$ is the same coefficient in both. The **tanks-in-series** model with the
same variance has $N = \Delta\bar t^{\,2}/\Delta\sigma^2 = Pe/2$. Its response is the gamma distribution
$E(\theta) = N^N\theta^{N-1}e^{-N\theta}/\Gamma(N)$ in $\theta = t/\bar t$. The RTD tab overlays both models on the
measured $E(\theta)$. They match the peak but not the long tail, which comes from stagnant pockets that neither model has.

**What controls $D_L$?**

- **Molecular diffusion** dominates at very low $Pe_m$: $D_L/D_m \to \varepsilon/\text{tortuosity}$, below 1.
- **Mechanical dispersion** dominates in the usual range. Fluid elements take different paths at different speeds, so
  $D_L \propto u\,d$ and $D_L/D_m$ grows roughly in proportion to $Pe_m$. For random packings of spheres the classic
  correlation is $D_L/D_m \approx 0.7 + 0.5\,Pe_m$, which is a particle Péclet number $u d/D_L \approx 2$.
- **Stagnant zones and boundary layers** add contributions that grow faster than $Pe_m$ (holdup dispersion). They give
  the long tails seen here, and are stronger in 2D because the flow cannot go around particles in the third direction.

**Taylor–Aris check.** In the empty-channel preset, plane Poiseuille flow between walls a distance $h$ apart spreads a
tracer far more than diffusion alone. The velocity profile shears the pulse, and transverse diffusion averages it out.
Taylor and Aris showed that the result is again Fickian, with

$$
D_{\mathrm{eff}} = D_m\left(1 + \frac{Pe_h^2}{210}\right),\qquad Pe_h = \frac{U h}{D_m},
$$

once $t \gg h^2/D_m$. The RTD tab prints this prediction next to the measured value. The same preset checks the
flow: the permeability of a plane channel is $k = h^2/12$ (per unit open width), or $(h^2 + \tfrac12)/12$ exactly when the
parabola is averaged over the $h$ cell centres, as the lattice does. Mechanical dispersion in a packed bed is the same idea:
velocity differences between flow paths, smoothed out by diffusion across them.

**Wall channeling.** Next to a flat wall particles cannot pack as tightly, so the porosity is higher and the flow faster
there. In narrow tubes ($d_t/d_p \lesssim 10$) this bypass shows up as an early shoulder in the RTD. Try the
*bed between two walls* preset.

## 10. The GPU implementation in brief

One time step is two kernels, each one GPU thread per lattice cell. (The *WebGPU* tab shows them in full.)

1. **`flow_step`** does pull streaming with bounce-back, moments, and TRT collision with Guo forcing. It reads from one
   buffer of populations and writes the next ("ping-pong"), so no thread ever overwrites data that another thread
   still needs. It also stores $(u_x, u_y, \rho)$ per cell for the tracer and the display.
2. **`tracer_step`** does the same for the five tracer populations, using the velocity just written.

Each step reads and writes about 200 bytes per cell and does a few hundred floating-point operations. The GPU is
therefore limited by **memory bandwidth**, not arithmetic. Populations are stored structure-of-arrays (all $f_1$, then
all $f_2$, …), so that neighbouring threads touch neighbouring addresses and the memory system can combine their accesses.
The canvas is coloured by a fragment shader that reads the same buffers, so nothing is copied back to JavaScript. Only
a few kilobytes of reduced statistics (sums for $U_s$, detector signals) are read back, about ten times a second.

## 11. Using the page

The landing gave a first look at the App: the default bed, one change of preset, and the fall in $k/d^2$ to watch for.
In full, the App adds the experiments that test the sections above, one per key point.

- **Permeability and Kozeny–Carman (§2, §7).** In *App → Permeability & Ergun*, run the porosity sweep. Each bed is run
  to steady creeping flow and $k$ is measured by §7; the fitted Kozeny constant $K$ states, in one number, how far the
  capillary-bundle picture of §2 holds for a 2D bed of disks. Compare it with $K \approx 5$ for spheres.
- **Channeling (§1).** In *App → Flow field*, switch the view to vorticity — the local rotation rate of the fluid,
  $\omega = \partial u_y/\partial x - \partial u_x/\partial y$ (units 1/s in physical units), whose magnitude is
  largest in the shear layers — to see the layers that bound the fast
  paths, then use *Mouse: add particles* to block the widest channel. The permeability falls by more than the added
  solid fraction alone would suggest, because the blocked path carried a disproportionate share of the flow.
- **TRT and the Reynolds sweep (§5).** The Reynolds sweep drives one bed harder while the viscosity is lowered at fixed
  $\Lambda = 3/16$, which §5 shows leaves the steady flow unchanged. Both coefficients of Ergun's form in §2 are then
  fitted from the simulated friction factors, so the viscous coefficient can be compared with $16K$ for disks.
- **Dispersion (§8, §9).** In *App → Tracer & RTD*, raise $Pe_m$ (slower molecular diffusion) and repeat the pulse.
  $D_L/D_m$ grows almost in proportion to $Pe_m$ — mechanical dispersion, not diffusion, sets the spread — while the
  long tail from stagnant pockets remains, which neither the dispersion model nor tanks in series reproduces.
- **Taylor–Aris (§9).** The empty-channel preset removes the particles. The measured dispersion is then checked
  against $D_m(1 + Pe_h^2/210)$ and the channel permeability against $k = h^2/12$: the two exact results the bed
  results are anchored to.

What the App cannot show is its own arithmetic. The *Python (step by step)* panel works through the reference
implementation that defines the calculation, with the tests that validate it; the panels after it show the GPU
implementation, check the two against each other, and measure the speed that makes the live simulation possible.

## References

- T. Krüger, H. Kusumaatmaja, A. Kuzmin, O. Shardt, G. Silva, E. M. Viggen, *The Lattice Boltzmann Method: Principles and Practice*, Springer (2017).
- S. Succi, *The Lattice Boltzmann Equation for Complex States of Flowing Matter*, Oxford (2018).
- I. Ginzburg, F. Verhaeghe, D. d'Humières, *Two-relaxation-time lattice Boltzmann scheme: about parametrization, velocity, pressure and mixed boundary conditions*, Commun. Comput. Phys. 3, 427–478 (2008).
- I. Ginzburg, *Equilibrium-type and link-type lattice Boltzmann models for generic advection and anisotropic-dispersion equation*, Adv. Water Resour. 28, 1171–1195 (2005).
- Z. Guo, C. Zheng, B. Shi, *Discrete lattice effects on the forcing term in the lattice Boltzmann method*, Phys. Rev. E 65, 046308 (2002).
- S. Ergun, *Fluid flow through packed columns*, Chem. Eng. Prog. 48, 89–94 (1952).
- P. C. Carman, *Fluid flow through granular beds*, Trans. Inst. Chem. Eng. 15, 150–166 (1937).
- A. S. Sangani, A. Acrivos, *Slow flow past periodic arrays of cylinders with application to heat transfer*, Int. J. Multiphase Flow 8, 193–206 (1982).
- B. R. Gebart, *Permeability of unidirectional reinforcements for RTM*, J. Compos. Mater. 26, 1100–1133 (1992).
- G. I. Taylor, *Dispersion of soluble matter in solvent flowing slowly through a tube*, Proc. R. Soc. A 219, 186–203 (1953); R. Aris, Proc. R. Soc. A 235, 67–77 (1956).
- O. Levenspiel, *Chemical Reaction Engineering*, 3rd ed., Wiley (1999), Ch. 11–14.
- H. S. Fogler, *Elements of Chemical Reaction Engineering*, 6th ed., Pearson (2020), Ch. 16–18.
- R. B. Bird, W. E. Stewart, E. N. Lightfoot, *Transport Phenomena*, 2nd ed., Wiley (2002), §6.4.
- J. M. P. Q. Delgado, *A critical review of dispersion in packed beds*, Heat Mass Transfer 42, 279–310 (2006).


## App panel (notes and guidance)
Flow is from left to right, driven by a uniform body force that stands in for the pressure gradient. The domain is
        periodic, so fluid leaving one edge re-enters at the opposite one; the tracer is the exception, and is not periodic
        in x (Theory §8). Most of the flow goes through a few connected wide pores: this is channeling. Theory §11
        sets the experiments for this view, one per key point. The colours are scaled to the current maximum anywhere in the bed (gain &times;1). The tracer's log scale spans three decades, showing
        the slow release from stagnant pockets that makes the long RTD tail.

The dispersion experiment for this view — raising Pem and watching
        DL/Dm, with the Taylor–Aris check in the empty-channel preset — is set in Theory §11.

The App measures; it does not explain its own arithmetic. The Python (step by step) panel takes the
      same bed and the same equations and works through the reference implementation one step at a time, with the checks
      that validate it.

The Python reference is the definition of the algorithm, and it is slow. The WebGPU panel shows the
      same functions rewritten as GPU kernels, and states why that rewrite, and not a faster CPU, is what makes the live
      simulation possible.

Two implementations of one algorithm invite one question: do they agree? The GPU vs Python panel runs
      the same case in both and compares the fields cell by cell.

Agreement settles correctness; it does not settle speed. The Performance panel races the same three
      implementations on identical work and converts the result into the memory bandwidth that limits them all.

MLUPS = million lattice-cell updates per second. A desktop GPU typically reaches 1,000–5,000 MLUPS for this
      kernel, an integrated laptop GPU a few hundred, and a single CPU core 10–40 — typical measured values, below
      the bandwidth ceilings tabulated in the WebGPU panel, which also explains why the gap exists.

## Python panel — walkthrough prose
### Step: Inputs and lattice units

Lattice-Boltzmann works in **lattice units**: the cell size $\Delta x$, the time step $\Delta t$ and the
reference density are all 1. A physical problem enters only through dimensionless groups.
- The bed is described in particle diameters: a domain $L_x/d \times L_y/d$, a porosity $\varepsilon$, and a
  minimum gap between particles (in 2D, touching disks would seal the pores).
- **Resolution** $D$ is the number of cells per particle diameter. It sets $\Delta x = d/D$.
- The relaxation time $\tau$ sets the lattice viscosity $\nu = c_s^2(\tau - \tfrac12)$ with $c_s^2 = 1/3$.

The breakdown runs on a coarse grid ($D = 10$) so that every step finishes in seconds in plain numpy. The
App tab runs the same algorithm on the GPU, typically at $D = 24$ and up to millions of cells.
`USER_INPUTS` holds the sidebar values in a live run and is empty at build time.


### Step: The D2Q9 lattice

Each cell stores nine populations $f_i$: the density of particles moving with the discrete
velocity $\mathbf c_i$ (rest, four axis neighbours, four diagonals). The weights $w_i$ are chosen so that the
lattice's velocity moments match those of a Maxwell distribution up to fourth order. That is what makes
the large-scale dynamics isotropic Navier–Stokes, even though particles move in only nine directions:

$$\sum_i w_i = 1,\qquad \sum_i w_i c_{i\alpha} c_{i\beta} = c_s^2\,\delta_{\alpha\beta},\qquad
\sum_i w_i c_{i\alpha}c_{i\beta}c_{i\gamma}c_{i\delta} = c_s^4(\delta_{\alpha\beta}\delta_{\gamma\delta}+\delta_{\alpha\gamma}\delta_{\beta\delta}+\delta_{\alpha\delta}\delta_{\beta\gamma}).$$

Odd moments vanish by symmetry. Here $\delta_{\alpha\beta}$ is the Kronecker delta (1 when $\alpha = \beta$,
0 otherwise) and the Greek indices $\alpha, \beta, \ldots$ label the two space directions, $x$ and $y$.
`OPP[i]` is the index of $-\mathbf c_i$, used for bounce-back.


### Step: The equilibrium distribution and its moments

Collisions push the populations towards a local equilibrium, a second-order expansion of the Maxwell
distribution in the velocity:

$$f_i^{\mathrm{eq}} = w_i\,\rho\left(1 + \frac{\mathbf c_i\!\cdot\!\mathbf u}{c_s^2} + \frac{(\mathbf c_i\!\cdot\!\mathbf u)^2}{2c_s^4}
- \frac{\mathbf u\!\cdot\!\mathbf u}{2c_s^2}\right).$$

At $c_s^2 = 1/3$ the coefficients $1/c_s^2$, $1/(2c_s^4)$ and $1/(2c_s^2)$ are $3$, $9/2$ and $3/2$: this is the same
equilibrium as Theory §3, written with $c_s$ kept symbolic.

Its zeroth and first moments return the density and momentum it was built from. Its second moment is the
inviscid momentum flux $p\,\delta_{\alpha\beta} + \rho u_\alpha u_\beta$ with pressure $p = \rho c_s^2$. The
lattice gas is therefore an ideal gas with sound speed $c_s$. Keeping $|\mathbf u| \ll c_s \approx 0.58$
(low Mach number) is what makes it behave as an incompressible liquid.


### Step: Building a random bed of disks

Particles are placed by **random sequential addition**:
1. Draw a diameter and a centre.
2. Keep the disk if it clears every other disk by at least the minimum gap; otherwise discard it.
3. Stop when the solid area reaches $(1-\varepsilon)$ of the domain.

The domain is periodic in both directions, so a disk leaving at one edge re-enters at the opposite one.

`rasterize` marks a cell solid if its centre lies inside a disk. The achieved porosity therefore differs
slightly from the target. The random numbers come from the same 32-bit generator as the page, so a given seed
and domain size give the same bed in numpy, in the browser and in the notebook, at any resolution.

The **specific surface** $a_s$ (solid perimeter / solid area — the 2D form of the particle surface per particle
volume of Theory §2) enters the Kozeny–Carman model.
It is $4/d$ for equal disks, compared with $6/d$ for spheres.


### Step: Streaming with halfway bounce-back

In the **streaming** step every population moves one cell along its velocity. We use the *pull* form: the
population arriving at $\mathbf x$ along $\mathbf c_i$ is the one that left $\mathbf x - \mathbf c_i$ one step
earlier. The GPU uses the same form, because then every cell only *reads* from its neighbours and *writes*
its own memory, so cells never conflict.

If $\mathbf x - \mathbf c_i$ is a solid cell, nothing can come from there. Instead the population that
left $\mathbf x$ towards the wall (direction $\bar\imath$, opposite to $i$) is reflected straight back:

$$f_i(\mathbf x, t+1) = f^{*}_{\bar\imath}(\mathbf x, t).$$

This is **halfway bounce-back**: the reflection takes one full step, so the no-slip wall effectively sits
halfway between the fluid and solid nodes. Streaming only moves populations around, so the fluid's mass is
conserved exactly, as the check below shows.


### Step: Collision: two relaxation times and a body force

The **collision** relaxes the populations towards equilibrium. In the simplest (BGK) model all relax at
one rate $\omega = 1/\tau$. The two-relaxation-time (**TRT**) model splits each pair of opposite populations
into a symmetric and an antisymmetric part, $f_i^\pm = (f_i \pm f_{\bar\imath})/2$, and relaxes them
at separate rates:

$$f_i^* = f_i - \omega^+\,(f_i^+ - f_i^{\mathrm{eq}+}) - \omega^-\,(f_i^- - f_i^{\mathrm{eq}-})
 + \left(1-\tfrac{\omega^+}{2}\right)S_i^+ + \left(1-\tfrac{\omega^-}{2}\right)S_i^-.$$

- $\omega^+ = 1/\tau$ sets the viscosity.
- $\omega^-$ follows from the "magic" combination $\Lambda = (1/\omega^+-\frac12)(1/\omega^--\frac12)$. At fixed $\Lambda$
  the steady flow does not depend on $\nu$. $\Lambda = 3/16$ also puts the bounce-back wall exactly halfway
  between nodes (Theory §5).

The flow is driven by a uniform **body force** $g$ per unit volume. It plays the role of the pressure
gradient $-\mathrm dp/\mathrm dx$, so the domain can be periodic in $x$. Guo's scheme adds it through the
source $S_i = w_i[3(\mathbf c_i-\mathbf u) + 9(\mathbf c_i\cdot\mathbf u)\mathbf c_i]\cdot\mathbf F$ and through
the velocity $\mathbf u = (\sum_i f_i\mathbf c_i + \mathbf F/2)/\rho$. The source splits like the populations,
$S_i^\pm = (S_i \pm S_{\bar\imath})/2$, which Guo's form evaluates in closed form:
$S_i^+ = w_i[9(\mathbf c_i\cdot\mathbf u)(\mathbf c_i\cdot\mathbf F) - 3\,\mathbf u\cdot\mathbf F]$ and
$S_i^- = 3\,w_i\,\mathbf c_i\cdot\mathbf F$.

Check: a collision conserves mass exactly and changes the momentum by exactly $\mathbf F$ per step.


### Step: Validation: plane Poiseuille flow, BGK vs TRT

Before trusting the solver with a packed bed, test it where the answer is known. A channel bounded by two
walls (rows 0 and $n_y-1$) and driven by $g$ has the parabolic profile

$$u(y) = \frac{g}{2\nu}\,(y - y_0)(y_1 - y),$$

with the no-slip planes $y_0$, $y_1$ halfway between the wall nodes and the first fluid nodes.

- **TRT** with $\Lambda = 3/16$ reproduces the parabola to within the convergence of the run, for every $\tau$.
- With **BGK** the wall drifts: the error grows like $(\tau - \frac12)^2$, so the flow rate, and later the
  permeability, depend on the viscosity. That is unphysical.


### Step: Flow through the bed

Now the real geometry. Starting from rest, the body force accelerates the fluid until wall friction on the
particles balances it. The flow spreads from the pores in about one viscous time $d^2/\nu$.

We track the **permeability** through Darcy's law, with the body force in the role of the pressure gradient:

$$U_s = \frac{k}{\mu}\,g\quad\Longrightarrow\quad k = \frac{\nu\,U_s}{g},$$

where $U_s$ is the **superficial** velocity: the mean of $u_x$ over the whole domain, solid included. The two forms
agree because the lattice density is 1 (step 1), so $\nu = \mu/\rho$ with $\rho = 1$. When $k$
stops changing, the flow is steady.

The velocity map shows **channeling**: most of the flow goes through a few connected wide pores, while the
fluid in narrow throats and behind particles barely moves.


### Step: Comparing with Kozeny–Carman, and checking the solver on an ordered array

**Kozeny–Carman** treats the pore space as a bundle of tortuous capillaries with hydraulic radius
$r_h = \varepsilon/(a_s(1-\varepsilon))$. The result is

$$k = \frac{\varepsilon^3}{K\,a_s^2\,(1-\varepsilon)^2}.$$

For spheres ($a_s = 6/d$) and $K = 150/36 \approx 4.2$ this is exactly the viscous term of Ergun's equation.
A 2D bed of disks is more tortuous than a 3D packing, because the fluid cannot go *around* a particle in the
third dimension. Its Kozeny constant is therefore larger, so we measure it.

To check the solver independently, we also compute a **square array of cylinders**. For this geometry,
accurate results exist: Sangani & Acrivos for dilute arrays, and Gebart's lubrication model (good to about 10 %) for dense ones.


### Step: A tracer pulse

To measure the **residence-time distribution** (RTD), a short pulse of tracer is released at the inlet
($x = 0$). The tracer obeys the advection–diffusion equation

$$\frac{\partial c}{\partial t} + \mathbf u\cdot\nabla c = D_m\nabla^2 c,$$

which is solved with a second, five-velocity lattice (D2Q5) on the same grid. The tracer does not enter the
particles, which are bounce-back walls for it too.

Two **detectors** record the flow-weighted (cup-mixing) concentration $\bar c = \sum u_x c / \sum u_x$ across
the columns at $x = 2d$ and $x = L_x - 2d$.

Creeping flow is linear in the driving force. The converged field is therefore simply rescaled to the chosen
interstitial velocity, and only the tracer is advanced. The molecular Péclet number is
$Pe_m = u\,d/D_m$, with $u$ the interstitial velocity.


### Step: RTD analysis: moments, dispersion and tanks in series

Normalising a detector signal gives the RTD, $E(t) = c(t)/\int c\,\mathrm dt$. Its mean $\bar t$ and variance
$\sigma^2$ are what models are fitted to.

- **Long tails** come from fluid trapped behind particles. The variance is very sensitive to them, so the
  tail is extrapolated as an exponential beyond the last sample.
- **Pulse correction:** a square pulse of width $t_p$ adds $t_p/2$ to the mean and $t_p^2/12$ to the variance.

Between two planes inside the bed, the **axial dispersion model** gives

$$\frac{\Delta\sigma^2}{\Delta\bar t^{\,2}} = \frac{2}{Pe},\qquad Pe = \frac{u\,\Delta\ell}{D_L},$$

where $\Delta\ell$ is the separation of the two detector planes (not the lattice spacing $\Delta x$ of step 1),
independent of what happens at the inlet and outlet. The **tanks-in-series** model with
$N = \Delta\bar t^{\,2}/\Delta\sigma^2$ has the same variance. The plot compares the measured
$E(\theta)$ at the second detector with both models, in dimensionless time $\theta = t/\bar t$.


### Step: Back to physical units

Dimensionless results carry over to a real bed by matching the groups. Take particles of diameter $d_p$ and a
liquid of kinematic viscosity $\nu$ (water: $10^{-6}$ m²/s):
- **Permeability.** $k = (k/d^2)\,d_p^2$.
- **Pressure gradient.** The pressure gradient for a superficial velocity $U$ is $\mu U/k$ while flow is creeping.
- **Time.** One lattice step corresponds to $\Delta t = \nu_{\text{lattice}}\,\Delta x^2/\nu$.
  The "viscous" matching is exact for creeping flow, where only $Re$ and $Pe$ matter, not the absolute speed.

At higher Reynolds numbers inertia adds Ergun's quadratic (Burke–Plummer) term, $1.75\,\rho U^2(1-\varepsilon)/(\varepsilon^3 d)$
for spheres. The App tab's *Permeability* view sweeps $Re$ on the GPU to show that departure from Darcy's law.

The calculation is now complete in Python. The panels that follow leave the calculation itself: the *WebGPU* panel
shows the same algorithm as GPU kernels, *GPU vs Python* checks the two implementations against each other, and
*Performance* measures their speed.


## WebGPU panel — guide
## WGSL for Python readers

The GPU code is written in **WGSL**, the WebGPU Shading Language. It looks like a cross between Rust and C. This guide
maps `lbm.wgsl` onto the numpy code in `lbm.py`, which has the same structure and function names.

### One thread per cell instead of one array operation

numpy works on whole arrays: `np.roll(f[i], shift)` moves every population at once. A GPU **kernel** does the opposite.
It is a function written for *one* cell, and the GPU runs it for all cells in parallel, thousands at a time:

```wgsl
@compute @workgroup_size(128)
fn flow_step(@builtin(global_invocation_id) gid: vec3<u32>) {
  let idx = gid.x;                 // which cell am I?
  if (idx >= P.n) { return; }      // the last workgroup may overhang the grid
  let x = i32(idx % P.nx);
  let y = i32(idx / P.nx);
  ...
}
```

- `@compute` marks a compute kernel.
- `@workgroup_size(128)` says that threads come in groups of 128. They are scheduled together and could share fast memory.
- JavaScript launches the kernel with `dispatchWorkgroups(ceil(n / 128))`, which runs one thread per cell.
- `gid` is the thread's global index, the GPU equivalent of a loop counter.
- `P` is the parameter struct — grid size, relaxation rates, body force — passed to every kernel in a uniform
  buffer. The *Uniforms* section below defines it; until then, read `P.n` as "the number of cells" and `P.nx` as
  "the number of cells in $x$".
- Workgroup size is chosen per kernel: `flow_step` uses 128. A reduction kernel near the end of this guide
  uses 256, for its own reasons.

### Streaming: `np.roll` becomes a neighbour read

numpy:

```python
src = np.roll(fpost[i], (C[i, 1], C[i, 0]), axis=(0, 1))
from_solid = np.roll(solid, (C[i, 1], C[i, 0]), axis=(0, 1))
f[i] = np.where(from_solid, fpost[OPP[i]], src)
```

WGSL, for one cell:

```wgsl
let sx = (x - CX[i] + nx) % nx;          // upwind neighbour, periodic
let sy = (y - CY[i] + ny) % ny;
let s = u32(sy * nx + sx);
if (solid[s] != 0u) { f[i] = fin[OPP[i] * n + idx]; } else { f[i] = fin[i * n + s]; }
```

This is the **pull** form: every cell *reads* from its neighbours and *writes* only its own memory. If cells pushed their
populations to neighbours instead, two threads could write the same address. Pulling makes the threads independent,
which is all a GPU asks for.

### Buffers: flat arrays, structure of arrays

There are no 3D arrays in WGSL. Each field is a flat `array<f32>` in a GPU **storage buffer**, and population `i` of cell
`idx` lives at `f[i * n + idx]`. In numpy terms that is `f.reshape(9, n)`, the same `[direction, cell]` order as `lbm.py`.
Adjacent threads (adjacent cells) then read adjacent addresses, which the memory system can serve in one transaction.

```wgsl
@group(0) @binding(1) var<storage, read> fin: array<f32>;          // post-collision, step t
@group(0) @binding(2) var<storage, read_write> fout: array<f32>;   // post-collision, step t+1
```

`fin` and `fout` swap roles every step ("ping-pong"). JavaScript keeps two **bind groups**, one per direction, and
alternates between them. The `@group/@binding` numbers tie each variable to a buffer that JavaScript attaches.

### Types are explicit

- `f32` is a 32-bit float (numpy `float32`), `i32` and `u32` are 32-bit signed and unsigned integers, and `vec4<f32>`
  is four floats.
- There are no implicit conversions, so mixing integers and floats needs `f32(CX[i])`.
- `let` is an immutable value; `var` is a mutable variable.
- Fixed-size arrays such as `var f: array<f32, 9>` live in registers, like nine scalar variables.

The GPU computes in float32, numpy in float64. So that 32 bits are enough, the flow populations are stored as
deviations from rest, $h_i = f_i - w_i$ (Theory §5). The *GPU vs Python* tab measures the difference.

### Uniforms: the parameters

Scalars that are the same for every cell (grid size, relaxation rates, body force, pulse window) are packed into one
small **uniform** buffer, a struct:

```wgsl
struct Params { nx: u32, ny: u32, n: u32, pulse_t0: u32, ...
                wp: f32, wm: f32, gx: f32, gy: f32, ... };
@group(0) @binding(0) var<uniform> P: Params;
```

JavaScript writes those 64 bytes with `queue.writeBuffer` whenever a sidebar value changes.

### Reductions: summing on the GPU

Darcy's law needs $U_s$, the sum of $u_x$ over all cells. Reading half a million floats back to JavaScript every frame
would be slow, so the `reduce` kernel sums them on the GPU.
**Workgroup memory** is a small memory shared by the threads of one workgroup, much faster than the main buffers.
A **barrier** is a point where every thread in the group waits until all have arrived, so no thread reads a value
that another thread has not yet written. With those two ideas, the reduction is:

1. Each workgroup of 256 threads loads 256 cells into workgroup memory (`var<workgroup> sh`).
2. The group halves the problem eight times, with a `workgroupBarrier()` between steps so that every thread sees the others' writes.
3. Thread 0 writes the group's partial sum.

Only these few thousand partial sums are copied back and added up in JavaScript. A `detect` kernel similarly sums
$u_x c$ and $u_x$ down the three detector columns.

### Recording many steps at once

JavaScript does not call the GPU once per kernel. It records a **command buffer**: for each step, `flow_step`, then
`tracer_step`, then a one-thread `tick` that advances the step counter used for the inlet pulse. The page records dozens
to hundreds of steps per frame and submits them in one go. WebGPU guarantees that each dispatch sees the previous one's
writes, so the steps run in order without any synchronisation code.

### Drawing without copying

The canvas is drawn by a **fragment shader** (`render.wgsl`), a function that runs once per pixel. With one pixel per
cell, it reads the velocity buffer that the compute kernels just wrote and maps it through a colour map. The data never
leaves the GPU.

Kernel by kernel, the guide has mapped the shader onto the Python. *Why the GPU is fast here*, the next sub-tab, takes
the same kernels and counts what they cost: the bytes moved per cell and step, and the memory bandwidth that sets the
speed of every implementation of this algorithm.


## WebGPU panel — why the GPU is fast
## Why the GPU is fast here

The companion page on [packed-bed hot spots](https://chetools.github.io/claude/packed-bed-runaway/) argued that a GPU would
*not* help with its problem, a stiff 1D/2D reactor model integrated along the bed. This page is the opposite case. Here is why.

### 1. The work is enormous and uniform

A 480 × 192 grid has 92,000 cells. Each step updates every cell's 9 flow and 5 tracer populations, and a pulse needs
tens of thousands of steps to cross the bed. That is $10^9$–$10^{10}$ cell updates for one RTD, all doing **exactly the
same arithmetic** on different data. GPUs are built for this: thousands of simple cores, each running the same
instruction on its own cell (SIMT, single instruction multiple threads).

The reactor model is the opposite. It has about 60 unknowns per axial step and a long chain of steps, each depending on the
previous one. There is nothing to spread over thousands of cores, and each step needs a small linear solve.

### 2. Every update is local

A cell's update needs only its own populations and those of its eight neighbours from the previous step. There are no
global linear systems. An incompressible Navier–Stokes solver, by contrast, must solve a Poisson equation for the
pressure every step, a global operation that needs many sweeps across the grid. In LBM the pressure is just $\rho c_s^2$,
known locally. With pull streaming and two buffers, threads never write to the same memory, so no locks or atomics are needed.

### 3. LBM is limited by memory bandwidth, and GPUs have plenty

Per cell and step the flow kernel reads 9 populations and writes 9 (72 bytes). It also checks the 9 neighbours' solid
flags and stores the velocity. With the tracer, the total is roughly **200 bytes moved for a few hundred flops**.
A modern processor can do far more arithmetic than that per byte it fetches, so the speed is set by memory bandwidth:

$$
\text{MLUPS}_{\max} \approx \frac{\text{bandwidth}}{\text{bytes per cell update}} .
$$

| Hardware | memory bandwidth | ceiling at ~200 B/update |
|---|---|---|
| One CPU core (one stream of loads) | ~10–20 GB/s | ~50–100 MLUPS |
| Laptop integrated GPU (shared DDR/LPDDR) | ~50–100 GB/s | ~250–500 MLUPS |
| Desktop GPU (GDDR6/6X) | 400–1000 GB/s | ~2000–5000 MLUPS |
| Data-centre GPU (HBM) | 2000–3000 GB/s | ~10,000+ MLUPS |

The table gives ceilings set by bandwidth alone. The *Performance* tab measures your machine and converts the result
into an effective bandwidth; measured values fall below the ceilings, as the typical figures in that panel show.

### 4. The data stays on the GPU

The populations occupy around 60 bytes per cell of storage (about 30 MB for half a million cells) — storage, not the
per-step traffic of §3 — and live in GPU memory for the whole session. Each frame, JavaScript only records "do N steps" and "draw". The image is coloured on the GPU straight from the
simulation buffers, and only a few kilobytes of reduced statistics come back, about ten times a second. Copying the full
field to JavaScript every frame would cost more than the computation itself.

### 5. What the CPU and numpy versions pay for

- **JavaScript (one core)** runs the same loops as the shader, one cell after another. It is compiled by the browser's
  JIT and is respectable, but it is one core against thousands.
- **numpy** moves each array operation into compiled C, but every step loops over the nine directions and makes dozens of separate passes over
  the arrays (`np.roll`, `np.where`, the equilibrium, …). Each pass writes a full-size temporary array to memory and reads it back, so the
  memory traffic is many times that of the fused GPU kernel. In the browser it also runs as single-threaded WebAssembly.
  numpy is the right tool for *explaining* the algorithm, and the wrong one for running it fast.

### 6. Where a GPU would still struggle

- **Sequential problems**: stiff ODEs integrated step by step, small dense linear solves, or anything where step $n+1$
  needs all of step $n$ before it can start (the packed-bed reactor page).
- **Tiny problems**: launching a kernel costs a few microseconds. A 30-cell grid cannot fill a GPU.
- **Double precision**: consumer GPUs run float64 at 1/32–1/64 of their float32 speed, and WebGPU has no `f64` at all.
  LBM works in float32 if the populations are stored as deviations from rest, as here.

The two sub-tabs that follow hold the shader and driver sources themselves, so the mapping and the cost argument can
be checked against the code that runs. Beyond this panel, the *GPU vs Python* panel puts the agreement of the two
implementations to a direct test, and the *Performance* panel measures the bandwidth argument on this machine.
