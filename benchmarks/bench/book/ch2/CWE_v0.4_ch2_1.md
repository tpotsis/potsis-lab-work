---
title: "Chapter 2, Section 2.1 Turbulence (v0.4 draft text)"
---

# 2. Foundations of Computational Wind Engineering

## 2.1 Turbulence

Wind engineering problems are turbulence problems. The wind that reaches a building has travelled over kilometres of rough terrain, and the flow around the building separates, reattaches and sheds vortices, so both the incident flow and the response of the building are dominated by turbulent fluctuations. Thus, before any discussion of turbulence models and numerical methods, it is necessary to define turbulence, to describe its main properties and to introduce the range of scales that a simulation has to address. This Section follows the structure of the first lecture of the course "Modelling turbulent flows" at Concordia University. The definition and the properties of turbulence are presented in Sections 2.1.1 and 2.1.2, the key elements of a turbulence simulation in Section 2.1.3, the levels of complexity required by various applications in Section 2.1.4, and the Kolmogorov scales and the energy cascade in Section 2.1.5.

### 2.1.1 Definition of turbulence

Turbulence is easier to recognise than to define, and most textbooks describe it by its properties rather than by a single sentence. The definition most frequently cited is the one of Hinze (1975): "Turbulent fluid motion is an irregular condition of flow in which the various quantities show a random variation with time and space coordinates, so that statistically distinct average values can be discerned." Two points of this definition are important for the rest of the book. First, the variation is random, so a single realisation of a turbulent flow cannot be predicted in detail. Second, distinct average values exist, so the mean, the standard deviation (hereafter std) and the peak of a quantity can be defined, measured and predicted. These statistics are exactly the quantities used in wind engineering design.

Cebeci and Smith (1974) approached the definition from the side of the boundary layer, where turbulence is generated at a wall by the shear of the mean flow [exact wording of the definition to be added from Cebeci and Smith (1974), p. ?]. Their view is closer to the problems of this book, since the atmospheric boundary layer (ABL) of Chapter 1 is a very thick turbulent boundary layer developing over the rough surface of the earth.

Examples of turbulent flows can be found in nature and in engineering: the smoke rising from a chimney, the wake of a ship, the flow in pipes and ducts, the mixing layer of a jet engine, the flow over the wings of an aircraft and the flow in rivers. Of great interest for this book is the wind in the ABL. With mean speeds of 10 to 50 m/s and length scales of tens to hundreds of metres, the Reynolds number of the ABL is of the order of $10^7$ to $10^9$, and the flow is turbulent at all times except in very calm and stable conditions at night.

A clear picture of what turbulence looks like was given by Corrsin and Kistler (1954), who studied the free boundaries of turbulent wakes, jets and boundary layers. They showed that the boundary between the turbulent fluid and the surrounding non-turbulent fluid is sharp and highly contorted, and that a fixed probe near the edge of the flow is sometimes inside and sometimes outside the turbulent fluid. The fraction of time spent in turbulent fluid is the so-called intermittency factor $\gamma$. In Fig. N1, the interface and the intermittency factor are shown for a turbulent boundary layer. The turbulent fluid is rotational and the outer fluid is irrotational, and the transition between them takes place in a thin layer, named the viscous superlayer by Corrsin and Kistler (1954). It is observed that $\gamma$ drops from 1 to 0 across the outer part of the boundary layer, and that it follows an error function with mean position $0.78\delta$ and std $0.14\delta$, as measured by Klebanoff (1955).

![Figure N1. Turbulent and non-turbulent fluid at the edge of a turbulent boundary layer: (a) instantaneous interface, sharp and highly contorted, with its mean position; (b) intermittency factor $\gamma$, the fraction of time a point is in turbulent fluid, against the error function with mean $0.78\delta$ and std $0.14\delta$ (Klebanoff 1955). Schematic after Corrsin and Kistler (1954); the interface in (a) is synthetic and $\gamma$ in (b) is computed from 30 such interfaces.](/scratch/potsis/potsis-lab/benchmarks/book/figures/png/figN1_turbulent_interface_v1.png){width=6.5in}

### 2.1.2 Properties of turbulent flows

Since a short definition is not sufficient, turbulence is described by a set of properties that all turbulent flows share (Tennekes and Lumley 1972). These properties are presented below, and each one has a direct consequence for the modelling of the wind around buildings.

**Randomness.** Turbulent flows are irregular, and the velocity and pressure at a point vary randomly in time and in space. Thus, a deterministic description of every eddy is impossible in practice, and turbulence is described with statistical methods. In wind engineering, this is the reason why pressures are reported as mean, std and peak coefficients, and why a simulation has to run long enough for these statistics to converge.

**Rapid mixing (diffusivity).** Turbulence transports momentum, heat and mass much faster than molecular diffusion. For example, the spreading of a plume from a chimney, the ventilation of a street canyon and the growth of the boundary layer over a new roughness are all controlled by turbulent mixing. Also, the turbulent mixing of momentum is the reason why turbulent boundary layers resist separation better than laminar ones.

**High Reynolds numbers.** Turbulence occurs at high Reynolds numbers, $Re = UL/\nu$, where $U$ and $L$ are a velocity and a length scale of the flow and $\nu$ is the kinematic viscosity. It starts as an instability of the laminar flow, when the inertial forces become large compared to the viscous forces. The transition of the flow past a circular cylinder, after Reynolds (1974), is shown in Fig. N2. At $Re < 5$ the flow follows the cylinder without separation. Between $Re$ of 5 to 15 and 40, a fixed pair of vortices forms behind the cylinder, and above $Re = 40$ these vortices are shed periodically and form a laminar vortex street. Above $Re = 150$ the vortices become turbulent while the boundary layer on the cylinder is still laminar. At about $Re = 3 \times 10^5$ the boundary layer itself becomes turbulent, the separation point moves downstream, the wake becomes narrow and the regular shedding disappears (the so-called drag crisis), and above $Re = 3.5 \times 10^6$ a turbulent vortex street is established again. It should be noted that buildings with sharp edges do not show this dependence on $Re$, since the separation is fixed at the edges. This is one of the reasons why wind tunnel tests of buildings at model scale, with Reynolds numbers of the order of $10^4$ to $10^5$, can represent the full scale.

![Figure N2. Regimes of the flow past a circular cylinder with increasing Reynolds number: (a) unseparated flow; (b) fixed pair of vortices; (c) laminar vortex street; (d) turbulent vortex street with laminar boundary layer; (e) turbulent boundary layer with a narrow turbulent wake and no regular street; (f) re-established turbulent vortex street. Schematic redrawn after Reynolds (1974), Fig. 1.3, after Lienhard (1966).](/scratch/potsis/potsis-lab/benchmarks/book/figures/png/figN2_cylinder_regimes_v1.png){width=6.5in}

**Rotational flow and high vorticity.** Turbulence is rotational and three-dimensional, with high levels of fluctuating vorticity. The mechanism that maintains these fluctuations is vortex stretching: a vortex tube that is stretched by the velocity gradients becomes thinner and rotates faster, and it transfers its energy to smaller scales. Vortex stretching does not exist in two dimensions, and therefore two-dimensional simulations cannot represent turbulence, even when they reproduce a vortex street.

**Dissipation.** The viscous shear stresses of the smallest eddies convert the kinetic energy of turbulence into internal energy (heat). Thus, turbulence decays if no energy is supplied, and a turbulent flow needs a continuous source of energy, in the ABL the shear of the mean wind over the rough ground. In a simulation, this means that the turbulence of the incident flow decays along an empty domain unless it is maintained by the ground roughness or by the inflow, which is the subject of Chapter 3.

**Continuum.** Even the smallest turbulent scales, of the order of 0.1 mm in the ABL (Section 2.1.5), are far larger than the molecular scales (the mean free path of air is about 70 nm). Thus, turbulence is a continuum phenomenon governed by the Navier-Stokes equations, and no new physics is needed in order to describe it. The difficulty is not in the equations but in the range of scales that they contain.

Finally, turbulence is a feature of the flow and not of the fluid. The same air behaves differently in the wake of a cylinder at $Re = 100$ and at $Re = 10^6$, and the properties above depend on the geometry and on the boundary conditions of each flow.

### 2.1.3 Key elements of a turbulence simulation

The simulation of a turbulent flow rests on three key elements: (a) the mesh generation, (b) the algorithmic developments and (c) the turbulence model. These three elements cannot be separated, since a fine mesh is useless without stable and accurate algorithms, and the best algorithm cannot compensate for a turbulence model that does not represent the physics of the flow.

(a) **Mesh generation.** The mesh sets the smallest scale that the simulation can resolve. For flows around buildings, the mesh has to represent sharp edges, thin shear layers and a wide range of scales from the building details to the size of the computational domain. Structured meshes were used in the first simulations, while body-fitted, unstructured and hexahedral-dominant meshes (for example snappyHexMesh in OpenFOAM, Section 2.7) are now used in order to represent complex urban geometries.

(b) **Algorithmic developments.** The discretisation schemes, the coupling of pressure and velocity (SIMPLE of Patankar and Spalding 1972, PISO of Issa 1986) and the parallel solvers determine whether the equations can be solved accurately and in an acceptable time. These topics are presented in Sections 2.4 and 2.5.

(c) **Turbulence model.** The turbulence model represents the scales that the mesh cannot resolve. It ranges from the Reynolds-averaged models of Section 2.2, which model all turbulent scales, to Large Eddy Simulation (LES) in Section 2.3, which models only the smallest scales.

The scientific progress behind these elements has been continuous for more than sixty years. Smagorinsky (1963) proposed the first sub-grid scale (SGS) model for weather prediction, Deardorff (1970) performed the first LES of a turbulent channel flow, and Launder and Spalding (1974) established the $k$-$\varepsilon$ model. Moin and Kim (1982) computed a channel flow with LES on about half a million grid points, while the LES-DT simulations of the Montreal downtown in Chapters 4 and 5 use about 29 million cells (28,758,434). Murakami and Mochida (1988) applied the $k$-$\varepsilon$ model to the flow around a cube, and the first symposium on Computational Wind Engineering, held in Tokyo in 1992, recognised CWE as a distinct discipline. Thus, the progress of CWE has followed the progress of computing power, numerical methods and the physics of turbulence together, and none of the three could have advanced alone.

### 2.1.4 Levels of complexity

The level of complexity of a simulation should be selected according to the parameters of interest of each application. A simulation that resolves every eddy is not always needed, and the cost of a simulation increases rapidly with the range of scales that it resolves (Section 2.1.5). On the other hand, a model that is too simple cannot predict quantities that depend on the turbulent fluctuations.

Environmental applications, such as pedestrian-level wind comfort, natural ventilation and the mean dispersion of pollutants, require mainly mean values (mean velocity, mean concentration, mean pressure difference across openings). For these applications, steady Reynolds-averaged Navier-Stokes (RANS) simulations are often sufficient, and the guidelines of the Architectural Institute of Japan (Tominaga et al. 2008) and of COST Action 732 (Franke et al. 2007) were written mainly for RANS. In contrast, structural applications require the fluctuations and the peaks of the wind pressures and forces, and their spectra, in order to design the cladding and the structural system. These quantities depend on the resolved turbulence of the incident flow and of the wake, and therefore they require unsteady simulations, in practice LES. The levels of complexity for various applications are summarised in Table 2.

Table 2. Parameters of interest and lowest adequate level of turbulence modelling for various wind engineering applications.

| Application | Parameters of interest | Lowest adequate approach |
|---|---|---|
| Pedestrian-level wind comfort | Mean velocity, exceedance probability of a threshold | RANS (LES for gusts) |
| Natural ventilation | Mean pressure difference, ventilation rate | RANS (LES for fluctuating ventilation) |
| Pollutant dispersion | Mean concentration (peak concentration) | RANS (LES for peaks) |
| Urban wind energy | Mean velocity and turbulence intensity at the rotor | RANS for mean, LES for turbulence |
| Wind loads on cladding | Mean, std and peak pressure coefficients | LES |
| Structural response of tall buildings | Force spectra, vortex shedding, dynamic response | LES |

Thus, the environmental applications of Chapter 4 can start from RANS, while the structural applications of Chapter 5 need LES. The rest of this Chapter follows this order: the closure problem and RANS are presented briefly in Section 2.2, and LES in full in Section 2.3.

### 2.1.5 Kolmogorov scales and the energy cascade

Turbulence contains eddies of many sizes. The largest eddies have the size $L$ of the flow (the boundary layer height, the building, the street canyon) and receive their energy from the mean flow. They break into smaller eddies, which break into even smaller ones, until the eddies are so small that viscosity dissipates their energy into heat. This process is the so-called energy cascade, described by Richardson (1922) in his famous verse: "Big whirls have little whirls that feed on their velocity, and little whirls have lesser whirls and so on to viscosity."

Kolmogorov (1941) gave the cascade its quantitative form with three hypotheses. The hypothesis of local isotropy states that, at high Reynolds numbers, the small eddies lose the memory of the orientation of the large eddies and of the boundaries, and they become statistically isotropic. The first similarity hypothesis states that the statistics of the small eddies are universal and are determined only by the kinematic viscosity $\nu$ and the rate of dissipation of turbulent kinetic energy $\varepsilon$:

$$\varepsilon = 2\nu\,\overline{s_{ij}s_{ij}}, \qquad s_{ij} = \frac{1}{2}\left(\frac{\partial u_i'}{\partial x_j} + \frac{\partial u_j'}{\partial x_i}\right),$$

where $s_{ij}$ is the fluctuating rate of strain and $\varepsilon$ is expressed in m$^2$/s$^3$ (W/kg). From $\nu$ and $\varepsilon$ only one length, one velocity and one time scale can be formed, the so-called Kolmogorov scales:

$$\eta = \left(\frac{\nu^3}{\varepsilon}\right)^{1/4}, \qquad u_\eta = (\nu\varepsilon)^{1/4}, \qquad \tau_\eta = \left(\frac{\nu}{\varepsilon}\right)^{1/2}.$$

The Reynolds number of the Kolmogorov eddies is $u_\eta\eta/\nu = 1$, which confirms that viscosity dominates at these scales. The second similarity hypothesis states that, for eddies much larger than $\eta$ and much smaller than $L$, the statistics are determined by $\varepsilon$ alone. In this range, named the inertial subrange, dimensional analysis gives the energy spectrum

$$E(k) = C\,\varepsilon^{2/3}k^{-5/3},$$

where $k$ is the wavenumber (1/m) and $C \approx 1.5$ is the Kolmogorov constant. The same $-5/3$ slope was seen in the measured wind tunnel spectrum of Fig. 4 in Chapter 1.

The rate at which the large eddies supply energy to the cascade can be estimated from their velocity $u'$ and size $L$ as $\varepsilon \sim u'^3/L$, independent of viscosity (Taylor 1935). Thus, the ratio of the largest to the smallest scales is

$$\frac{L}{\eta} \sim Re_L^{3/4}, \qquad Re_L = \frac{u'L}{\nu}.$$

Between $L$ and $\eta$, the Taylor microscale $\lambda = (15\nu u'^2/\varepsilon)^{1/2}$ is an intermediate length scale often used for the velocity gradients. Estimates of these scales for the ABL and for the wind tunnel of Chapter 1 are given in Table 3. In the ABL, the smallest eddies are about 0.3 mm while the largest are about 100 m, a ratio of about $4 \times 10^5$. In the wind tunnel at 1:500, the integral scale is about 400 times smaller but the smallest eddies are of a similar size (0.13 mm), so the ratio is about $2 \times 10^3$. Also, a direct numerical simulation (DNS) that resolves all scales in a cube of size $L$ needs about $(L/\eta)^3$ grid points, which is $5 \times 10^{16}$ for the ABL and $7 \times 10^9$ for the wind tunnel. This number explains why DNS is not used in wind engineering and why the turbulence models of Sections 2.2 and 2.3 are needed.

Table 3. Order-of-magnitude turbulence scales in the atmospheric boundary layer and in the Concordia wind tunnel, with $\varepsilon \sim \sigma_u^3/L_u$ and $\nu = 1.5 \times 10^{-5}$ m$^2$/s. ABL: assumed $U = 20$ m/s, $I_u = 0.20$, $L_u = 100$ m at $z = 10$ m. Wind tunnel: measured record of Fig. 4 ($z$ = 20 mm at 1:500).

| | ABL, $z$ = 10 m | Wind tunnel 1:500, $z$ = 20 mm |
|---|---|---|
| $\sigma_u$ (m/s) | 4.0 | 1.39 |
| Integral scale $L_u$ (m) | 100 | 0.252 |
| Dissipation rate $\varepsilon$ (m$^2$/s$^3$) | 0.64 | 10.6 |
| Taylor microscale $\lambda$ (mm) | 75 | 6.4 |
| Kolmogorov length $\eta$ (mm) | 0.27 | 0.13 |
| Kolmogorov velocity $u_\eta$ (m/s) | 0.056 | 0.11 |
| Kolmogorov time $\tau_\eta$ (ms) | 4.8 | 1.2 |
| $Re_L = \sigma_u L_u/\nu$ | $2.7 \times 10^7$ | $2.3 \times 10^4$ |
| $L_u/\eta$ | $3.7 \times 10^5$ | $1.9 \times 10^3$ |
| DNS grid points $(L_u/\eta)^3$ | $5 \times 10^{16}$ | $7 \times 10^9$ |

The theoretical energy spectrum $E(k)$ is shown in Fig. N5, with the model spectrum of Pope (2000) for $L/\eta = 10^5$. Three ranges can be identified. In the energy-containing range ($k$ below about $2\pi/(L/6)$), the large eddies receive their energy from the mean flow through advection and the pressure gradient, and they contain most of the turbulent kinetic energy and most of the Reynolds stresses. In the inertial subrange, advection transfers the energy to smaller and smaller eddies without loss, and the spectrum follows $k^{-5/3}$. In the viscous range ($k$ above about $2\pi/(60\eta)$), diffusion by viscosity dominates and the energy is dissipated, so the spectrum falls rapidly. It should be noted that the same energy $\varepsilon$ that is produced by the large eddies is dissipated by the small ones, so the rate of dissipation is set by the large scales even though the dissipation itself takes place at the small scales. This observation is the basis of LES (Section 2.3): if the large, energy-containing eddies are resolved, the small eddies can be modelled from the resolved flow, since their role is mainly to dissipate the energy that the cascade delivers to them.

![Figure N5. Theoretical energy spectrum $E(k)$ with the energy-containing range (advection and pressure gradient), the inertial subrange (advection, $k^{-5/3}$) and the viscous range (diffusion). Model spectrum of Pope (2000) for $L$ = 1 m, $L/\eta = 10^5$ and $\varepsilon$ = 1 m$^2$/s$^3$; range limits $k_{EI} = 2\pi/(L/6)$ and $k_{DI} = 2\pi/(60\eta)$ after Pope (2000).](/scratch/potsis/potsis-lab/benchmarks/book/figures/png/figN5_energy_cascade_v1.png){width=6.5in}

[Figure N6, figures from the original work of Kolmogorov: pending, source to be confirmed by the supervisor.]

### References of Section 2.1

- Cebeci, T., Smith, A.M.O. (1974). Analysis of Turbulent Boundary Layers. Academic Press, New York.
- Corrsin, S., Kistler, A.L. (1954). The free-stream boundaries of turbulent flows. NACA TN 3133 (also NACA Report 1244, 1955).
- Deardorff, J.W. (1970). A numerical study of three-dimensional turbulent channel flow at large Reynolds numbers. Journal of Fluid Mechanics 41, 453-480.
- Franke, J., Hellsten, A., Schlünzen, H., Carissimo, B. (2007). Best practice guideline for the CFD simulation of flows in the urban environment. COST Action 732.
- Hinze, J.O. (1975). Turbulence, 2nd ed. McGraw-Hill, New York.
- Issa, R.I. (1986). Solution of the implicitly discretised fluid flow equations by operator-splitting. Journal of Computational Physics 62, 40-65.
- Klebanoff, P.S. (1955). Characteristics of turbulence in a boundary layer with zero pressure gradient. NACA Report 1247.
- Kolmogorov, A.N. (1941). The local structure of turbulence in incompressible viscous fluid for very large Reynolds numbers. Doklady Akademii Nauk SSSR 30, 301-305.
- Launder, B.E., Spalding, D.B. (1974). The numerical computation of turbulent flows. Computer Methods in Applied Mechanics and Engineering 3, 269-289.
- Lienhard, J.H. (1966). Synopsis of lift, drag and vortex frequency data for rigid circular cylinders. Bulletin 300, Washington State University.
- Moin, P., Kim, J. (1982). Numerical investigation of turbulent channel flow. Journal of Fluid Mechanics 118, 341-377.
- Murakami, S., Mochida, A. (1988). 3-D numerical simulation of airflow around a cubic model by means of the k-ε model. Journal of Wind Engineering and Industrial Aerodynamics 31, 283-303.
- Patankar, S.V., Spalding, D.B. (1972). A calculation procedure for heat, mass and momentum transfer in three-dimensional parabolic flows. International Journal of Heat and Mass Transfer 15, 1787-1806.
- Pope, S.B. (2000). Turbulent Flows. Cambridge University Press.
- Reynolds, A.J. (1974). Turbulent Flows in Engineering. Wiley, London.
- Richardson, L.F. (1922). Weather Prediction by Numerical Process. Cambridge University Press.
- Smagorinsky, J. (1963). General circulation experiments with the primitive equations. Monthly Weather Review 91, 99-164.
- Taylor, G.I. (1935). Statistical theory of turbulence. Proceedings of the Royal Society of London A 151, 421-444.
- Tennekes, H., Lumley, J.L. (1972). A First Course in Turbulence. MIT Press, Cambridge MA.
- Tominaga, Y., Mochida, A., Yoshie, R., Kataoka, H., Nozu, T., Yoshikawa, M., Shirasawa, T. (2008). AIJ guidelines for practical applications of CFD to pedestrian wind environment around buildings. Journal of Wind Engineering and Industrial Aerodynamics 96, 1749-1761.
