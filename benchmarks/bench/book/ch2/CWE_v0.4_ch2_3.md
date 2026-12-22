---
title: "Chapter 2, Section 2.3 Large Eddy Simulation (v0.4 draft text)"
---

## 2.3 Large Eddy Simulation

The Kolmogorov scales of Section 2.1.5 showed that a direct numerical simulation (DNS) of the wind around a building at full scale would need of the order of $10^{16}$ grid points, far beyond any computer available today. On the other hand, the Reynolds-averaged Navier-Stokes (RANS) models of Section 2.2 give only the mean flow, while the design of the structure and of its cladding needs the fluctuations and the peaks. Large Eddy Simulation (LES) lies between these two approaches. This Section follows the structure of Lecture 7 of the course "Modelling turbulent flows" at Concordia University. The basic idea and the assumptions of LES are presented in Sections 2.3.1 and 2.3.2, its advantages in Section 2.3.3, the filtered equations and the filter in Sections 2.3.4 and 2.3.5, the unknown stresses and the models in Sections 2.3.6 and 2.3.7, the anisotropic filters and viscosities of three-dimensional problems in Section 2.3.8, and the grid requirements in Section 2.3.9.

### 2.3.1 Basic idea

In LES, the large, energy-containing eddies are computed directly, and only the effect of the small eddies on the large ones is modelled. The separation of the scales is made by a low-pass filter in space: the eddies larger than the filter width $\Delta$ are resolved on the grid, and the eddies smaller than $\Delta$, the so-called subgrid scales (SGS), are represented by a subgrid-scale model. In practice, $\Delta$ is related to the size of the grid cell, so the grid defines which part of the turbulence is computed and which part is modelled.

The idea goes back to the meteorologists. Smagorinsky (1963) proposed the first subgrid-scale model for simulations of the general circulation of the atmosphere, and Deardorff (1970) made the first LES of an engineering flow, the turbulent channel flow at large Reynolds numbers. Since then, LES has become the main tool for the simulation of unsteady separated flows, such as the flow around buildings.

### 2.3.2 Assumptions

LES is based on two assumptions about the nature of turbulent eddies:

(a) The large scales are directly affected by the boundaries and by the mean flow, and they carry most of the energy and of the Reynolds stresses. Their shape depends on the geometry of each problem, for example the building, the street canyon or the terrain, so they cannot be described by a universal model and have to be computed.

(b) The small scales are weaker, contribute little to the Reynolds stresses and depend mainly on the energy they receive from the cascade (Section 2.1.5). Thus, they are closer to isotropic and universal, and they are easier to model than the large scales.

The second assumption is valid when the filter width lies in the inertial subrange of Fig. N5, far from both the energy-containing range and the viscous range. Near a wall, the energy-containing eddies become small and scale with the distance from the wall, so this condition is difficult to satisfy. This point controls the cost of LES and is discussed in Section 2.3.9.

### 2.3.3 Advantages of LES compared to DNS and RANS

Compared to DNS, the cost of LES is much lower, since the grid has to resolve the large eddies only, and not the Kolmogorov scale $\eta$. The number of grid points of a DNS increases as $Re^{9/4}$ (Section 2.1.5), while the number of points of an LES of the outer part of a boundary layer increases much more slowly with the Reynolds number (Section 2.3.9).

Compared to RANS, LES provides much more information. The solution is unsteady and three-dimensional, so the time histories of velocity and pressure are available at every point. Thus, the std, the peak values, the spectra and the correlations of the pressures on a building can be computed, which is not possible with RANS. Also, the large eddies, which depend on the geometry, are computed rather than modelled, so LES is less sensitive to the modelling assumptions. For example, the overestimation of the turbulent kinetic energy at the stagnation point of a building by the standard $k$-$\varepsilon$ model does not appear in LES.

The difference between the three approaches is shown in Fig. 13 with the decomposition of the energy spectrum of the solution. In RANS (Fig. 13a), the whole spectrum is modelled and only the mean value is computed. In unsteady RANS (URANS, Fig. 13b), only a predominant frequency, for example the vortex shedding of a bluff body, is resolved, and the rest of the spectrum is modelled. In LES (Fig. 13c), all the scales with wavenumbers below the cut-off wavenumber $k_c = \pi/\Delta$ are resolved, and only the scales above $k_c$ are modelled. The price of this information is the computational cost: an LES needs fine grids, small time steps and long simulated times in order to converge the statistics of the fluctuations.

![Figure 13. Decomposition of the energy spectrum of the solution, total = resolved + modelled, for (a) RANS, (b) URANS when a predominant frequency exists and (c) LES with cut-off wavenumber $k_c$ (symbolic representation). Redrawn after Sagaut (2006), Figs. 1.1 to 1.3.](/scratch/potsis/potsis-lab/benchmarks/book/figures/png/fig13_spectrum_decomposition_v2.png){width=6.5in}

### 2.3.4 Filtered equations

Every flow variable $\phi$ is decomposed into a resolved (filtered) part $\bar{\phi}$ and a subgrid part $\phi'$:

$$\phi = \bar{\phi} + \phi'.$$

The decomposition looks similar to the Reynolds decomposition of RANS, but $\bar{\phi}$ is a field that varies in space and time, and not a mean value. The filter is defined in Section 2.3.5. Applying the filter to the continuity and momentum equations of an incompressible flow, and assuming that the filter commutes with the derivatives in space and time, gives the filtered Navier-Stokes equations:

$$\frac{\partial \bar{u}_i}{\partial x_i} = 0,$$

$$\frac{\partial \bar{u}_i}{\partial t} + \frac{\partial \overline{u_i u_j}}{\partial x_j} = -\frac{1}{\rho}\frac{\partial \bar{p}}{\partial x_i} + \nu \frac{\partial^2 \bar{u}_i}{\partial x_j \partial x_j}.$$

The filtered non-linear term $\overline{u_i u_j}$ cannot be computed from the resolved field, since $\overline{u_i u_j} \neq \bar{u}_i \bar{u}_j$. Thus, it is written as the product of the resolved velocities plus a remainder:

$$\frac{\partial \bar{u}_i}{\partial t} + \frac{\partial (\bar{u}_i \bar{u}_j)}{\partial x_j} = -\frac{1}{\rho}\frac{\partial \bar{p}}{\partial x_i} + \nu \frac{\partial^2 \bar{u}_i}{\partial x_j \partial x_j} - \frac{\partial \tau_{ij}}{\partial x_j},$$

$$\tau_{ij} = \overline{u_i u_j} - \bar{u}_i \bar{u}_j,$$

where $\tau_{ij}$ is the subgrid-scale stress tensor. The filtered equations have the same form as the Navier-Stokes equations, with the additional term $\partial \tau_{ij}/\partial x_j$, which represents the effect of the small scales on the large scales. This is the closure problem of LES, the counterpart of the closure problem of RANS in Section 2.2. The commutation of the filter with the derivatives is exact for a filter of constant width. On a grid with variable cell size the filter width varies in space, and a commutation error appears, which is normally neglected or assumed to be small compared to the subgrid term.

### 2.3.5 The filter

The filter is defined as a convolution of the variable with a filter kernel $G$ of width $\Delta$ (Leonard 1974):

$$\bar{\phi}(\mathbf{x}, t) = \int G(\mathbf{x} - \boldsymbol{\xi}, \Delta)\, \phi(\boldsymbol{\xi}, t)\, d\boldsymbol{\xi}.$$

In spectral space, the convolution becomes a product, $\hat{\bar{\phi}}(k) = \hat{G}(k)\,\hat{\phi}(k)$, where $\hat{G}$ is the transfer function of the filter. The filter has three basic properties (Sagaut 2006): it conserves constants, $\int G\, d\boldsymbol{\xi} = 1$; it is linear, $\overline{\phi + \psi} = \bar{\phi} + \bar{\psi}$; and, for constant $\Delta$, it commutes with the derivatives. Unlike the Reynolds average, the filter is not idempotent in general: $\bar{\bar{\phi}} \neq \bar{\phi}$ and $\overline{\phi'} \neq 0$. This difference is the origin of the Leonard and cross stresses of Section 2.3.6.

Three classical filters are used in LES. In one dimension, they are defined as follows.

The box (top-hat) filter is the average over a cell of width $\Delta$:

$$G(x) = \begin{cases} 1/\Delta & \text{if } |x| \leq \Delta/2 \\ 0 & \text{otherwise} \end{cases}, \qquad \hat{G}(k) = \frac{\sin(k\Delta/2)}{k\Delta/2}.$$

The Gaussian filter:

$$G(x) = \left(\frac{\gamma}{\pi \Delta^2}\right)^{1/2} \exp\left(-\frac{\gamma x^2}{\Delta^2}\right), \qquad \hat{G}(k) = \exp\left(-\frac{\Delta^2 k^2}{4\gamma}\right),$$

with $\gamma = 6$ in most applications.

The sharp spectral (cut-off) filter, which removes all the wavenumbers above $k_c = \pi/\Delta$:

$$G(x) = \frac{\sin(k_c x)}{k_c x}\,\frac{1}{\Delta}, \qquad \hat{G}(k) = \begin{cases} 1 & \text{if } |k| \leq k_c \\ 0 & \text{otherwise} \end{cases}.$$

Germano (1986a, 1986b) proposed a different family, the differential filters, in which the kernel is the Green's function of an inverse differential operator. The resolved field is the solution of a differential equation, rather than an integral. The elliptic (Helmholtz) filter is

$$\phi = \bar{\phi} - \Delta_G^2 \frac{\partial^2 \bar{\phi}}{\partial x_l \partial x_l},$$

with the kernel in three dimensions

$$G(\mathbf{x}) = \frac{1}{4\pi \Delta_G^2}\,\frac{\exp(-|\mathbf{x}|/\Delta_G)}{|\mathbf{x}|}, \qquad \hat{G}(k) = \frac{1}{1 + \Delta_G^2 k^2}.$$

Germano recommended an elliptic filter in space, for consistency with the elliptic character of the pressure in incompressible flow, and a parabolic or hyperbolic filter in time (Sagaut 2006). The differential form is useful in practice: a filter of this type can be applied on any grid by solving one Helmholtz equation, without computing a convolution integral. Also, it extends directly to anisotropic filter widths (Section 2.3.8).

The four kernels and their transfer functions are compared in Fig. N8, for the same filter width (equal second moment, $\Delta^2/12$, for the box, Gaussian and differential filters). The box and Gaussian filters are compact in physical space, and the sharp spectral filter is compact in spectral space. It is observed that the box filter has negative lobes in spectral space, the sharp spectral filter oscillates in physical space, and the differential filter decays slowly in spectral space, so it damps the small scales less than the Gaussian filter. In finite volume codes such as OpenFOAM, no explicit filter is applied: the grid and the numerical scheme act as an implicit box-like filter of width equal to the cell size.

![Figure N8. Filters of width $\Delta$: (a) kernels $G(x)$ in physical space and (b) transfer functions $\hat{G}(k)$ in spectral space, for the box (top-hat), Gaussian ($\gamma = 6$), sharp spectral and Germano (1986) differential (Helmholtz) filters. The box, Gaussian and differential filters have the same second moment $\Delta^2/12$ ($\Delta_G = \Delta/\sqrt{24}$). After Sagaut (2006), Section 2.1.](/scratch/potsis/potsis-lab/benchmarks/book/figures/png/figN8_filter_kernels_v1.png){width=6.5in}

### 2.3.6 Unknown stresses

Leonard (1974) substituted the decomposition $u_i = \bar{u}_i + u_i'$ into the filtered non-linear term $\overline{u_i u_j}$ and split the subgrid-scale stress into three parts:

$$\tau_{ij} = L_{ij} + C_{ij} + R_{ij},$$

$$L_{ij} = \overline{\bar{u}_i \bar{u}_j} - \bar{u}_i \bar{u}_j,$$

$$C_{ij} = \overline{\bar{u}_i u_j'} + \overline{u_i' \bar{u}_j},$$

$$R_{ij} = \overline{u_i' u_j'}.$$

The Leonard stresses $L_{ij}$ describe the interaction between resolved scales that produces subgrid scales. They depend only on the resolved field and can be computed explicitly if the filter is known. The cross-term stresses $C_{ij}$ describe the interaction between resolved and subgrid scales, which transfers energy in both directions across the cut-off. The subgrid-scale Reynolds stresses $R_{ij}$ describe the interaction between subgrid scales, and are the counterpart of the Reynolds stresses of RANS. For the sharp spectral filter, $\bar{\bar{u}}_i = \bar{u}_i$ and $\overline{u_i'} = 0$, so the decomposition takes a simpler form, but $L_{ij}$ and $C_{ij}$ do not vanish.

The Leonard and cross stresses are not Galilean invariant, i.e. they change when the frame of reference moves at constant velocity, although their sum is invariant. Germano (1986c) proposed a consistent decomposition with generalised central moments, $\tau(u_i, u_j) = \overline{u_i u_j} - \bar{u}_i \bar{u}_j$, in which each of the three terms is Galilean invariant. In practice, most subgrid models do not separate the three terms and model the whole $\tau_{ij}$ together.

### 2.3.7 Model equations

Most subgrid models used in wind engineering are eddy-viscosity models. Following the Boussinesq hypothesis of RANS, the deviatoric part of $\tau_{ij}$ is related to the resolved strain rate tensor $\bar{S}_{ij}$ through a subgrid-scale viscosity $\nu_{sgs}$:

$$\tau_{ij} - \frac{1}{3}\tau_{kk}\delta_{ij} = -2\nu_{sgs}\bar{S}_{ij}, \qquad \bar{S}_{ij} = \frac{1}{2}\left(\frac{\partial \bar{u}_i}{\partial x_j} + \frac{\partial \bar{u}_j}{\partial x_i}\right).$$

The isotropic part $\tau_{kk}/3$ is added to the pressure. Thus, the final form of the equations solved in LES is:

$$\frac{\partial \bar{u}_i}{\partial x_i} = 0,$$

$$\frac{\partial \bar{u}_i}{\partial t} + \frac{\partial (\bar{u}_i \bar{u}_j)}{\partial x_j} = -\frac{1}{\rho}\frac{\partial \bar{P}}{\partial x_i} + \frac{\partial}{\partial x_j}\left[(\nu + \nu_{sgs})\left(\frac{\partial \bar{u}_i}{\partial x_j} + \frac{\partial \bar{u}_j}{\partial x_i}\right)\right],$$

with $\bar{P} = \bar{p} + \rho\,\tau_{kk}/3$ the modified pressure. The subgrid model has only one task: to give $\nu_{sgs}$ from the resolved field.

**Smagorinsky model.** Smagorinsky (1963) assumed that the small scales are in equilibrium, so that the energy they receive from the large scales is dissipated at once. Dimensional analysis then gives

$$\nu_{sgs} = (C_s \Delta)^2 |\bar{S}|, \qquad |\bar{S}| = \sqrt{2\bar{S}_{ij}\bar{S}_{ij}},$$

where $C_s$ is the Smagorinsky constant and $C_s\Delta$ is the subgrid mixing length. For isotropic turbulence with a cut-off in the inertial subrange, $C_s \approx 0.18$ (Lilly 1967; Sagaut 2006), while values near 0.1 are used in shear flows, as in the channel flow of Deardorff (1970). The model is simple and robust, but it has two known problems. First, $\nu_{sgs}$ is not zero near a wall, where the turbulence should vanish, so a damping function, for example the van Driest function $1 - \exp(-z^+/A^+)$ with $A^+ = 25$, has to be applied. Second, $\nu_{sgs}$ is positive wherever the flow is strained, even in laminar regions, so the model is too dissipative in transitional flows. The dynamic procedure of Germano et al. (1991) computes $C_s$ in space and time from the resolved field and removes both problems, at a higher cost and with a need for averaging or clipping.

**WALE model.** Nicoud and Ducros (1999) proposed the Wall-Adapting Local Eddy-viscosity (WALE) model, which is based on the square of the resolved velocity gradient tensor:

$$\nu_{sgs} = (C_w \Delta)^2 \frac{\left(S_{ij}^d S_{ij}^d\right)^{3/2}}{\left(\bar{S}_{ij}\bar{S}_{ij}\right)^{5/2} + \left(S_{ij}^d S_{ij}^d\right)^{5/4}},$$

$$S_{ij}^d = \bar{S}_{ik}\bar{S}_{kj} + \bar{\Omega}_{ik}\bar{\Omega}_{kj} - \frac{1}{3}\left(\bar{S}_{mn}\bar{S}_{mn} - \bar{\Omega}_{mn}\bar{\Omega}_{mn}\right)\delta_{ij},$$

where $\bar{\Omega}_{ij} = \frac{1}{2}(\partial \bar{u}_i/\partial x_j - \partial \bar{u}_j/\partial x_i)$ is the resolved rotation tensor and $C_w = 0.55$ to $0.60$ (Sagaut 2006). The model has two important properties. First, $\nu_{sgs}$ decreases as $z^{+3}$ near a wall, which is the correct asymptotic behaviour, without any damping function or wall distance. Second, $\nu_{sgs}$ vanishes in a pure shear flow, so the model does not damp the growth of instabilities in laminar regions such as the separated shear layers at the leading edges of a building. For these reasons, the WALE model is used in all the LES-DT cases of this book, with $C_w = 0.544$ and the filter width equal to the cube root of the cell volume (Section 2.3.8).

### 2.3.8 Horizontal and vertical viscosity: three-dimensional problems in LES

The models of Section 2.3.7 assume an isotropic filter, with the same width in the three directions. In wind engineering and in the atmosphere this is rarely the case. The grid around a building is refined towards the walls, and the grid of an atmospheric boundary layer is coarser in the horizontal than in the vertical direction, with aspect ratios $\Delta_x/\Delta_z$ of 4 to 10 or more. Thus, the filter is anisotropic, and the question is which length scale $\Delta$ should be used in $\nu_{sgs}$ and whether a single scalar viscosity is sufficient (Sagaut 2006, Ch. 6). Three answers are given below.

**One length scale.** Deardorff (1970) defined the filter width as the cube root of the cell volume:

$$\Delta = (\Delta_x \Delta_y \Delta_z)^{1/3}.$$

This definition is the default of most codes, including OpenFOAM (cubeRootVol). Scotti et al. (1993) derived a correction for anisotropic cells from the dissipation rate of a Kolmogorov spectrum filtered by an anisotropic sharp filter:

$$\Delta = (\Delta_x \Delta_y \Delta_z)^{1/3} \cosh\sqrt{\frac{4}{27}\left[(\ln a_1)^2 - \ln a_1 \ln a_2 + (\ln a_2)^2\right]},$$

where $a_1$ and $a_2$ are the two aspect ratios of the cell relative to its largest side. In Fig. N10b the two definitions are compared for a pancake cell (one short side, as in the ABL near the ground) and a cigar cell (two short sides). For a pancake cell with $a = 0.1$, Deardorff's $\Delta$ is 0.46 of the largest side and the corrected value is 0.66. Thus, the cube root underestimates $\Delta$, and the subgrid viscosity, on strongly anisotropic cells.

**Anisotropic filter.** The differential filter of Germano (1986a, 1986b) extends directly to different widths in each direction, by replacing the scalar $\Delta_G^2$ with a tensor $\Delta_{lm}$:

$$\phi = \bar{\phi} - \frac{\partial}{\partial x_l}\left(\Delta_{lm}\frac{\partial \bar{\phi}}{\partial x_m}\right), \qquad \Delta_{lm} = \text{diag}(\Delta_x^2, \Delta_y^2, \Delta_z^2),$$

with transfer function $\hat{G}(\mathbf{k}) = 1/(1 + \Delta_x^2 k_x^2 + \Delta_y^2 k_y^2 + \Delta_z^2 k_z^2)$. In physical space, the kernel is $G = \exp(-r)/(4\pi r \Delta_x \Delta_y \Delta_z)$ with $r = [(x/\Delta_x)^2 + (y/\Delta_y)^2 + (z/\Delta_z)^2]^{1/2}$. Its iso-surfaces are ellipsoids with the proportions of the grid cell, as shown in Fig. N10a for $\Delta_x = \Delta_y = 4\Delta_z$. The filter then removes more of the horizontal than of the vertical fluctuations, in the same ratio as the grid, which is the physical meaning of different horizontal and vertical filter widths.

**Horizontal and vertical viscosity.** When the cell is strongly anisotropic, or when the mean shear makes the subgrid turbulence itself anisotropic, a single scalar $\nu_{sgs}$ is no longer sufficient. Schumann (1975) split the subgrid stress into a locally isotropic part, acting on the fluctuation of the resolved strain about its horizontal average $\langle \bar{S}_{ij} \rangle$, and an inhomogeneous part, acting on the mean strain:

$$\tau_{ij}^d = -2\nu_{sgs}\left(\bar{S}_{ij} - \langle \bar{S}_{ij} \rangle\right) - 2\nu_{sgs}^a \langle \bar{S}_{ij} \rangle,$$

$$\nu_{sgs} = (C_1\Delta)^2\sqrt{2\left(\bar{S}_{ij} - \langle \bar{S}_{ij}\rangle\right)\left(\bar{S}_{ij} - \langle \bar{S}_{ij}\rangle\right)}, \qquad \nu_{sgs}^a = (C_2\Delta_z)^2\sqrt{2\langle \bar{S}_{ij}\rangle\langle \bar{S}_{ij}\rangle},$$

where $\Delta$ is the cube root of the cell volume and $\Delta_z$ is the vertical (wall-normal) cell size, both with van Driest damping near the wall (Sagaut 2006, Section 6.3.2). Thus, the isotropic part uses the three-dimensional length scale, and the part that carries the mean vertical momentum flux uses the vertical length scale. Sullivan et al. (1994) adapted this model to the planetary boundary layer, with a one-equation model for the isotropic part and an isotropy factor computed from the ratio of the small-scale and large-scale shear. The same idea is used in mesoscale models, in which the horizontal and vertical eddy viscosities are computed separately. Its limitation is that the average $\langle \cdot \rangle$ needs at least one homogeneous direction, which exists in an empty ABL domain but not around a group of buildings.

![Figure N10. Anisotropic filters: (a) iso-lines of the kernel of the anisotropic differential filter of Germano (1986), $G\,4\pi\Delta_x\Delta_y\Delta_z = e^{-r}/r$, on the plane $y = 0$ for a pancake cell $\Delta_x = \Delta_y = 4\Delta_z$; (b) filter width $\Delta$ against the aspect ratio of the cell, Deardorff (1970) cube root of the cell volume and correction of Scotti et al. (1993), for pancake ($a_1 = 1$, $a_2 = a$) and cigar ($a_1 = a_2 = a$) cells.](/scratch/potsis/potsis-lab/benchmarks/book/figures/png/figN10_anisotropic_filter_v1.png){width=6.5in}

### 2.3.9 Grids and the fundamental works

Since $\Delta$ is set by the grid, the grid decides the cost of an LES. The question of how many grid points an LES needs, and how this number grows with the Reynolds number, was first answered by Chapman (1979) and revised by Choi and Moin (2011). Both consider the turbulent boundary layer on a flat plate of length $L_x$ and span $L_z$, with $Re_{L_x} = UL_x/\nu$, and separate the outer layer from the thin viscous wall layer.

**Chapman (1979).** Chapman rejected the earlier estimates based on a Kolmogorov grid ($\Delta \approx \eta$) everywhere, which give $N \sim Re^{9/4}$ and of the order of $10^{13}$ points or more for an aircraft. He argued that the very small scales matter for the momentum and energy balance only in the thin viscous layer near the wall. From measured energy spectra he showed that, if a constant fraction $R = 0.9$ of the turbulent kinetic energy is resolved and the remaining 0.1 is modelled, the number of points across the outer layer is independent of the Reynolds number: 20 to 28 points, with 5 points per resolved wavelength. He adopted $n_x n_y n_z = 2500$ points per volume $\delta^3$ ($n_x = 10$, $n_y = 25$, $n_z = 10$), which gives $N \sim Re_{L_x}^{0.4}$ for the outer layer. For the viscous sublayer, the streaks near the wall are about 100 wall units apart and about 440 wall units long, so the resolution has to be $\Delta x^+ \approx 100$ and $\Delta z^+ \approx 20$, with about 10 points across the sublayer and nested grids that double $\Delta x$ and $\Delta z$ from block to block. This gives $N \sim Re_{L_x}^{1.8}$. Since the sublayer is about 1 % of the boundary layer thickness but needs most of the grid points, Chapman concluded that a general law of the wall, a wall model, is needed for LES to become practical at high Reynolds numbers.

**Choi and Moin (2011).** Choi and Moin revisited Chapman's estimates and found that his skin friction correlation, $c_f = 0.045 Re_\delta^{-1/4}$, is valid only up to $Re_x \approx 10^6$. With the high Reynolds number correlation $c_f = 0.020 Re_\delta^{-1/6}$ (White 2005), valid for $10^6 \leq Re_x \leq 10^9$, the boundary layer grows as $\delta/x = 0.16 Re_x^{-1/7}$ and $c_f = 0.027 Re_x^{-1/7}$. Integrating the local grid requirements along the plate, they obtained for wall-modelled LES, wall-resolved LES and DNS:

$$N_{wm} = 54.7\,\frac{L_z}{L_x}\,n_x n_y n_z\,Re_{L_x}^{2/7}\left[\left(\frac{Re_{L_x}}{Re_{x_0}}\right)^{5/7} - 1\right] \sim Re_{L_x},$$

$$N_{wr} = 0.021\,\frac{n_y}{\Delta x_w^+ \Delta z_w^+}\,\frac{L_z}{L_x}\,Re_{L_x}^{13/7}\left[1 - \left(\frac{Re_{x_0}}{Re_{L_x}}\right)^{6/7}\right] \sim Re_{L_x}^{13/7},$$

$$N_{DNS} = 0.000153\,\frac{L_z}{L_x}\,Re_{L_x}^{37/14}\left[1 - \left(\frac{Re_{x_0}}{Re_{L_x}}\right)^{23/14}\right] \sim Re_{L_x}^{37/14},$$

where $x_0$ is the position where the high Reynolds number correlations start to apply. Thus, the wall-modelled LES grows linearly with the Reynolds number rather than as $Re^{0.4}$, and the wall-resolved LES as $Re^{13/7}$ rather than $Re^{1.8}$. The three estimates are shown in Fig. N9 for the flat-plate airfoil of aspect ratio 4 of Choi and Moin (2011), with $Re_{x_0} = 5 \times 10^5$, $n_x n_y n_z = 2500$ and $n_y/(\Delta x_w^+ \Delta z_w^+) = 1/200$; the values of their Table 1 are reproduced with $L_z/L_x = 8$, i.e. the two surfaces of the wing. At $Re_{L_x} = 10^6$, the wall-modelled LES needs $3.6 \times 10^7$ points and the wall-resolved LES $5.2 \times 10^7$. At $10^9$ the numbers are $9.3 \times 10^{10}$ and $4.3 \times 10^{13}$, a difference of almost three orders of magnitude, while a DNS would need $7.5 \times 10^{20}$. Chapman's estimates for the same wing are also shown. His wall-resolved values follow the new curve closely, while his wall-modelled values fall below it, by a factor of 9 at $Re = 10^8$.

![Figure N9. Number of grid points against Reynolds number for the turbulent boundary layer on a flat-plate airfoil of aspect ratio 4: DNS, wall-resolved LES and wall-modelled LES after Choi and Moin (2011), Eqs. (2.3), (2.6) and (2.11), with $Re_{x_0} = 5 \times 10^5$, $n_x n_y n_z = 2500$ and $n_y/(\Delta x_w^+ \Delta z_w^+) = 1/200$; markers: Chapman (1979), Tables 5 and 7 (airfoil of span $c/5$, multiplied by 20 for aspect ratio 4).](/scratch/potsis/potsis-lab/benchmarks/book/figures/png/figN9_grid_points_re_v1.png){width=6.5in}

For wind engineering, the consequence is direct. The Reynolds number of a building at full scale, based on its height and the wind speed at roof level, is of the order of $10^7$ to $10^8$, and at the scale of a wind tunnel model of the order of $10^4$ to $10^5$. A wall-resolved LES of the boundary layers on the walls of a building at full scale is therefore out of reach, as for aircraft. Fortunately, the flow around a sharp-edged building separates at the edges, independently of the Reynolds number, and the pressures are controlled mainly by the separated shear layers and the large eddies of the incident flow. For comparison, the LES-DT cases of this book use 2.4 million cells for the isolated high-rise building of TPU and 28.8 million cells for the building group of Montreal, with no wall function at the building surfaces. The resolution required by these cases and their convergence are discussed with the benchmark cases.

### References of Section 2.3

Chapman, D.R. (1979). Computational aerodynamics development and outlook. AIAA Journal, 17(12), 1293-1313. https://doi.org/10.2514/3.61311

Choi, H., Moin, P. (2011). Grid-point requirements for large eddy simulation: Chapman's estimates revisited. Annual Research Briefs 2011, Center for Turbulence Research, Stanford University, 31-36. Published as: Choi, H., Moin, P. (2012). Physics of Fluids, 24, 011702. https://doi.org/10.1063/1.3676783

Deardorff, J.W. (1970). A numerical study of three-dimensional turbulent channel flow at large Reynolds numbers. Journal of Fluid Mechanics, 41(2), 453-480. https://doi.org/10.1017/S0022112070000691

Germano, M. (1986a). Differential filters for the large eddy numerical simulation of turbulent flows. Physics of Fluids, 29(6), 1755-1757. https://doi.org/10.1063/1.865649

Germano, M. (1986b). Differential filters of elliptic type. Physics of Fluids, 29(6), 1757-1758. https://doi.org/10.1063/1.865650

Germano, M. (1986c). A proposal for a redefinition of the turbulent stresses in the filtered Navier-Stokes equations. Physics of Fluids, 29(7), 2323-2324. https://doi.org/10.1063/1.865568

Germano, M., Piomelli, U., Moin, P., Cabot, W.H. (1991). A dynamic subgrid-scale eddy viscosity model. Physics of Fluids A, 3(7), 1760-1765. https://doi.org/10.1063/1.857955

Leonard, A. (1974). Energy cascade in large-eddy simulations of turbulent fluid flows. Advances in Geophysics, 18A, 237-248. https://doi.org/10.1016/S0065-2687(08)60464-1

Lilly, D.K. (1967). The representation of small-scale turbulence in numerical simulation experiments. Proceedings of the IBM Scientific Computing Symposium on Environmental Sciences, 195-210.

Nicoud, F., Ducros, F. (1999). Subgrid-scale stress modelling based on the square of the velocity gradient tensor. Flow, Turbulence and Combustion, 62(3), 183-200. https://doi.org/10.1023/A:1009995426001

Sagaut, P. (2006). Large Eddy Simulation for Incompressible Flows: An Introduction, 3rd ed. Springer, Berlin.

Schumann, U. (1975). Subgrid scale model for finite difference simulations of turbulent flows in plane channels and annuli. Journal of Computational Physics, 18(4), 376-404. https://doi.org/10.1016/0021-9991(75)90093-5

Scotti, A., Meneveau, C., Lilly, D.K. (1993). Generalized Smagorinsky model for anisotropic grids. Physics of Fluids A, 5(9), 2306-2308. https://doi.org/10.1063/1.858537

Smagorinsky, J. (1963). General circulation experiments with the primitive equations. I. The basic experiment. Monthly Weather Review, 91(3), 99-164. https://doi.org/10.1175/1520-0493(1963)091<0099:GCEWTP>2.3.CO;2

Sullivan, P.P., McWilliams, J.C., Moeng, C.H. (1994). A subgrid-scale model for large-eddy simulation of planetary boundary-layer flows. Boundary-Layer Meteorology, 71, 247-276. https://doi.org/10.1007/BF00713741

White, F.M. (2005). Viscous Fluid Flow, 3rd ed. McGraw-Hill, New York.
