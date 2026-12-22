---
title: "Chapter 2, new structure (v0.4 draft outline)"
---

# 2. Foundations of Computational Wind Engineering

Structure after the Concordia course "Modelling turbulent flows": Lesson 1 (Section 2.1), Lessons 2 to 6 in brief (Section 2.2), Lecture 7 on LES in full (Section 2.3). The numerical part of the old chapter (numerics, schemes, boundary conditions, OpenFOAM) follows unchanged as Sections 2.4 to 2.7. The old Chapter 2 figures (Figs. 13 to 25, v1) are archived in the bench and can return later.

New figures are numbered N1, N2, ... until the order is fixed. Every figure is recreated in Python from the cited source.

## 2.1 Turbulence (Lesson 1)

### 2.1.1 Definition of turbulence

-   Definition of turbulence after Hinze (1975): an irregular condition of flow in which the various quantities show a random variation with time and space coordinates, so that statistically distinct average values can be discerned.
-   Definition after Cebeci and Smith (1974), with the emphasis on the boundary layer.
-   Examples of turbulent flows in nature and engineering, ending with the wind in the atmospheric boundary layer (link to Chapter 1).
-   **Figure N1**, after Corrsin and Kistler (1954), NACA Report 1244: the sharp and highly contorted boundary between turbulent and non-turbulent fluid (intermittency at the edge of a wake or jet).

### 2.1.2 Properties of turbulent flows

-   Random (irregular) nature, so a statistical description is needed.
-   Rapid mixing (diffusivity): momentum, heat and mass are transported much faster than by molecular diffusion.
-   Occurrence at high Reynolds numbers: turbulence starts as an instability of laminar flow.
-   Rotational flow with high levels of fluctuating vorticity; vortex stretching is three-dimensional.
-   Dissipative nature: viscous shear stresses convert kinetic energy into internal energy, so turbulence decays without a supply of energy.
-   Continuum phenomenon: the smallest scales are far larger than the molecular scales.
-   **Figure N2**, after Reynolds (1974), Fig. 1.3: flow past a circular cylinder at increasing Reynolds number (creeping flow, attached vortex pair, laminar vortex street, turbulent wake, drag crisis).

### 2.1.3 Key elements of turbulence simulation

-   (a) Mesh generation, (b) algorithmic developments, (c) the turbulence model.
-   Comments on the scientific progress behind each element: computing power, numerical methods and the physics of turbulence advanced together.
-   **Figure N3** (proposed): the three elements as a diagram, each with its milestones (for example Smagorinsky 1963, Deardorff 1970, Patankar and Spalding 1972, Moin and Kim 1982).

### 2.1.4 Levels of complexity

-   The parameters of interest differ between applications, and they set the level of complexity of the model.
-   Environmental applications (pedestrian wind, ventilation, dispersion) need mainly mean values, so RANS is often enough.
-   Structural applications need fluctuations and peaks of pressure, so they need the unsteady, resolved turbulence of LES.
-   **Figure N4** (proposed): table-like figure, application against the quantity of interest (mean velocity, turbulence intensity, rms and peak pressure) and the lowest adequate approach (RANS, URANS, LES).

### 2.1.5 Kolmogorov scales and the energy cascade

-   The hypotheses of Kolmogorov (1941): local isotropy, first and second similarity hypotheses.
-   Definitions of the dissipation rate $\varepsilon$ and kinematic viscosity $\nu$, and of the Kolmogorov scales $\eta = (\nu^3/\varepsilon)^{1/4}$, $u_\eta = (\nu\varepsilon)^{1/4}$, $\tau_\eta = (\nu/\varepsilon)^{1/2}$; ratio $L/\eta \sim Re^{3/4}$.
-   Turbulence length scales: integral scale $L$, Taylor microscale $\lambda$, Kolmogorov scale $\eta$, with values for the ABL and for a 1:400 wind tunnel model.
-   The energy cascade (Richardson 1922, Kolmogorov 1941).
-   **Figure N5**: theoretical $E(k)$ against $k$, log axes, with three ranges: energy-containing range (advection and pressure gradient), inertial subrange with the $k^{-5/3}$ slope (advection), viscous range (diffusion).
-   **Figure N6** (to confirm): figures from the original work of Kolmogorov. Kolmogorov (1941) has no figures; which book do you mean (Frisch 1995, "the legacy of A. N. Kolmogorov"?)

## 2.2 Law of the wall, closure problem and RANS (Lessons 2 to 6, brief)

### 2.2.1 Law of the wall

-   Viscous sublayer $u^+ = y^+$, buffer layer, log law $u^+ = \frac{1}{\kappa}\ln y^+ + B$; rough-wall form with $z_0$ used for the ABL (link to Chapter 1 and to wall functions in Section 2.6).
-   **Figure N7**: $u^+$ against $y^+$ with the three layers (Spalding 1961 composite curve).

### 2.2.2 Reynolds averaging and the closure problem

-   Reynolds decomposition, averaged continuity and momentum equations.
-   The Reynolds stresses are new unknowns: more unknowns than equations. This is the closure problem and the need for turbulence models.

### 2.2.3 RANS equations and the eddy viscosity

-   Final RANS equations, Boussinesq hypothesis, $\nu_t$.

### 2.2.4 One and two equation models (examples)

-   One equation: Spalart and Allmaras (1992).
-   Two equation: standard $k$-$\varepsilon$ (Launder and Spalding 1974), $k$-$\omega$ SST (Menter 1994), with their transport equations; one paragraph on the stagnation-point anomaly for buildings.
-   Applications of the models (Lectures 3 to 6) are not repeated here.

## 2.3 Large Eddy Simulation (Lecture 7)

### 2.3.1 Basic idea

-   LES resolves the large, energy-containing eddies and models the small ones.

### 2.3.2 Assumptions

-   (a) The large scales are directly affected by the boundaries and carry most of the Reynolds stresses.
-   (b) The small scales are weaker, contribute little to the Reynolds stresses and are closer to universal, so they are easier to model.

### 2.3.3 Advantages of LES compared to DNS and RANS

-   Cost against DNS, information against RANS (unsteady, peaks, spectra).
-   **Figure 13**, redrawn exactly as Sagaut (2006), Figs. 1.1 to 1.3: decomposition of the energy spectrum, total = resolved + modelled, for (a) RANS, (b) URANS, (c) LES. DONE (v2).

![Figure 13. Decomposition of the energy spectrum of the solution, total = resolved + modelled, for (a) RANS, (b) URANS when a predominant frequency exists and (c) LES with cut-off wavenumber $k_c$ (symbolic representation). Redrawn after Sagaut (2006), Figs. 1.1 to 1.3.](/scratch/potsis/potsis-lab/benchmarks/book/figures/png/fig13_spectrum_decomposition_v2.png){width=6.5in}

### 2.3.4 Filtered equations

-   Filtered continuity and momentum equations; the filtered non-linear term $\overline{u_i u_j}$.

### 2.3.5 The filter

-   Definition of the filter as a convolution, $\bar{u}(x) = \int G(x - \xi)\, u(\xi)\, d\xi$, and its properties.
-   Box (top-hat), Gaussian and sharp spectral filters, with their equations.
-   **Figure N8**: the three filter kernels in physical space and their transfer functions in spectral space (after Sagaut 2006, Ch. 2).

### 2.3.6 Unknown stresses

-   Leonard decomposition (Leonard 1974): $\tau_{ij} = L_{ij} + C_{ij} + R_{ij}$, Leonard stresses, cross-term stresses and subgrid-scale (Reynolds) stresses, each in equations with its physical meaning.

### 2.3.7 Model equations

-   Final form of the equations solved.
-   Smagorinsky (1963) model, $\nu_{sgs} = (C_s \Delta)^2 |\bar{S}|$, with the definition of the resolved strain rate $\bar{S}_{ij}$.
-   WALE model (Nicoud and Ducros 1999) equations.

### 2.3.8 Horizontal and vertical viscosity: three-dimensional problems in LES

-   Anisotropic grids and the definition of $\Delta$ (Deardorff 1970; Scotti et al. 1993).
-   Different horizontal and vertical eddy viscosity in atmospheric LES. (To confirm: is this what you meant?)

### 2.3.9 Grids and the fundamental works

-   Grid requirements for DNS, wall-resolved LES and wall-modelled LES.
-   Fundamental works: Moin and Kim (1982), first LES of channel flow; Choi and Moin (2012), grid-point requirements.
-   **Figure N9**: number of grid points against Reynolds number for DNS ($Re^{37/14}$), wall-resolved LES ($Re^{13/7}$) and wall-modelled LES ($Re$), after Choi and Moin (2012).

## 2.4 Numerical methods (old 2.1.2, unchanged; old Figs. 14, 15)

## 2.5 Spatial and temporal discretization schemes (old 2.3; old Figs. 19, 20)

## 2.6 Boundary conditions (old 2.4; old Figs. 21, 22)

## 2.7 Practical OpenFOAM setups (old 2.5; old Figs. 23 to 25)

Archived, may return: old Fig. 16 (stagnation anomaly, could go to 2.2.4), old Fig. 17 (RANS vs LES vs experiment, could go to 2.3.3), old Fig. 18 (SGS concept, replaced by Fig. 13 v2).
