---
title: "Chapter 2, Section 2.2 Law of the wall, closure problem and RANS (v0.4 draft text)"
---

## 2.2 Law of the wall, closure problem and RANS

This Section summarises Lessons 2 to 6 of the course "Modelling turbulent flows" at Concordia University. It gives only the elements that are needed in the rest of the book: the law of the wall, which sets the near-wall resolution and the boundary conditions at the ground (Section 2.2.1), the Reynolds-averaged equations and the closure problem (Section 2.2.2), the eddy viscosity hypothesis (Section 2.2.3) and three turbulence models that are used in wind engineering practice (Section 2.2.4). The applications of the models, which were the subject of Lectures 3 to 6, are not repeated here. More details can be found in Pope (2000) and Wilcox (2006).

### 2.2.1 Law of the wall

Near a smooth wall, the flow depends only on the wall shear stress $\tau_w$, the density $\rho$, the viscosity $\nu$ and the distance from the wall $y$. Thus, the velocity and the length scales of the near-wall region are the friction velocity $u_\tau$ and the viscous length $\nu/u_\tau$:

$$u_\tau = \sqrt{\frac{\tau_w}{\rho}}, \qquad u^+ = \frac{\bar{u}}{u_\tau}, \qquad y^+ = \frac{y\,u_\tau}{\nu},$$

where $\bar{u}$ is the mean velocity parallel to the wall and $u^+$, $y^+$ are the velocity and the distance in wall units. Measurements in channels, pipes and boundary layers show three layers (Pope 2000, Section 7.1). In the viscous sublayer, $y^+ < 5$, the viscous stress dominates and the velocity increases linearly:

$$u^+ = y^+.$$

Far from the wall, but still in the lower part of the boundary layer, $y^+ > 30$ and $y/\delta < 0.3$, the viscous stress is negligible and the velocity follows the logarithmic law:

$$u^+ = \frac{1}{\kappa}\ln y^+ + B,$$

with the von Karman constant $\kappa = 0.41$ and $B = 5.2$. Between the two, in the buffer layer $5 < y^+ < 30$, neither law holds, and the production of turbulent kinetic energy reaches its maximum. Spalding (1961) proposed a single formula that covers the three layers:

$$y^+ = u^+ + e^{-\kappa B}\left[e^{\kappa u^+} - 1 - \kappa u^+ - \frac{(\kappa u^+)^2}{2} - \frac{(\kappa u^+)^3}{6}\right].$$

The three layers and the formula of Spalding (1961) are shown in Fig. N7a.

The surface of the earth is not smooth. When the roughness elements of height $k_s$ are much higher than the viscous sublayer, $k_s^+ = k_s u_\tau/\nu > 70$, the viscous sublayer disappears and the flow becomes fully rough. Then, the velocity no longer depends on $\nu$, and Nikuradse (1933) found from his sand-grain experiments that

$$\frac{\bar{u}}{u_\tau} = \frac{1}{\kappa}\ln\frac{y}{k_s} + 8.5 = \frac{1}{\kappa}\ln\frac{y}{z_0}, \qquad z_0 \approx \frac{k_s}{30},$$

where $z_0$ is the aerodynamic roughness length. With the height above ground $z$, the zero-plane displacement $d$ and the friction velocity of the atmosphere $u_*$, this is the logarithmic profile of the atmospheric surface layer:

$$\frac{\bar{U}(z)}{u_*} = \frac{1}{\kappa}\ln\frac{z - d}{z_0}.$$

Fig. N7b shows this profile for three typical roughness lengths, open country, suburban and urban centre terrain. The rougher the terrain, the lower the velocity near the ground for the same $u_*$, which is the same trend as the power law profiles of the exposures of Chapter 1. The log law is valid in the surface layer, about the lowest 10 % of the ABL, while the power law is an empirical fit over a larger height.

The law of the wall has two practical uses in CWE. First, it sets the near-wall resolution. A wall-resolved simulation needs the first cell centre at $y^+ \approx 1$, inside the viscous sublayer, while a wall function bridges the sublayer and the buffer layer with the log law and needs the first cell centre in the log-law region, $30 < y^+ < 300$. Second, it provides the boundary condition at the ground of an ABL domain. The rough-wall law is used to compute the wall shear stress from the velocity of the first cell, in order to keep the inflow profile in equilibrium along the empty domain (Richards and Hoxey 1993). The wall functions and the ground boundary condition are discussed in Section 2.6. At the surfaces of the buildings, the flow separates at the sharp edges, so the law of the wall does not hold there, and the LES-DT cases of this book use no wall function at the buildings.

![Figure N7. Law of the wall: (a) smooth wall, mean velocity $u^+$ against the distance from the wall $y^+$ in wall units, with the viscous sublayer ($y^+ < 5$), the buffer layer ($5 < y^+ < 30$), the log-law region, and the composite formula of Spalding (1961), $\kappa = 0.41$, $B = 5.2$; (b) fully rough wall, logarithmic mean velocity profile of the atmospheric surface layer, $\bar{U}/u_* = \ln(z/z_0)/\kappa$, for open country ($z_0$ = 0.03 m), suburban ($z_0$ = 0.3 m) and urban centre ($z_0$ = 1.0 m) terrain, $d = 0$.](/scratch/potsis/potsis-lab/benchmarks/book/figures/png/figN7_law_of_wall_v1.png){width=6.5in}

### 2.2.2 Reynolds averaging and the closure problem

Reynolds (1895) decomposed every flow variable into a mean value and a fluctuation:

$$u_i = U_i + u_i', \qquad p = P + p', \qquad \langle u_i' \rangle = 0,$$

where $\langle \cdot \rangle$ is the average, over time for a statistically stationary flow or over an ensemble of realisations in general. The average of a fluctuation is zero, but the average of the product of two fluctuations is not. Substituting the decomposition into the continuity and Navier-Stokes equations of an incompressible flow and averaging gives the Reynolds-averaged Navier-Stokes (RANS) equations:

$$\frac{\partial U_i}{\partial x_i} = 0,$$

$$\frac{\partial U_i}{\partial t} + U_j\frac{\partial U_i}{\partial x_j} = -\frac{1}{\rho}\frac{\partial P}{\partial x_i} + \frac{\partial}{\partial x_j}\left(\nu\frac{\partial U_i}{\partial x_j} - \langle u_i' u_j' \rangle\right).$$

The averaged equations have the same form as the original ones, except for the last term. The non-linear advection term produces the Reynolds stresses $-\rho\langle u_i' u_j' \rangle$, which describe the transport of mean momentum by the turbulent fluctuations. In the wake of a building and in the ABL, the Reynolds stresses are much larger than the viscous stresses.

The Reynolds stress tensor is symmetric, so it adds six unknowns. Thus, there are four equations, continuity and three momentum equations, for ten unknowns, $U_i$, $P$ and the six $\langle u_i' u_j' \rangle$. This is the closure problem of turbulence. Exact transport equations can be derived for the Reynolds stresses, but they contain new unknowns, the triple correlations $\langle u_i' u_j' u_k' \rangle$, the pressure-strain correlations and the dissipation tensor. The equations for these new terms contain higher correlations, and so on. Thus, the system of equations never closes, and at some level the unknown correlations have to be related to the known mean quantities. This relation is the turbulence model.

### 2.2.3 RANS equations and the eddy viscosity

Most turbulence models used in engineering are based on the eddy viscosity hypothesis of Boussinesq (1877). By analogy with the viscous stress, the Reynolds stresses are assumed proportional to the mean rate of strain:

$$-\langle u_i' u_j' \rangle = \nu_t\left(\frac{\partial U_i}{\partial x_j} + \frac{\partial U_j}{\partial x_i}\right) - \frac{2}{3}k\,\delta_{ij} = 2\nu_t S_{ij} - \frac{2}{3}k\,\delta_{ij},$$

where $\nu_t$ is the eddy (turbulent) viscosity, $k = \frac{1}{2}\langle u_i' u_i' \rangle$ is the turbulent kinetic energy and $S_{ij}$ is the mean rate of strain. The isotropic part $\frac{2}{3}k\delta_{ij}$ is added in order to give the correct trace. Substituting into the momentum equation gives the final RANS equations:

$$\frac{\partial U_i}{\partial t} + U_j\frac{\partial U_i}{\partial x_j} = -\frac{1}{\rho}\frac{\partial}{\partial x_i}\left(P + \frac{2}{3}\rho k\right) + \frac{\partial}{\partial x_j}\left[(\nu + \nu_t)\left(\frac{\partial U_i}{\partial x_j} + \frac{\partial U_j}{\partial x_i}\right)\right].$$

Thus, the six unknown stresses are replaced by one unknown scalar, $\nu_t$, and the isotropic part is absorbed in a modified pressure. Unlike $\nu$, the eddy viscosity is a property of the flow and not of the fluid, and it varies from point to point. Dimensionally, $\nu_t$ is the product of a velocity scale and a length scale of the turbulence, and the turbulence models differ in how these two scales are obtained.

The simplest answer is the mixing length of Prandtl (1925), $\nu_t = l_m^2\,|\partial U/\partial y|$. Near a wall $l_m = \kappa y$, and with a constant shear stress $u_\tau^2$ this model gives back the log law of Section 2.2.1. The mixing length has to be prescribed for every flow, so it is not suitable for the flow around buildings. Thus, the models are classified by the number of transport equations they solve for the turbulence scales: zero-equation (algebraic) models such as the mixing length, one-equation models, two-equation models, and Reynolds stress models, which solve the transport equations of the six stresses and do not use the Boussinesq hypothesis (Launder et al. 1975).

### 2.2.4 One and two equation models (examples)

**Spalart and Allmaras (1992).** This one-equation model was developed for aerodynamic flows. It solves a transport equation for a modified eddy viscosity $\tilde{\nu}$:

$$\frac{D\tilde{\nu}}{Dt} = c_{b1}\tilde{S}\tilde{\nu} - c_{w1}f_w\left(\frac{\tilde{\nu}}{d}\right)^2 + \frac{1}{\sigma}\left[\frac{\partial}{\partial x_j}\left((\nu + \tilde{\nu})\frac{\partial\tilde{\nu}}{\partial x_j}\right) + c_{b2}\frac{\partial\tilde{\nu}}{\partial x_j}\frac{\partial\tilde{\nu}}{\partial x_j}\right],$$

$$\nu_t = \tilde{\nu}f_{v1}, \qquad f_{v1} = \frac{\chi^3}{\chi^3 + c_{v1}^3}, \qquad \chi = \frac{\tilde{\nu}}{\nu},$$

where the terms on the right are production, destruction near the wall and diffusion, $d$ is the distance to the nearest wall, $\tilde{S}$ is a modified vorticity magnitude and $f_w$ is a near-wall function. The constants are $c_{b1} = 0.1355$, $c_{b2} = 0.622$, $\sigma = 2/3$, $c_{v1} = 7.1$ and $c_{w1} = c_{b1}/\kappa^2 + (1 + c_{b2})/\sigma$. The model is cheap and robust for attached boundary layers. Also, it is the basis of the Detached Eddy Simulation (DES), in which $d$ is replaced by the grid size away from the walls and the model acts as a subgrid-scale model. However, it does not provide $k$, which is needed for the turbulence intensity in wind engineering.

**Standard $k$-$\varepsilon$ (Launder and Spalding 1974).** This two-equation model solves transport equations for the turbulent kinetic energy $k$ and its dissipation rate $\varepsilon$, and computes the eddy viscosity from them:

$$\nu_t = C_\mu\frac{k^2}{\varepsilon},$$

$$\frac{Dk}{Dt} = \frac{\partial}{\partial x_j}\left[\left(\nu + \frac{\nu_t}{\sigma_k}\right)\frac{\partial k}{\partial x_j}\right] + P_k - \varepsilon,$$

$$\frac{D\varepsilon}{Dt} = \frac{\partial}{\partial x_j}\left[\left(\nu + \frac{\nu_t}{\sigma_\varepsilon}\right)\frac{\partial\varepsilon}{\partial x_j}\right] + C_{\varepsilon 1}\frac{\varepsilon}{k}P_k - C_{\varepsilon 2}\frac{\varepsilon^2}{k},$$

where $P_k = 2\nu_t S_{ij}S_{ij} = \nu_t S^2$ is the production of $k$, with $S = \sqrt{2S_{ij}S_{ij}}$. The standard constants are $C_\mu = 0.09$, $C_{\varepsilon 1} = 1.44$, $C_{\varepsilon 2} = 1.92$, $\sigma_k = 1.0$ and $\sigma_\varepsilon = 1.3$. Since the velocity scale $k^{1/2}$ and the length scale $k^{3/2}/\varepsilon$ are computed, the model needs no prescribed length, and it became the standard model of engineering practice, including the first CWE studies of flows around buildings. It is used with wall functions.

Its well-known weakness for buildings is the stagnation-point anomaly (Murakami 1993). At the windward face, the flow decelerates in a region of almost pure strain, where the rotation is small. In this region, the production $P_k = C_\mu (k^2/\varepsilon) S^2$ grows with the square of the strain, so $P_k/\varepsilon = C_\mu \eta^2$ with $\eta = Sk/\varepsilon$. Thus, the standard model over-produces $k$ at the windward corner, and the excess $k$ is advected to the roof, where it suppresses the separation and the reverse flow, so the recirculation on the roof is too small or absent and the recirculation behind the building too long. The remedies modify the production or the time scale: Kato and Launder (1993) replaced $S^2$ by $S\Omega$, with $\Omega$ the magnitude of the vorticity, which vanishes in pure strain; Durbin (1996) limited the time scale $k/\varepsilon$ in order to satisfy realisability; the RNG (Yakhot et al. 1992) and the realisable (Shih et al. 1995) $k$-$\varepsilon$ models change the $\varepsilon$ equation and make $C_\mu$ a function of the strain. Fig. N11 shows the stagnation flow and the ratio $P_k/\varepsilon$ of the standard and the modified models.

![Figure N11. Stagnation-point anomaly of the standard $k$-$\varepsilon$ model: (a) plane stagnation flow at the windward face of a block, where the standard model over-produces $k$; (b) production over dissipation in pure strain against the strain parameter $\eta = Sk/\varepsilon$ for the standard model (Launder and Spalding 1974), Kato and Launder (1993) and Durbin (1996), with the realisability limit in plane strain, $\eta \leq 1/(3C_\mu) = 3.7$. (Old Fig. 16, v1, from the model equations.)](/scratch/potsis/potsis-lab/benchmarks/book/figures/png/fig16_stagnation_anomaly_v1.png){width=6.5in}

**$k$-$\omega$ SST (Menter 1994).** The $k$-$\omega$ model of Wilcox (1988) replaces $\varepsilon$ by the specific dissipation rate $\omega = \varepsilon/(\beta^* k)$. It integrates to the wall without damping functions and performs better than $k$-$\varepsilon$ in adverse pressure gradients, but its results depend on the free-stream value of $\omega$. Menter (1994) combined the two: the shear stress transport (SST) model uses $k$-$\omega$ near the walls and $k$-$\varepsilon$, written in terms of $\omega$, away from them, with a blending function $F_1$ that is one near the wall and zero far from it:

$$\frac{Dk}{Dt} = \tilde{P}_k - \beta^* k\omega + \frac{\partial}{\partial x_j}\left[(\nu + \sigma_k\nu_t)\frac{\partial k}{\partial x_j}\right],$$

$$\frac{D\omega}{Dt} = \alpha S^2 - \beta\omega^2 + \frac{\partial}{\partial x_j}\left[(\nu + \sigma_\omega\nu_t)\frac{\partial\omega}{\partial x_j}\right] + 2(1 - F_1)\frac{\sigma_{\omega 2}}{\omega}\frac{\partial k}{\partial x_j}\frac{\partial\omega}{\partial x_j},$$

$$\nu_t = \frac{a_1 k}{\max(a_1\omega,\, S F_2)}, \qquad \tilde{P}_k = \min(P_k,\, 10\beta^* k\omega),$$

where the last term of the $\omega$ equation is the cross-diffusion that comes from the transformation of the $\varepsilon$ equation, and $F_2$ is a second blending function that is one in boundary layers. Each constant $\phi = (\alpha, \beta, \sigma_k, \sigma_\omega)$ is blended as $\phi = F_1\phi_1 + (1 - F_1)\phi_2$, with $\alpha_1 = 5/9$, $\beta_1 = 0.075$, $\sigma_{k1} = 0.85$, $\sigma_{\omega 1} = 0.5$ for the inner set, $\alpha_2 = 0.44$, $\beta_2 = 0.0828$, $\sigma_{k2} = 1.0$, $\sigma_{\omega 2} = 0.856$ for the outer set, $\beta^* = 0.09$ and $a_1 = 0.31$. The limiter of $\nu_t$ applies the assumption of Bradshaw that the shear stress in a boundary layer is proportional to $k$, $-\langle u'v' \rangle = a_1 k$, and the production limiter $\tilde{P}_k$ (Menter et al. 2003) reduces the stagnation-point anomaly. Thus, SST is one of the most used RANS models for the flow around buildings today, and it is available in OpenFOAM (kOmegaSST) with the same constants and production limiter.

For wind engineering, the RANS models give the mean wind speed with acceptable accuracy, which is enough for the pedestrian wind environment and for the dispersion of pollutants, and the best practice guidelines are built on them (Franke et al. 2007; Tominaga et al. 2008). However, the separated, unsteady flow around a building is controlled by the large eddies, which RANS models as a whole (Fig. 13a). Thus, RANS cannot provide the fluctuations and the peak pressures needed for the structural design and the cladding, which is the reason for the LES of Section 2.3.

### References of Section 2.2

Boussinesq, J. (1877). Essai sur la théorie des eaux courantes. Mémoires présentés par divers savants à l'Académie des Sciences, 23(1), 1-680.

Durbin, P.A. (1996). On the k-ε stagnation point anomaly. International Journal of Heat and Fluid Flow, 17(1), 89-90. https://doi.org/10.1016/0142-727X(95)00073-Y

Franke, J., Hellsten, A., Schlünzen, H., Carissimo, B. (Eds.) (2007). Best practice guideline for the CFD simulation of flows in the urban environment. COST Action 732, COST Office, Brussels.

Kato, M., Launder, B.E. (1993). The modelling of turbulent flow around stationary and vibrating square cylinders. Proceedings of the 9th Symposium on Turbulent Shear Flows, Kyoto, 10.4.1-10.4.6.

Launder, B.E., Reece, G.J., Rodi, W. (1975). Progress in the development of a Reynolds-stress turbulence closure. Journal of Fluid Mechanics, 68(3), 537-566. https://doi.org/10.1017/S0022112075001814

Launder, B.E., Spalding, D.B. (1974). The numerical computation of turbulent flows. Computer Methods in Applied Mechanics and Engineering, 3(2), 269-289. https://doi.org/10.1016/0045-7825(74)90029-2

Menter, F.R. (1994). Two-equation eddy-viscosity turbulence models for engineering applications. AIAA Journal, 32(8), 1598-1605. https://doi.org/10.2514/3.12149

Menter, F.R., Kuntz, M., Langtry, R. (2003). Ten years of industrial experience with the SST turbulence model. Turbulence, Heat and Mass Transfer 4, Begell House, 625-632.

Murakami, S. (1993). Comparison of various turbulence models applied to a bluff body. Journal of Wind Engineering and Industrial Aerodynamics, 46-47, 21-36. https://doi.org/10.1016/0167-6105(93)90112-2

Nikuradse, J. (1933). Strömungsgesetze in rauhen Rohren. VDI-Forschungsheft 361. English translation: Laws of flow in rough pipes, NACA TM 1292 (1950).

Pope, S.B. (2000). Turbulent Flows. Cambridge University Press, Cambridge.

Prandtl, L. (1925). Bericht über Untersuchungen zur ausgebildeten Turbulenz. Zeitschrift für Angewandte Mathematik und Mechanik, 5(2), 136-139. https://doi.org/10.1002/zamm.19250050212

Reynolds, O. (1895). On the dynamical theory of incompressible viscous fluids and the determination of the criterion. Philosophical Transactions of the Royal Society of London A, 186, 123-164. https://doi.org/10.1098/rsta.1895.0004

Richards, P.J., Hoxey, R.P. (1993). Appropriate boundary conditions for computational wind engineering models using the k-ε turbulence model. Journal of Wind Engineering and Industrial Aerodynamics, 46-47, 145-153. https://doi.org/10.1016/0167-6105(93)90124-7

Shih, T.-H., Liou, W.W., Shabbir, A., Yang, Z., Zhu, J. (1995). A new k-ε eddy viscosity model for high Reynolds number turbulent flows. Computers and Fluids, 24(3), 227-238. https://doi.org/10.1016/0045-7930(94)00032-T

Spalart, P.R., Allmaras, S.R. (1992). A one-equation turbulence model for aerodynamic flows. 30th Aerospace Sciences Meeting and Exhibit, Reno, AIAA Paper 92-0439. https://doi.org/10.2514/6.1992-439

Spalding, D.B. (1961). A single formula for the "law of the wall". Journal of Applied Mechanics, 28(3), 455-458. https://doi.org/10.1115/1.3641728

Tominaga, Y., Mochida, A., Yoshie, R., Kataoka, H., Nozu, T., Yoshikawa, M., Shirasawa, T. (2008). AIJ guidelines for practical applications of CFD to pedestrian wind environment around buildings. Journal of Wind Engineering and Industrial Aerodynamics, 96(10-11), 1749-1761. https://doi.org/10.1016/j.jweia.2008.02.058

Wilcox, D.C. (1988). Reassessment of the scale-determining equation for advanced turbulence models. AIAA Journal, 26(11), 1299-1310. https://doi.org/10.2514/3.10041

Wilcox, D.C. (2006). Turbulence Modeling for CFD, 3rd ed. DCW Industries, La Cañada.

Yakhot, V., Orszag, S.A., Thangam, S., Gatski, T.B., Speziale, C.G. (1992). Development of turbulence models for shear flows by a double expansion technique. Physics of Fluids A, 4(7), 1510-1520. https://doi.org/10.1063/1.858424
