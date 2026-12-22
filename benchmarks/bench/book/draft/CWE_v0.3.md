**Computational Wind Engineering:**

**from research to practice**

***A Practical Guide to CFD for Wind Loading and Environmental Flows***

Ted Stathopoulos and Theodore Potsis

![](media/media/image1.emf){width="6.246825240594926in" height="6.017241907261592in"}

# Table of Contents

[Table of Contents [3](#table-of-contents)](#table-of-contents)

[Preface [6](#preface)](#preface)

[1. Introduction \[\~20 pages\] [7](#introduction-20-pages)](#introduction-20-pages)

[1.1 Wind characteristics in the Atmospheric Boundary Layer [7](#wind-characteristics-in-the-atmospheric-boundary-layer)](#wind-characteristics-in-the-atmospheric-boundary-layer)

[1.2 Fundamentals of building aerodynamics and wind--structure interaction [8](#fundamentals-of-building-aerodynamics-and-windstructure-interaction)](#fundamentals-of-building-aerodynamics-and-windstructure-interaction)

[1.3 Experimental wind engineering [9](#experimental-wind-engineering)](#experimental-wind-engineering)

[1.3.1 Field measurements [9](#field-measurements)](#field-measurements)

[1.3.2 ABL wind tunnels [10](#abl-wind-tunnels)](#abl-wind-tunnels)

[1.4 Synoptic vs non-synoptic winds [10](#synoptic-vs-non-synoptic-winds)](#synoptic-vs-non-synoptic-winds)

[2. Foundations of Computational Wind Engineering \[\~50 pages\] [11](#foundations-of-computational-wind-engineering-50-pages)](#foundations-of-computational-wind-engineering-50-pages)

[2.1 Introduction to Computational Fluid Dynamics [11](#introduction-to-computational-fluid-dynamics)](#introduction-to-computational-fluid-dynamics)

[2.1.1 Modelling turbulent flows [11](#modelling-turbulent-flows)](#modelling-turbulent-flows)

[2.1.2 Numerical methods [11](#numerical-methods)](#numerical-methods)

[2.2 Turbulence modelling [11](#turbulence-modelling)](#turbulence-modelling)

[2.3 Spatial and temporal discretization schemes [12](#spatial-and-temporal-discretization-schemes)](#spatial-and-temporal-discretization-schemes)

[2.4 Boundary conditions [12](#boundary-conditions)](#boundary-conditions)

[2.5 Practical OpenFOAM setups [12](#practical-openfoam-setups)](#practical-openfoam-setups)

[Exercises and example configurations [12](#exercises-and-example-configurations)](#exercises-and-example-configurations)

[3. Turbulence inflow generation \[\~30 pages\] [14](#turbulence-inflow-generation-30-pages)](#turbulence-inflow-generation-30-pages)

[3.1 Velocity time-series generation [14](#velocity-time-series-generation)](#velocity-time-series-generation)

[3.2 Time--space discretization of inflow [14](#timespace-discretization-of-inflow)](#timespace-discretization-of-inflow)

[3.3 Mean and turbulence intensity specification [14](#mean-and-turbulence-intensity-calibration)](#mean-and-turbulence-intensity-calibration)

[Exercises and example configurations [14](#exercises-and-example-configurations-1)](#exercises-and-example-configurations-1)

[4. Environmental Computational Wind Engineering Applications \[\~60 pages\] [15](#environmental-computational-wind-engineering-applications-60-pages)](#environmental-computational-wind-engineering-applications-60-pages)

[4.1 Pedestrian-level winds [15](#pedestrian-level-winds)](#pedestrian-level-winds)

[4.1.1 Case study: AIJ Case D --- high-rise in non-uniform urban block (idealistic) [15](#case-study-aij-case-d-high-rise-in-non-uniform-urban-block-idealistic)](#case-study-aij-case-d-high-rise-in-non-uniform-urban-block-idealistic)

[4.1.2 Case study: Montreal downtown (realistic) [15](#case-study-montreal-downtown-realistic)](#case-study-montreal-downtown-realistic)

[4.2 Pollutant dispersion and natural ventilation [15](#pollutant-dispersion-and-natural-ventilation)](#pollutant-dispersion-and-natural-ventilation)

[4.2.1 Case study: dispersion around an isolated cubic building (simplistic) [16](#case-study-dispersion-around-an-isolated-cubic-building-simplistic)](#case-study-dispersion-around-an-isolated-cubic-building-simplistic)

[4.2.2 Case study: Montreal downtown (realistic) [16](#case-study-montreal-downtown-realistic-1)](#case-study-montreal-downtown-realistic-1)

[4.3 Urban wind energy assessments [16](#urban-wind-energy-assessments)](#urban-wind-energy-assessments)

[4.4 Wind-driven rain [16](#wind-driven-rain)](#wind-driven-rain)

[Exercises and simulation setups [16](#exercises-and-simulation-setups)](#exercises-and-simulation-setups)

[5. Structural Computational Wind Engineering Applications\[\~60 pages\] [18](#structural-computational-wind-engineering-applications60-pages)](#structural-computational-wind-engineering-applications60-pages)

[5.1 Pressure time-series extraction [18](#pressure-time-series-extraction)](#pressure-time-series-extraction)

[5.2 Isolated idealized buildings [18](#isolated-idealized-buildings)](#isolated-idealized-buildings)

[5.2.1 Case study: isolated low-rise building [18](#case-study-isolated-low-rise-building)](#case-study-isolated-low-rise-building)

[5.2.2 Case study: isolated high-rise building [19](#case-study-isolated-high-rise-building)](#case-study-isolated-high-rise-building)

[5.3 Urban idealized configurations [19](#urban-idealized-configurations)](#urban-idealized-configurations)

[5.3.1 Case study: idealized low-rise urban configuration [19](#case-study-idealized-low-rise-urban-configuration)](#case-study-idealized-low-rise-urban-configuration)

[5.4 Urban realistic configurations [19](#urban-realistic-configurations)](#urban-realistic-configurations)

[5.4.1 Case study: realistic urban configuration with high-rise [20](#case-study-realistic-urban-configuration)](#case-study-realistic-urban-configuration)

[Exercises and simulation setups [20](#exercises-and-simulation-setups-1)](#exercises-and-simulation-setups-1)

[6. CWE in Practice: Codes and Standards \[\~40 pages\] [21](#cwe-in-practice-codes-and-standards-40-pages)](#cwe-in-practice-codes-and-standards-40-pages)

[6.1 Current status of codes and standards [21](#current-status-of-codes-and-standards)](#current-status-of-codes-and-standards)

[6.2 Validation and verification guidelines [21](#validation-and-verification-guidelines)](#validation-and-verification-guidelines)

[6.3 Practical recommendations for consultancy [21](#practical-recommendations-for-consultancy)](#practical-recommendations-for-consultancy)

[6.4 Future directions for regulatory integration [22](#future-directions-for-regulatory-integration)](#future-directions-for-regulatory-integration)

# Preface

This preface outlines the scope and teaching motivation behind this textbook, situating it within the author\'s research trajectory in computational wind engineering. The book bridges the gap between academic CWE research and practical application, providing ready-to-use simulation setups alongside theoretical foundations.

\[Target length: \~3 pages\]

# 1. Introduction \[\~20 pages\]

-   Wind is both a resource and a hazard, and quantifying its effects on buildings and their surroundings has been a central endeavour of civil engineering for over half a century.

-   The atmospheric boundary layer is the region of the atmosphere where all wind engineering problems occur, and understanding its structure is a prerequisite for any computational or experimental investigation.

-   This chapter provides the physical background that motivates the computational approaches developed in the subsequent chapters.

-   Material from Wind Course (?)

**Proposed Figure 1**

![](media/media/image2.png){width="3.681012685914261in" height="3.407267060367454in"}

*Global atmospheric circulation*

*Schematic of the global wind circulation patterns showing the trade winds, westerlies, polar easterlies, Hadley, Ferrel and polar cells, and the Coriolis effect on surface winds.*

*Source: Existing figure from v0 manuscript; standard meteorology reference, e.g. Stull (1988), An Introduction to Boundary Layer Meteorology*

## 1.1 Wind characteristics in the Atmospheric Boundary Layer

-   The mean wind speed increases with height following a logarithmic or power-law profile, and the shape of this profile depends on the upstream terrain roughness.

-   Turbulence intensity, integral length scales and power spectral density functions characterise the fluctuating component of the wind and are essential inputs for both wind tunnel and computational simulations.

-   The concept of a fully developed, horizontally homogeneous boundary layer is the theoretical basis for most wind engineering applications, although real ABL conditions often deviate from this idealisation.

-   Standard profiles from codes and standards (e.g., ESDU, ASCE 7, Eurocode 1) are presented and compared, as these form the target conditions for CFD inlet boundary conditions in Chapter 2.

**Proposed Figure 2**

![](media/media/image3.png){width="6.5in" height="2.4409722222222223in"}

*ABL structure schematic*

*Schematic of the atmospheric boundary layer showing the surface layer, Ekman layer and free atmosphere, with typical heights and the region relevant to wind engineering marked.*

*Source: Stull (1988), An Introduction to Boundary Layer Meteorology, Fig. 1.7; also Blocken (2014), J. Wind Eng. Ind. Aerodyn.*

**Proposed Figure 3**

*ABL wind characteristics for open, suburban and urban terrain*

*(a) Mean wind speed profiles, (b) turbulence intensity profiles and (c) integral length scale profiles for Exposures C, B and A as defined in ASCE 49-21, illustrating how terrain roughness governs the incident flow for wind tunnel and computational simulations.*

*Source: ASCE 49-21, Wind Tunnel Testing for Buildings and Other Structures, Figs. 5.1, 5.2 and 5.3*

**Proposed Figure 4**

*Power spectral density of longitudinal velocity fluctuations*

*Target power spectral density function for the longitudinal component of turbulence as specified in ASCE 49-21, with the energy-containing range, inertial subrange and dissipation range annotated to illustrate the scales that RANS averages out versus what LES resolves.*

*Source: ASCE 49-21, Wind Tunnel Testing for Buildings and Other Structures, Section 5 and associated spectral formulation*

## 1.2 Fundamentals of building aerodynamics and wind--structure interaction

-   Flow separation at sharp edges produces regions of high suction on roofs and walls, and the resulting pressure distributions are the primary quantities of interest for structural wind loading.

-   Aerodynamic coefficients (pressure coefficients, force coefficients) are the standard language for communicating wind effects, and their definition and conventions are established here for use throughout the book.

-   Vortex shedding, reattachment and the formation of horseshoe vortices around bluff bodies are introduced as the flow mechanisms that computational methods must resolve or model.

-   The Davenport wind loading chain is presented as the conceptual framework that connects the atmospheric wind climate to the structural response, illustrating the role that each subsequent chapter plays in this chain.

**Proposed Figure 5**

*Flow pattern around a sharp-edged bluff body*

*Annotated plan-view and elevation schematic showing separation, recirculation zone, reattachment, horseshoe vortex and wake region around a rectangular building.*

*Source: Holmes (2015), Wind Loading of Structures, Fig. 4.2; Blocken (2014), Fig. 2; Stathopoulos (1984), J. Struct. Eng.*

**Proposed Figure 6**

*The Davenport wind loading chain and the role of CWE*

*Diagram of the Davenport wind loading chain (wind climate, terrain and topography effects, aerodynamic response, dynamic response, criteria) with an annotation showing which links are addressed computationally in this book and how CWE integrates with experimental and code-based approaches at each stage.*

*Source: Davenport (1982), The interaction of wind and structures; Isyumov (2012), Alan G. Davenport\'s mark on wind engineering, J. Wind Eng. Ind. Aerodyn.; adapted with CWE overlay for this textbook*

**Proposed Figure 7**

*Surface pressure coefficient distribution*

*Diagram showing the definition of Cp and the surface pressure distribution on a rectangular building for a normal wind direction, illustrating windward positive pressures and leeward/roof suctions.*

*Source: Holmes (2015), Wind Loading of Structures, Ch. 4; or standard wind engineering textbook figure*

**Proposed Figure 8**

*Vortex shedding and Strouhal number*

*Time-history of lift coefficient alongside a vortex street visualisation for a square cylinder, illustrating the periodic shedding mechanism and the Strouhal number.*

*Source: Lyn et al. (1995), J. Fluid Mech.; Tamura & Miyagi (1999), J. Wind Eng. Ind. Aerodyn.*

Davenport's chain

## 1.3 Experimental wind engineering

-   Wind tunnel testing and field measurements remain the benchmark against which all computational predictions are validated, and their capabilities and limitations define the scope of what CWE must achieve.

-   The relationship between experimental and computational approaches is complementary, and this book uses experimental data as the reference for all case study validations in Chapters 4 and 5.

### 1.3.1 Field measurements

-   Full-scale data capture the true complexity of the ABL and building interaction, but repeatability is limited because the experimenter has no control over the approaching wind conditions.

-   Notable full-scale experiments (e.g., Silsoe, TTU) have produced reference datasets that remain valuable for validating both wind tunnel and CFD results.

**Proposed Figure 9**

*Full-scale measurement comparison*

*Comparison of full-scale vs. wind tunnel vs. CFD mean pressure coefficients on a simple low-rise building, illustrating the complementary nature and scatter of the three approaches.*

*Source: Richards et al. (2001), Silsoe cube, J. Wind Eng. Ind. Aerodyn.; Levitan & Mehta (1992), TTU building*

### 1.3.2 ABL wind tunnels

-   The principles of similitude require that the ratios of aerodynamic forces are preserved between the model and full scale, and the conditions under which this is achievable are discussed.

-   Wind tunnel data for mean and peak pressures, velocity fields and concentration measurements provide the experimental validation basis for the case studies in Chapters 4 and 5.

-   The ASCE 49-21 standard defines the requirements for boundary layer wind tunnel testing, and its provisions serve as the reference for assessing the quality of experimental data used in this book.

-   Sources of uncertainty in wind tunnel measurements are discussed, as understanding experimental uncertainty is essential for meaningful comparison with CFD predictions.

**Proposed Figure 10**

*ABL wind tunnel schematic*

*Annotated photograph or schematic of a boundary layer wind tunnel showing spires, roughness elements, turntable, test section and measurement instrumentation. The Concordia wind tunnel is recommended.*

*Source: Original photograph (Concordia facility); or Irwin (2008), J. Wind Eng. Ind. Aerodyn.; ASCE 49-21, Fig. 1*

**Proposed Figure 11**

*Similitude requirements*

*Table or diagram showing which dimensionless ratios (Reynolds number, Rossby number, Jensen number) are matched in a typical ABL wind tunnel test and which are relaxed.*

*Source: Cermak (1971), AIAA J.; ASCE 49-21, Section 5; Tieleman (2003), J. Wind Eng. Ind. Aerodyn.*

-   ASCE 49-21

-   Using wind tunnel data: velocities and pressures

-   Validation based on wind tunnels

-   UQ of wind tunnels (?)

## 1.4 Synoptic vs non-synoptic winds

-   Synoptic winds arise from large-scale pressure systems and produce the quasi-stationary ABL profiles assumed in most wind engineering methods, including the CFD approaches presented in this book.

-   Non-synoptic events, such as thunderstorm downbursts and tornadoes, generate transient, non-equilibrium flow fields that challenge the boundary layer assumptions underlying conventional CWE.

-   The scope of this book is limited to synoptic wind conditions, and the reader is directed to the current state-of-the-art for modelling non-synoptic events.

**Proposed Figure 12**

*Synoptic vs. non-synoptic velocity profiles*

*Comparison of velocity profiles for synoptic ABL, thunderstorm downburst and tornado, showing how the conventional log-law profile breaks down for non-synoptic events.*

*Source: Solari (2014), J. Wind Eng. Ind. Aerodyn.; Lombardo et al. (2014); Holmes et al. (2008), Wind and Structures*

# 2. Foundations of Computational Wind Engineering \[\~50 pages\]

-   Computational wind engineering has been recognised as a distinct discipline since the first CWE symposium in Tokyo in 1992, and its development has been driven by advances in both computing hardware and turbulence modelling.

-   The purpose of this chapter is to provide the reader with the theoretical and practical knowledge required in order to set up, run and critically evaluate a CWE simulation using OpenFOAM.

-   The chapter progresses from the governing equations to turbulence modelling, numerical schemes and boundary conditions, concluding with a complete working benchmark case.

-   Material form Modelling Turbulent Flows

## 2.1 Introduction to Computational Fluid Dynamics

-   CFD replaces the continuous Navier-Stokes equations with a system of algebraic equations defined on a discrete computational mesh, and the accuracy of the solution depends on the quality of this discretisation.

-   The two fundamental choices in any CFD simulation are the treatment of turbulence (Section 2.2) and the numerical schemes used for spatial and temporal discretisation (Section 2.3).

### 2.1.1 Modelling turbulent flows

-   The incompressible Navier-Stokes equations for mass and momentum conservation are presented, along with the Reynolds decomposition that separates the mean and fluctuating velocity components.

-   Direct Numerical Simulation (DNS) resolves all scales of turbulence but remains computationally prohibitive for wind engineering problems at practical Reynolds numbers.

-   The closure problem arising from the Reynolds-averaged equations is introduced, motivating the turbulence models discussed in Section 2.2.

-   The filtered equations that form the basis of Large Eddy Simulation (LES) are derived, distinguishing between resolved and sub-grid scale (SGS) contributions.

**Proposed Figure 13**

*Turbulence energy spectrum with DNS, LES and RANS resolution*

*Schematic of the energy spectrum showing which portion each approach (DNS, LES, RANS) resolves versus models, with the filter cut-off for LES marked.*

*Source: Pope (2000), Turbulent Flows, Fig. 13.1; widely adapted in Blocken (2014); Franke et al. (2007), COST 732*

### 2.1.2 Numerical methods

-   The finite volume method discretises the integral form of the conservation equations over control volumes, ensuring that mass, momentum and scalar quantities are conserved at the discrete level.

-   The pressure-velocity coupling problem is explained, and the SIMPLE, PISO and PIMPLE algorithms available in OpenFOAM are described with emphasis on their suitability for steady (RANS) and transient (LES) simulations.

-   The assembly of the linear system and the iterative solvers used in OpenFOAM are introduced, together with practical guidance on convergence criteria and solver tolerances.

**Proposed Figure 14**

*Finite volume discretisation schematic*

*Control volume diagram showing cell-centred values, face fluxes and the relationship between interpolation and conservation at the discrete level.*

*Source: Ferziger & Peric (2002), Computational Methods for Fluid Dynamics, Ch. 4; Versteeg & Malalasekera (2007)*

**Proposed Figure 15**

*SIMPLE/PISO/PIMPLE algorithm flowcharts*

*Flowcharts showing the predictor-corrector loop, pressure equation and velocity correction for the three pressure-velocity coupling algorithms available in OpenFOAM.*

*Source: Patankar & Spalding (1972); Issa (1986), J. Comput. Phys.; Jasak (1996), PhD thesis, Imperial College*

## 2.2 Turbulence modelling

-   RANS models solve for time-averaged quantities and model the entire turbulence spectrum, making them computationally efficient but limited in their ability to capture unsteady flow features.

-   The standard k-epsilon model and its variants (RNG, realisable) are reviewed, along with the well-known issue of excessive turbulence kinetic energy production near the stagnation point of bluff bodies.

-   The k-omega SST model is introduced as an alternative that performs better in the near-wall region and adverse pressure gradient flows.

-   LES resolves the energy-containing eddies directly and models only the small-scale, more universal sub-grid motions, providing a more physically faithful representation of turbulent flows around buildings.

-   The Smagorinsky, dynamic Smagorinsky and WALE sub-grid scale models are described, with guidance on their relative performance for CWE applications.

-   Hybrid RANS-LES approaches (DES, DDES) are reviewed as a compromise for cases where the computational cost of a full LES is prohibitive.

**Proposed Figure 16**

*Stagnation-point anomaly of the standard k-epsilon model*

*Contour plots comparing predicted and measured turbulence kinetic energy around a surface-mounted cube, showing the well-known overproduction of k at the windward face.*

*Source: Murakami (1993), J. Wind Eng. Ind. Aerodyn.; Tominaga et al. (2008), AIJ guidelines*

**Proposed Figure 17**

*RANS vs. LES vs. experiment velocity field comparison*

*Streamlines or velocity vectors at the symmetry plane of a surface-mounted cube, comparing k-epsilon RANS, LES and wind tunnel measurements.*

*Source: Rodi et al. (1997), J. Wind Eng. Ind. Aerodyn.; Tominaga et al. (2008), AIJ guidelines; Lim et al. (2009)*

**Proposed Figure 18**

*Sub-grid scale model concept*

*Schematic showing the LES filter operation on the energy spectrum, with the resolved and modelled (SGS) portions distinguished and the role of the SGS model annotated.*

*Source: Pope (2000), Ch. 13; Sagaut (2006), Large Eddy Simulation for Incompressible Flows, Fig. 1.1*

## 2.3 Spatial and temporal discretization schemes

-   The choice of interpolation scheme for the convective term has a direct impact on both accuracy and stability, and second-order schemes are recommended for CWE applications.

-   First-order upwind schemes introduce excessive numerical diffusion that can mask the physical diffusion of the turbulence model, leading to inaccurate velocity and pressure fields.

-   For LES, central differencing or bounded central schemes are required in order to avoid damping the resolved turbulent fluctuations.

-   Temporal discretisation for LES must satisfy the Courant number criterion, and the relationship between time step, mesh spacing and flow velocity is discussed.

-   Practical guidance on selecting and specifying numerical schemes in the OpenFOAM fvSchemes dictionary is provided.

**Proposed Figure 19**

*Numerical diffusion illustration*

*Side-by-side comparison of scalar transport using first-order upwind vs. second-order schemes, showing how upwind smears gradients and why this matters for CWE accuracy.*

*Source: Versteeg & Malalasekera (2007); Ferziger & Peric (2002); Franke et al. (2007), COST 732*

**Proposed Figure 20**

*CFL number and time-step diagram*

*Schematic showing the relationship between mesh spacing, local velocity and the Courant number constraint for LES temporal discretisation.*

*Source: Original schematic; conceptual basis in Ferziger & Peric (2002); practical guidance in Blocken (2015), Build. Environ.*

## 2.4 Boundary conditions

-   The inlet boundary condition defines the approaching ABL profile and is the single most critical boundary condition for any CWE simulation.

-   For RANS simulations, the inlet profiles of Richards and Hoxey (1993) are presented, along with the well-known issue of ABL profile degradation within the computational domain and the modifications proposed to address it.

-   For LES, the inlet must supply time-varying, spatially correlated turbulent velocity fluctuations that reproduce the target spectral content and integral length scales of the ABL.

-   Various inflow generation techniques are reviewed, including precursor domain methods, synthetic turbulence generators and recycling approaches, establishing the context for the Dynamic Terrain method presented in Chapter 3.

-   The specification of ground, building surface, lateral, top and outlet boundary conditions is discussed, with emphasis on avoiding artificial acceleration or flow distortion.

**Proposed Figure 21**

*Richards and Hoxey ABL profiles and degradation*

*Inlet profiles of U(z), k(z) and epsilon(z) for RANS alongside downstream profiles showing the well-known profile degradation problem within the computational domain.*

*Source: Richards & Hoxey (1993), J. Wind Eng. Ind. Aerodyn.; Blocken et al. (2007), Atmos. Environ.; Hargreaves & Wright (2007)*

**Proposed Figure 22**

*CWE computational domain with boundary condition types*

*Schematic of a typical CWE domain with all boundary condition types labelled: inlet (ABL profile), outlet (zero gradient), ground (rough wall), top (slip), lateral (symmetry/periodic) and building surfaces (no-slip).*

*Source: Franke et al. (2007), COST 732 Best Practice Guideline, Fig. 3; Tominaga et al. (2008), AIJ guidelines, Fig. 2*

**Proposed Figure 23**

*Classification of LES inflow generation methods*

*Diagram classifying LES inflow techniques into precursor domain, recycling, synthetic (spectral, digital filter, vortex) and the Dynamic Terrain approach, with a forward reference to Chapter 3.*

*Source: Tabor & Baba-Ahmadi (2010), Computers & Fluids; Wu (2017), J. Wind Eng. Ind. Aerodyn.; Potsis & Stathopoulos (2024, 2025)*

## 2.5 Practical OpenFOAM setups

This section introduces the OpenFOAM case directory structure (system, constant, 0), the mesh generation workflow using blockMesh and snappyHexMesh, and the configuration of solvers and runtime controls. A complete benchmark case --- an empty-domain ABL equilibrium simulation --- is provided as the first hands-on exercise.

The standard OpenFOAM case directory structure (system, constant, 0 folders) is explained, and the role of each configuration file is described.

Mesh generation using blockMesh for simple geometries and snappyHexMesh for complex building configurations is demonstrated step by step.

The selection of solvers (simpleFoam for steady RANS, pimpleFoam for transient LES) and the configuration of runtime controls are covered.

A complete benchmark case of an empty-domain ABL equilibrium simulation is provided as the first hands-on exercise, allowing the reader to verify that the inlet profiles are maintained throughout the domain before introducing any buildings.

This benchmark serves as the foundation for all subsequent case studies in the book and establishes the baseline computational set-up.

**Proposed Figure 24**

*OpenFOAM case directory tree*

*Diagram of the standard OpenFOAM case directory structure showing system/, constant/ and 0/ folders with the key configuration files (controlDict, fvSchemes, fvSolution, boundary conditions) annotated.*

*Source: Original schematic; consistent with OpenFOAM User Guide and Greenshields (2015)*

**Proposed Figure 25**

*blockMesh and snappyHexMesh workflow*

*Step-by-step illustration of mesh generation from a simple background blockMesh through snappyHexMesh surface-based refinement and layer addition, with cell counts and quality checks annotated.*

*Source: Original schematic; also demonstrated in Blocken (2015), Build. Environ.; Franke et al. (2007)*

**Proposed Figure 26**

*Empty-domain ABL benchmark results*

*Inlet vs. outlet profiles of U(z), k(z) and epsilon(z) (or turbulence intensity) on the same plot, demonstrating equilibrium maintenance across the computational domain.*

*Source: Richards & Hoxey (1993); Blocken et al. (2007); Yang et al. (2009), J. Wind Eng. Ind. Aerodyn.; or original results from book OpenFOAM case*

## Exercises and example configurations

This Chapter includes exercises and case studies of how to et up a RANS and LES in OpenFOAM. Details of all files are included and exercises that target to connect the theoretical knowledge of the solution algorithm with real code changes.

The exercises guide the reader through setting up both a RANS and an LES simulation from scratch, including mesh generation, boundary condition specification and post-processing of results.

Each exercise connects the theoretical concepts of the solution algorithm to specific entries in the OpenFOAM configuration files, so that the reader understands the relationship between the mathematics and the code.

# 3. Turbulence inflow generation \[\~30 pages\]

*This chapter describes the main methodology that will be used through the case studies of the book in order to model the boundary conditions of the onflow in LES. The so-called Dynamic Terrain approach is described in three steps: (1) Source of velocity time series, (2) Time and space discretization of the inflow and (3) calibration of mean and turbulence intensity profiles*

## 3.1 Velocity time-series generation

## 3.2 Time--space discretization of inflow

## 3.3 Mean and turbulence intensity calibration

## Exercises and example configurations

This Chapter includes exercises and case studies of how to et up LES-DT for an empty computational domain and validated/parametrise systematically the inflow and incident flow. The set ups will be used for all the remaining case studies of the book, but with buildings presented.

# 

# 4. Environmental Computational Wind Engineering Applications \[\~60 pages\]

*This chapter applies the CFD foundations from Chapter 2 to environmental wind engineering problems: pedestrian-level wind comfort and pollutant dispersion in urban environments, while a review is given on urban wind energy potential applications. Each application is illustrated with either a simplistic (isolated building), idealistic (building blocks) or a realistic case study (real urban configuration), based on the available experimental data that are used for validation.*

## 4.1 Pedestrian-level winds

Pedestrian-level wind assessment is one of the most common applications of CWE in both research and consultancy practice, aiming to predict wind speeds at 1.5--2.0 m height in urban environments. This section presents two case studies of increasing complexity, validated against the AIJ benchmark wind tunnel database.

### 4.1.1 Case study: AIJ Case D --- high-rise in non-uniform urban block (idealistic)

The AIJ Case D benchmark introduces a tall building into a heterogeneous low-rise neighbourhood, creating strong downwash and corner acceleration effects that challenge RANS turbulence models. This case study used LES-DT predictions via Dynamic Terrain inflow methodology, validated against AIJ wind tunnel data.

### 4.1.2 Case study: Montreal downtown (realistic)

Concordia wind tunnel benchmark of a realistic configuration of 900 m x 900 m.

## 4.2 Pollutant dispersion and natural ventilation 

Pollutant dispersion in urban environments is governed by the complex interaction between turbulent flow structures and scalar transport, making it one of the most demanding applications for CWE. This section presents two validated case studies based on the published work of Tominaga and Stathopoulos, progressing from an isolated source to a three-dimensional street canyon configuration.

### 4.2.1 Case study: dispersion around an isolated cubic building (simplistic)

This case study reproduces the configuration of Tominaga and Stathopoulos (2010): a rooftop stack emission on an isolated cube, comparing RANS (RNG k-ε) and LES predictions of the concentration field against wind tunnel measurements. The setup demonstrates passive scalar transport in OpenFOAM, Schmidt number sensitivity, and the limitations of gradient-diffusion assumptions in RANS for recirculation-dominated flows.

### 4.2.2 Case study: Montreal downtown (realistic)

Dispersion and natural ventilation or realistic urban configuration

## 4.3 Urban wind energy assessments

Urban wind energy assessment uses CWE to identify locations of enhanced wind speed and acceptable turbulence intensity for the siting of small-scale wind turbines on or near buildings. This section reviews the methodology, discusses the limitations of RANS-based approaches for this application, and provides practical guidance on interpreting acceleration and turbulence maps.

## 4.4 Wind-driven rain

## Exercises and simulation setups

This section provides ready-to-use OpenFOAM case directories for each case study presented in this chapter, along with guided exercises covering mesh sensitivity, turbulence model comparison, and post-processing of pedestrian comfort criteria and concentration fields.

Each case is designed to run on a modern workstation within a few hours for RANS and some days for LES.

**\
**

# 5. Structural Computational Wind Engineering Applications\[\~60 pages\]

This chapter addresses the use of LES for predicting wind-induced pressures and loads on buildings, the most demanding application of CWE in terms of accuracy, resolution, and computational cost. All case studies employ the Dynamic Terrain (DT) methodology for incident flow generation, validated against wind tunnel pressure measurements. Similar format is selected for the case studies; simplistic, idealistic and realistic.

## 5.1 Pressure time-series extraction

Extracting pressure time series from LES requires careful attention to sampling frequency, spatial resolution, and statistical convergence to produce reliable mean, RMS, and peak pressure coefficients. This section discusses the post-processing workflow from raw LES output to engineering pressure coefficients, including the treatment of peak estimation (Cook--Mayne, Lieblein BLUE) and the definition of adequate simulation duration.

## 5.2 Isolated idealized buildings

Isolated buildings in an ABL flow represent the fundamental validation benchmark for structural CWE, allowing direct comparison with extensive wind tunnel databases without the confounding effects of surrounding structures. This section presents two case studies: a low-rise and a high-rise building, both using the DT method.

### 5.2.1 Case study: isolated low-rise building

This case study applies the DT-LES methodology to a flat-roof low-rise building, validating mean, RMS, and peak pressure coefficients against the TPU, NIST, and Concordia wind tunnel databases across multiple wind directions. The results demonstrate the ability of DT-generated inflow to reproduce the correct pressure distributions, including the critical suction peaks near roof edges and corners.

### 5.2.2 Case study: isolated high-rise building

This case study extends the DT methodology to a tall building configuration, where the interaction between the approach flow and the building produces strong horseshoe vortices, downwash, and vortex shedding from the lateral faces. The validation against wind tunnel data demonstrates the sensitivity of high-rise pressure distributions to inflow turbulence characteristics, particularly the integral length scale and lateral coherence.

## 5.3 Urban idealized configurations

When a target building is surrounded by neighbouring structures, the incident flow is modified by wake interactions, channelling effects, and turbulence augmentation that can significantly alter the pressure distribution compared to the isolated case. This section presents an idealized low-rise urban configuration to demonstrate these interference effects within a controlled, reproducible framework.

### 5.3.1 Case study: idealized low-rise urban configuration

This case study places a target low-rise building within an array of surrounding structures, using the DT method to generate the incident flow for the full urban domain. The validation against wind tunnel measurements quantifies the interference effects on roof pressures and demonstrates both the shielding and amplification mechanisms produced by different relative building positions.

## 5.4 Urban realistic configurations

Realistic urban configurations represent the ultimate validation challenge for structural CWE, combining complex geometry, multiple interference sources, and approach flow conditions that cannot be reduced to idealised parameters. This section presents the capstone case study of the book: a real urban site with a high-rise building, validated against an ongoing wind tunnel campaign.

### 5.4.1 Case study: realistic urban configuration 

This case study applies the full DT-LES workflow to a real urban site featuring a high-rise building surrounded by the actual built environment, with the validation wind tunnel data obtained from the current Concordia University experimental campaign. The case demonstrates the complete CWE workflow from geometry acquisition through meshing, simulation, and engineering assessment, serving as a template for consultancy-level applications, by using guidelines that will de discussed in Chapter 5.

## Exercises and simulation setups

This section synthesises the methodological lessons from all four case studies, providing a unified checklist for LES-based structural CWE covering mesh design, inflow specification, time-step control, convergence monitoring, and statistical post-processing.

All OpenFOAM case directories are provided as downloadable supplementary material.

Exercises will focus on parametric studies and numerical solution mitigation strategies.

# 6. CWE in Practice: Codes and Standards \[\~40 pages\]

This chapter addresses the practical implementation of CWE in consultancy and regulatory contexts, covering the current state of codes and standards, verification and validation protocols, and recommendations for professional practice. No new simulations are presented; instead, the chapter draws on the case study results from Chapters 3 and 4 to illustrate practical V&V workflows. The newly released ASCE pre-standard will be central for this Chapter.

## 6.1 Current status of codes and standards

The adoption of CWE in building codes and standards remains limited compared to wind tunnel testing, though significant progress has been made through initiatives such as the AIJ guidelines, the COST 732 model evaluation protocol, and the forthcoming revision of ASCE 49. This section reviews the current regulatory landscape, identifying what is accepted, what is emerging, and what gaps remain between research capabilities and codified practice.

## 6.2 Validation and verification guidelines

Verification confirms that the equations are solved correctly (code verification, solution verification, grid convergence), while validation confirms that the correct equations are being solved by comparing predictions against experimental measurements. This section provides structured V&V protocols for both RANS and LES setups, drawing on the validation metrics (hit rate, FAC2, fractional bias) demonstrated across all case studies in Chapters 3 and 4.

## 6.3 Practical recommendations for consultancy

This section translates the academic validation framework into actionable guidance for CWE practitioners, covering project scoping, turbulence model selection, mesh design rules of thumb, result reporting, and quality assurance procedures. The recommendations distinguish between RANS-based environmental assessments (pedestrian wind, dispersion) and LES-based structural assessments (pressure coefficients, wind loads), providing separate checklists for each. The "performance-based" approach of the ASCE pre-standard will be discussed and put in realistic terms for practitioners.

## 6.4 Future directions for regulatory integration

The path toward wider acceptance of CWE in building codes requires standardised validation benchmarks, open-access simulation databases, and training programmes that bridge the gap between CFD expertise and wind engineering judgement. This section discusses the ongoing efforts and remaining challenges and positions the case studies and OpenFOAM setups provided in this book as a contribution toward that goal. This subsection will be more positioning from the authors view of how CWE can potentially be applied in the future.
