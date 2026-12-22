::: {custom-style="Title"}
Next-Generation ABL Wind Tunnel: Robotics-Integrated Autonomous Experimentation and Data-Assimilated 3D Wind Twin
:::

# Objective 1: Strengthen researchers' ability to excel and compete internationally

## 1. Research

### 1.1 Research program, innovative aspects and breakthrough potential

**Context.** Buildings and cities in the atmospheric boundary layer (ABL) are exposed to wind, and design criteria need to be addressed in order to establish safe and economical structures and comfortable, healthy outdoor environments. Since the model law of Jensen (1958) and the statistical framework of Davenport (1961), the ABL wind tunnel has been the reference tool of wind engineering, and the wind provisions of the National Building Code of Canada (NRC, 2020) and of ASCE 7 (ASCE, 2022) rest largely on wind tunnel data. Also, wind tunnel experiments are the main source of validation data for computational wind engineering (CWE), which has grown into a practical design tool over the last three decades (Stathopoulos, 1997; Blocken, 2014). For example, pedestrian-level wind comfort assessments rely on wind tunnel and CFD studies whose accuracy depends directly on the quality of the experimental reference (Blocken et al., 2016), while near-field pollutant dispersion models still lack systematic experimental datasets over realistic urban geometries (Tominaga and Stathopoulos, 2013).

**The gap.** Although the questions asked of wind tunnels have changed, the way experiments are conducted has changed little. From the team's perspective, three shortcomings limit current ABL facilities. First, the target inflow is obtained through manual iterations of spires, barriers and roughness fetch, which is slow, operator-dependent and unable to reproduce transient non-synoptic events, such as the downbursts and gust fronts described by Fujita (1985), which are becoming more relevant for design conditions because climate change is projected to increase the frequency and intensity of severe convective environments (Diffenbaugh et al., 2013; Solari, 2020), and severe convective storms in Canada are already more frequent than historical records suggest (Sills et al., 2020). Second, measurements are acquired point by point with manually positioned probes, so that a comprehensive survey of a single urban configuration requires weeks of operator time. Third, the resulting datasets are case-specific and too small in order to validate CWE models systematically or to train generalisable data-driven models, which require thousands of consistent and well-documented cases. This inspired the proposed platform.

**The proposed research program.** The project transforms the Concordia ABL wind tunnel, the first dedicated ABL facility in Québec and one of very few in Canadian universities, into a Robotics-Integrated Autonomous (RIA) research platform with a continuously growing Data-Assimilated Wind Twin (DAWT). The research program rests on three interconnected pillars (Figure 1).

![Figure 1. The four modules of the proposed platform and their location in the Concordia ABL wind tunnel.](fig_modules.png){width=6in}

*Pillar 1: Advanced atmospheric simulation.* A programmable active grid of 100 independently actuated flaps and 72 motorized roughness elements, governed by continuous feedback from five multi-hole probes, will converge autonomously toward prescribed profiles of mean velocity, turbulence intensity, integral length scale and spectra, corresponding to the exposure categories of building codes or to field-measured datasets. Active grids have been used to generate large-scale turbulence since the work of Makita (1991); the novelty here is their combination with a motorized roughness fetch under closed-loop control, and the use of spatially and temporally varying flap patterns in order to generate transient gust signatures representative of downbursts and gust fronts.

*Pillar 2: Robotics-integrated autonomous experimentation.* Two six-axis robotic arms will position high-precision 14-hole probes throughout the measurement volume. Active learning (Settles, 2009) will select the most informative measurement locations given the current state of knowledge, and reinforcement learning (Sutton and Barto, 2018) will optimise the facility settings toward prescribed experimental objectives, while machine-vision cameras verify positioning and prevent collisions. Autonomous laboratories have transformed experimentation in chemistry and materials science (e.g., Burger et al., 2020); to the best of the team's knowledge, this concept has not yet been applied to ABL wind engineering.

*Pillar 3: Data-Assimilated Wind Twin.* The multi-sensor observations, namely the monitoring probes, the robotic 14-hole probes, the ProCAP three-dimensional mean velocity maps and the multi-view smoke imagery, will be assimilated into physically consistent three-dimensional reconstructions of each tested scenario. Neural-field methods, such as neural radiance fields (Mildenhall et al., 2020) and physics-informed reconstruction of velocity from flow visualisation (Raissi et al., 2020), make this assimilation feasible today. Each reconstruction is stored with its full metadata (inflow, morphology, stratification), so that the DAWT grows with every experiment into a persistent, queryable and expandable research resource.

**Research themes.** The pillars support five research themes of the team.

*Theme A: Structural wind engineering and code development (Wang, Stathopoulos, Doudak).* High-resolution wind loading datasets on buildings under conventional and extreme wind scenarios, in order to examine the adequacy of code provisions for exposure, shielding and non-synoptic events, including for mass timber and low-rise buildings. [Add 2 to 3 specific objectives.]

*Theme B: Environmental wind engineering and urban microclimate (Wang, Ge, Snaiki, Qi).* Systematic investigation of pedestrian-level wind comfort, natural ventilation of buildings and street canyons, pollutant dispersion and urban heat island dynamics under stable, neutral and unstable stratification simulated with helium injection. [Add 2 to 3 specific objectives.]

*Theme C: Urban turbulence and data assimilation (Wang, Stathopoulos, Poullis).* Fundamental study of urban turbulence structure and development of neural-field methods that reconstruct continuous velocity and concentration fields from sparse probes and multi-view smoke images; generation of validation datasets for CWE models used by the team and by the wider community. [Add 2 to 3 specific objectives.]

*Theme D: Extreme wind modelling (Stathopoulos, Romanic).* Reproduction of downburst outflows and gust fronts in an ABL environment and quantification of their interaction with urban roughness and building loads. [Add 2 to 3 specific objectives.]

*Theme E: Autonomous systems and AI in physical experiments (Hernandez-Garcia, Wong).* The facility as a testbed for reinforcement learning, active learning and multi-robot coordination under real physical noise, delays and safety constraints, which simulated environments cannot reproduce. [Add 2 to 3 specific objectives.]

**Breakthrough potential.** Three outcomes would represent clear advances at the international level. First, the first experimental database of urban wind fields that spans hundreds of systematically varied morphologies and inflow conditions, which would allow CWE and data-driven models to be validated and trained across, rather than within, configurations. Second, closed-loop reproduction of non-synoptic events within an ABL tunnel, which would make downburst loading accessible to routine testing. Third, a demonstration that autonomous experimentation can reduce the cost of a full wind tunnel campaign by [one order of magnitude, quantify] while improving repeatability.

**National and international positioning.** Table 1 compares the proposed platform with every publicly documented non-commercial wind tunnel in Canada that has been used for boundary layer or building aerodynamics research, and with representative facilities in Europe and China that offer at least one advanced capability relevant to the four proposed modules. No existing facility, in Canada or internationally, combines programmable atmospheric simulation, full-field flow visualization, robotic autonomous sensing and a persistent data twin. The proposed platform fills this gap.

Table 1. Capability of the four proposed modules at non-commercial facilities used for boundary layer and building aerodynamics research (● available, ◐ partial, ○ not available). Sources are official facility pages; see notes.

| Facility | Advanced atmospheric simulation | Flow visualization | Robotic sensing | Computation and data twin |
|:--------------------------|:-----:|:-----:|:-----:|:-----:|
| **Concordia (proposed)** | ● | ● | ● | ● |
| Concordia (current) | ○ | ○ | ○ | ○ |
| *Canada* | | | | |
| Western BLWTL | ○ | ◐ | ○ | ○ |
| WindEEE Dome (Western) | ◐ | ◐ | ○ | ○ |
| NRC 9 m, Ottawa | ○ | ○ | ○ | ○ |
| UBC BLWT (offline) | ○ | ○ | ○ | ○ |
| U. of Windsor BLWT | ○ | ○ | ○ | ○ |
| *Europe* | | | | |
| Oldenburg/ForWind, Germany | ◐ | ◐ | ○ | ○ |
| Surrey EnFlo, UK | ◐ | ◐ | ◐ | ○ |
| PoliMi GVPM, Italy | ◐ | ○ | ○ | ○ |
| *United States* | | | | |
| UF NHERI BLWT | ◐ | ◐ | ◐ | ○ |
| FIU Wall of Wind | ○ | ○ | ○ | ○ |
| *China* | | | | |
| SWJTU XNJD-3 | ○ | ○ | ○ | ○ |

*M1: Programmable active grid and motorized roughness under closed-loop control; non-synoptic event reproduction; thermal stratification (helium injection). M2: ProCAP three-component velocimetry, multi-view smoke imaging, cameras. M3: Six-axis robotic arms with 14-hole probes; machine-vision collision avoidance; active-learning point selection. M4: Dedicated GPU server for real-time control, neural-field reconstruction and persistent Data-Assimilated Wind Twin (DAWT).*

*Notes on Canadian facilities. Western's BLWTL (BLWT 1, 2.4 m × 2.5 m, 55 km/h, 1965; BLWT 2, high-speed 3.4 m × 2.5 m, 100 km/h, 1984) has PIV, LDA and 2,048-channel pressure scanning (M2 ◐); Carleton University accesses the same facility through a collaboration (blwtl.ca). The WindEEE Dome operates 106 real-time-controlled fans that reproduce tornadoes (EF0 to EF3) and downbursts with or without background ABL flow (M1 ◐), and has PIV, PTV and smoke visualization (M2 ◐); however, it has no active grid or motorized roughness for closed-loop ABL profile control (windeee.ca; CFI Navigator). The NRC 9 m × 9 m closed-circuit tunnel in Ottawa (up to 200 km/h) has five-hole probes, cobra probes and wake survey rakes; its primary use is automotive aerodynamics, though ABL simulations have been conducted for the wind engineering community (nrc.canada.ca). UBC's open-circuit tunnel (2.5 m × 1.6 m, 3 to 20 m/s) is currently offline indefinitely for repairs (mech.ubc.ca). The University of Windsor operates a suction-type tunnel (1.8 m × 1.8 m, 15 m/s) for pedestrian wind, snow drifting and building pressure studies (navigator.innovation.ca). No other university ABL wind tunnel was identified in Quebec or elsewhere in Canada.*

*Notes on international facilities. The Oldenburg/ForWind large turbulent wind tunnel (3 m × 3 m outlet, 30 m closed test section, up to 30 m/s) has an active grid of 80 individually controlled shafts with about 1,000 wings that generates tunable turbulence and gusts (M1 ◐), and stereo PIV (M2 ◐); it has no motorized roughness or closed-loop ABL profile convergence (fvwe.uni-oldenburg.de; uol.de/en/twist). The University of Surrey EnFlo meteorological tunnel (20 m × 3.5 m × 1.5 m, 0.5 to 5 m/s) has heated and cooled floor, walls and inlet to simulate stable and convective stratification (M1 ◐), stereo PIV (M2 ◐), and two three-dimensional computer-controlled traversing gears with fully automated operation enabling prolonged unmanned campaigns (M3 ◐); it has no active grid (surrey.ac.uk; nwtf.ac.uk). The Politecnico di Milano GVPM boundary layer section (13.84 m × 3.84 m × 35 m, up to 16 m/s, 13 m turntable) uses upstream active or passive turbulence generators (M1 ◐); its instrumentation subpages list flow and pressure measurement systems (windtunnel.polimi.it). The University of Florida NHERI BLWT (6 m × 3 m × 40 m) has a reconfigurable "Terraformer" roughness array that generates terrain conditions in under 90 seconds (M1 ◐), 2 kHz PIV with an automated gantry and 20 seeder ports (M2 ◐), and an instrumentation gantry that traverses preset paths across the tunnel cross-section with cobra probes and a 512-channel pressure system (M3 ◐); however, neither the roughness nor the gantry operates under closed-loop feedback (designsafe-ci.org; Frontiers Built Environ. 2020). The FIU NHERI Wall of Wind is an open-jet facility driven by twelve 700 HP fans reaching Category 5 hurricane speeds (157 mph) with wind-driven rain simulation at scales up to 1:50; its flow management device shapes ABL profiles but is not programmable or closed-loop (fiu.designsafe-ci.org). The SWJTU XNJD-3 tunnel (22.5 m × 4.5 m × 36 m, 1 to 16.5 m/s, built 2008) has the largest cross-section of any boundary layer wind tunnel; its published instrumentation includes cobra probes, pressure scanners and force balances, with no advanced capabilities matching the four modules (civil.swjtu.edu.cn).*

### 1.2 Approach, methodology and key challenges

**Pillar 1 methodology.** Target states will be defined from the exposure categories of the NBCC and ASCE 7 and from field-measured profiles, in terms of mean velocity, turbulence intensity, integral length scale and the spectral content of the three velocity components, compared with the von Kármán spectrum. The control will be staged in order to make the 172-dimensional actuation problem tractable. First, an initial roughness configuration will be obtained from morphometric relations between element height, density and aerodynamic roughness length (e.g., Macdonald et al., 1998), and an initial grid pattern from a calibration map measured during commissioning. Second, the configuration will be refined by reinforcement learning or Bayesian optimisation over a reduced parametrisation (groups of flaps and rows of prisms), with the five monitoring probes providing the reward at each iteration. A target will be considered reached when the profiles fall within [x %] of the target at the reference heights, a margin consistent with the variability among wind tunnel facilities (Fritz et al., 2008; Holmes and Tse, 2014). For non-synoptic events, time-varying flap programs will be identified in order to reproduce the ramp-up and decay of measured downburst and gust front time histories (e.g., Burlando et al., 2017), building on the downburst and ABL interaction experiments of Romanic and Hangan (2020).

**Pillar 2 methodology.** Each campaign will begin from a verified inflow (Pillar 1). The active learning algorithm will maintain a probabilistic surrogate of the measured field (e.g., Gaussian process or ensemble model) and select the next measurement points where the expected information gain is highest, subject to the reachability and collision constraints of the two arms, which are checked with the camera system. One arm can remain stationary as a reference while the other traverses. The autonomous campaigns will be validated against conventional manual traverses on a benchmark configuration already existing in the wind tunnel of a real urban configuration (Potsis et al., 2026), with differences required to remain within the repeatability of the manual measurements.

**Pillar 3 methodology.** For each scenario, the probe data provide accurate but sparse velocity statistics, ProCAP provides dense mean velocity maps, and the smoke images provide dense but indirect information on the flow. A neural field will represent the velocity and concentration fields continuously in space and will be trained to match all observations at once, with the governing equations used as soft constraints (Raissi et al., 2020). The reconstruction will be validated by leaving out a subset of probe measurements. Each validated reconstruction is then archived in the DAWT with its inflow, morphology and stratification metadata.

**Implementation schedule.** The implementation is planned over three years from the funding decision (Table 2).

Table 2. Implementation schedule.

| Activity | Year 1 | Year 2 | Year 3 |
|:---------------------------------------------------|:--------:|:--------:|:--------:|
| Procurement, renovation of EV.S3-311 | ● | | |
| Installation and commissioning of Modules 1 and 4 | ● | ○ | |
| Installation of Modules 2 and 3; integration | ○ | ● | |
| Closed-loop inflow convergence (Pillar 1) | | ● | ○ |
| Autonomous campaigns and validation (Pillar 2) | | ○ | ● |
| First public DAWT release (Pillar 3) | | | ● |

**Key challenges and mitigation.** Table 3 summarises the main technical risks and how the team will overcome them.

Table 3. Key challenges and mitigation.

| Challenge | Mitigation |
|:-------------------------------------|:------------------------------------------------------------------|
| Convergence of 172 actuators toward a target profile | Staged control (morphometric initial state, then learning on a reduced parametrisation); fixed configurations retained as fall-back |
| Aerodynamic interference of the arms and probes | Arms mounted at the downstream exit of the test section; interference quantified during commissioning against fixed reference probes |
| Robot vibration contaminating turbulence statistics | Settling time before acquisition; comparison with a stationary arm; vibration monitoring |
| Safe unattended operation | Five cameras for collision avoidance; software interlocks and emergency stop; operating procedures approved by Concordia Environmental Health and Safety |
| Use of helium and heavy smoke | Ventilated cylinder enclosure, existing cylinder racks and Concordia compressed gas protocols; smoke tests under exhaust |
| Integration of heterogeneous hardware | Dedicated software and integration budget; vendor-supported interfaces; staged commissioning module by module |

### 1.3 Equity, diversity and inclusion in the research design

Exposure to wind discomfort, heat and air pollution in cities is not shared equally. Older adults, people with reduced mobility, outdoor workers and residents of dense neighbourhoods with little vegetation are more affected by strong winds and heat (Jordan et al., 2008; Reid et al., 2009), and pedestrian comfort criteria were derived from limited populations (Hunt et al., 1976; Janssen et al., 2013). The research design addresses this in four ways. First, the urban morphologies tested in Theme B will include neighbourhoods with high social vulnerability to heat and wind, selected with municipal partners [name], rather than only generic or high-income downtown configurations. Second, the sensitivity of comfort and safety assessments to the criteria adopted for different user groups will be examined explicitly. Third, the active learning strategy will document how configurations are selected, in order to avoid datasets biased toward common morphologies and to make the coverage of the DAWT transparent. Fourth, open access to the DAWT will allow researchers at institutions without a wind tunnel, including smaller institutions, to conduct wind engineering research. Sex and gender considerations do not apply directly to the physical measurements; however, they are considered where human comfort criteria are involved (Karjalainen, 2012; Kingma and van Marken Lichtenbelt, 2015).

## 2. Team

### 2.1 Experience, expertise and roles

The team was assembled so that each pillar is led by members with the necessary expertise, and so that established leaders in wind engineering work alongside early-career researchers in robotics, computer vision and machine learning (Table 4). The team leaders have co-supervised [N] students together and lead the existing wind engineering laboratory [verify].

**Prof. Theodore Stathopoulos** (Professor, Concordia, Building, Civil and Environmental Engineering; team leader) leads Themes A, C and D. After his PhD at the University of Western Ontario, he joined Concordia in 1979 and co-founded the Building Aerodynamics Laboratory, which houses the wind tunnel upgraded by this project. His modelling of wind load effects on low-rise buildings forms the basis of the wind design of low-rise buildings in the NBCC. His contributions to wind engineering and CWE have been recognised with the Alan G. Davenport Medal of the International Association for Wind Engineering (2012), an honorary doctorate from Eindhoven University of Technology (2015), Fellowship of the Institution of Civil Engineers (2016) and the Honoris Genius award of the Ordre des ingénieurs du Québec (2020). Also, he has served as Editor of the Journal of Wind Engineering and Industrial Aerodynamics. [Add code committee roles.]

**Prof. Liangzhu (Leon) Wang** (Professor and Associate Director of the Centre for Zero Energy Building Studies, Concordia, Building, Civil and Environmental Engineering; team leader) leads Themes B and C and the development of the DAWT. After his PhD at Purdue University (2007) and postdoctoral research at the US National Institute of Standards and Technology, he has developed urban microclimate, ventilation and CFD models, including the multi-GPU CityFFD solver for urban microclimate simulations. He has published over 240 papers and led over $16 million in research funding, about one third of it from industry. He is a Fellow of ASHRAE and of the International Building Performance Simulation Association, and has held editorial roles for various journals, including Energy and Buildings and Science and Technology for the Built Environment.

**Prof. Ghasan Doudak** (Professor, University of Ottawa, Civil Engineering) contributes to Theme A on the wind response of timber and hybrid buildings. Before joining the University of Ottawa, he was a manager at the Canadian Wood Council, where he contributed to the development of codes, standards and design tools for wood structures. His research on timber buildings under extreme loads has generated field and wind tunnel data used to assess existing building codes, and has shaped Canadian provisions for wind-, seismic- and blast-resistant timber design, including the CSA S850 blast design standard. He already collaborates with researchers at Concordia and McGill.

**Prof. Hua Ge** (Professor and Concordia University Research Chair, Tier II, in high-performance building envelopes for climate-resilient buildings, Concordia, Building, Civil and Environmental Engineering) contributes to Theme B on wind-driven rain, the hygrothermal performance of building envelopes and the effects of urban microclimate on buildings. She directed the Building Science Centre of Excellence at the British Columbia Institute of Technology (2004 to 2009) before joining Concordia in 2012. Her expertise combines large-scale laboratory testing, field monitoring and CFD in order to quantify wind-driven rain loads, including their change under climate change, and she is a member of ASHRAE Technical Committee 4.4.

**Prof. Reda Snaiki** (Professor, ÉTS, Département de génie de la construction; early-career, PhD 2020, University at Buffalo) contributes to Themes B and D with physics-informed machine learning for wind hazards. His work includes knowledge-enhanced deep learning models of hurricane and extratropical cyclone winds, a hybrid analytical and physics-informed graph neural network model of tornado wind fields (2026), multiresolution dynamic mode decomposition for the reconstruction of wind pressures around buildings (2024), and a review of machine learning applications in wind engineering (2022).

**Prof. Dahai Qi** (Associate Professor, Université de Sherbrooke, Department of Civil and Building Engineering, since 2023; Assistant Professor from 2018) contributes to Theme B on building ventilation, smoke control and fire safety. His recent work addresses urban microclimates in building performance simulation for climate resilience (2026) and the effect of trees on street canyon microclimate, and he leads funded research on wildfire-resilient building ventilation systems. His experience with smoke and buoyant plumes is directly relevant to the smoke and helium capabilities of Module 2.

**Prof. Charalambos Poullis** (Professor, Concordia, Computer Science and Software Engineering, since 2015) leads the neural-field reconstruction of Theme C. His research bridges computer vision and computer graphics, with a focus on 3D reconstruction, segmentation and feature extraction from large-scale geospatial data and from underwater environments with difficult lighting, and he has led European Union funded projects on 3D reconstruction. This experience transfers directly to the reconstruction of smoke fields from multi-view images under the low-light conditions of flow visualisation. He directs the Immersive and Creative Technologies Lab at Concordia [verify current name].

**Prof. Djordje Romanic** (Associate Professor, McGill, Atmospheric and Oceanic Sciences) leads Theme D. His group studies thunderstorm winds, downbursts and tornadoes, urban boundary layers and wind energy, combining analytical models, numerical modelling and wind tunnel experiments. He developed the first analytical model of the nonlinear interaction between ABL and downburst winds, validated against wind tunnel and full-scale radar measurements, and he contributed to large-scale downburst experiments at the WindEEE Dome within the European THUNDERR project. The open questions of his group, namely how urban environments and changes in surface roughness modify downburst outflows, are exactly those that Module 1 makes accessible.

**Prof. Alex Hernandez-Garcia** (Assistant Professor, Université de Montréal, Département d'informatique et de recherche opérationnelle; core academic member of Mila; IVADO professor) leads the active learning and reinforcement learning of Theme E. After his PhD at the University of Osnabrück (2020) and postdoctoral research with Yoshua Bengio and David Rolnick, he develops machine learning methods for scientific discovery motivated by the climate crisis, including generative flow networks (GFlowNets) for AI-driven scientific discovery and multi-fidelity active learning (2024). The latter finds high-value candidates at a fraction of the experimental budget when cheap and expensive measurements coexist, which corresponds directly to the combination of fast monitoring probes and full robotic campaigns in the proposed facility.

**Prof. Christopher Yee Wong** (Assistant Professor, Concordia, Mechanical, Industrial and Aerospace Engineering, since 2024; director of the Living with Assistive and Interactive Robots (LAIR) Lab) leads the robotics of Pillar 2 and Theme E. After his PhD at the University of Toronto (2017), postdoctoral research at Université de Sherbrooke and in Japan and France, and a research associate position at McGill, he develops safe autonomous robotic systems, with research on robot kinematics (including sensor observability analysis for articulated robots), machine learning and computer vision for robots. This expertise addresses the collision-aware autonomous manipulation required in the test section.

**Installation, integration and commissioning.** The software installation, hardware integration and commissioning of all four modules will be carried out in-house by qualified personnel already active in the laboratory. Since the wind tunnel was established in 1984, successive generations of graduate students, technicians and research associates have conducted experiments, manufactured physical models and maintained the facility's mechanical, electrical and data acquisition systems. This forty-year continuity of hands-on expertise ensures that the team has the in-house knowledge and technical support required for the integration of all modules, from wiring and communication verification between the active grid, motorized roughness elements, robotic arms, camera system and GPU server, to the installation and testing of the real-time control and data acquisition software platform (item 4b). Commissioning will proceed module by module over approximately six months (Table 2), with each module verified independently before the closed-loop system is tested end-to-end.

Table 4. Competency matrix (● lead, ○ contributing). Rank: P = Professor, AP = Associate Professor, AsP = Assistant Professor; E = early-career.

| Team member | Rank | Structural | Environ. | Extreme winds | Turbulence and DA | Robotics | AI (RL, AL) | Vision, neural fields |
|:---------------------|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Stathopoulos (lead) | P | ● | ○ | ● | ● | | | |
| Wang (lead) | P | ● | ● | | ● | | | |
| Doudak | P | ● | | | | | | |
| Ge | P | | ● | | | | | |
| Snaiki | P (E) | | ● | ○ | | | ○ | |
| Qi | AP | | ● | | | | | |
| Poullis | P | | | | ● | | | ● |
| Romanic | AP | | | ● | | | | |
| Hernandez-Garcia | AsP (E) | | | | | | ● | |
| Wong | AsP (E) | | | | | ● | ○ | |

Other users who will rely on the infrastructure, although not listed as team members, include [EOI colleagues: e.g., Athienitis, Nik-Bakht, Essel, Kadem, Kheiri, Yang (Concordia), Bezabeh (McGill), Merabtine (ÉTS); confirm].

### 2.2 Engagement of collaborators, partners and communities

The team members have an established record of collaboration documented by joint publications that span the scope of the proposed platform. In structural wind engineering and urban aerodynamics, Stathopoulos and Doudak studied wind loads on wood-frame buildings through combined full-scale and wind tunnel measurements (Zisis et al., 2011), while Stathopoulos and Wang reviewed urban microclimate research methods covering field measurements, wind tunnel modelling and CFD (Yang et al., 2023). Stathopoulos and Ge co-authored a state-of-the-art review of wind-driven rain loading on building facades (Gholamalipour et al., 2022). In building ventilation, Qi, Wang and Stathopoulos developed a CFD-based framework for evaluating wind-driven natural ventilation potential during early building design (Cheng et al., 2018). Bridging machine learning and atmospheric science, Wang and Hernandez-Garcia, together with Potsis and Marey, demonstrated data-efficient kilometre-scale downscaling of extreme heat using structure-preserving deep learning (Marey et al., 2026). Potsis, Wang and Stathopoulos published the first open wind tunnel and LES dataset of realistic urban wind flow over downtown Montreal (Potsis et al., 2026). In AI-driven experimental design, Hernandez-Garcia developed multi-fidelity active learning with GFlowNets (Hernandez-Garcia et al., 2024), the method that will drive the autonomous point selection of Pillar 2. Wong developed sensor observability analysis for articulated robots (Wong and Suleiman, 2024), which transfers directly to the collision-aware robotic traversing of Module 3. Poullis developed large-scale 3D reconstruction from aerial imagery (Chen and Poullis, 2022), and his experience with multi-view geometry under difficult imaging conditions will be applied to the neural-field reconstruction of smoke and flow fields in Module 2.

The platform will deepen these collaborations and engage partners outside academia through five channels.

- *Engineering consulting firms.* RWDI, the largest wind engineering consultancy in Canada, and WSP will co-define case studies for Themes A and B, co-supervise graduate students, and use the facility and the DAWT to validate their computational tools against high-resolution experimental data. These partnerships will be structured as NSERC Alliance projects, in which the firms contribute cash and in-kind support and receive priority access to the results.
- *Municipalities.* The City of Montreal, through its urban planning department, will contribute neighbourhood-scale case studies for pedestrian wind comfort and urban heat assessments under Theme B. The autonomous facility will allow systematic testing of proposed urban configurations before construction, and the results will inform updates to the city's urban design guidelines and public space standards.
- *Code committees.* Stathopoulos has contributed to the wind provisions of the NBCC for over three decades, and Doudak contributed to CSA S850 for blast-resistant timber design and to the wood design provisions of the NBCC. The experimental data from Themes A and D, particularly on non-synoptic wind loads and low-rise buildings, will feed directly into future code revision cycles through these established channels.
- *Mila.* Access to machine learning expertise and students through Prof. Hernandez-Garcia, who is a core academic member of Mila and an IVADO professor. Mila students will work on the reinforcement learning and active learning algorithms of Pillar 2 and Theme E, and the wind tunnel will serve as a physical testbed for AI-driven scientific discovery methods developed at Mila.
- *Canadian and international wind tunnel facilities.* The WindEEE Dome at Western, through Prof. Romanic's established collaboration with the facility, will provide complementary large-scale non-synoptic wind simulations (tornadoes, downbursts) that exceed the scale of the Concordia tunnel. Joint campaigns will compare downburst outflow measurements at both facilities in order to bridge the gap between simulator-scale and tunnel-scale reproduction of extreme winds. Data from both facilities will be integrated in the DAWT.

### 2.3 Inclusive work environment

The team recognises that underrepresented groups, including women, Indigenous, racialized and 2SLGBTQI+ people, persons with disabilities and early-career researchers, face systemic barriers in engineering and in experimental laboratories in particular (CCA, 2012; NASEM, 2020), and that diverse teams produce better science (Nielsen et al., 2017). Institutional policies are necessary but not sufficient; thus, the team commits to the following concrete actions, each with an indicator that will be reviewed annually by the user committee.

*Recruitment.* Positions for students, postdoctoral fellows and technicians will be advertised broadly, including through [networks for women in engineering, Indigenous student associations], with inclusive job descriptions and diverse selection panels trained in unconscious bias (Gaucher et al., 2011; Moss-Racusin et al., 2012; Carnes et al., 2015). Indicator: composition of applicant pools and hires.

*Support after hiring.* Each trainee will have a structured mentoring plan with two mentors, one of them outside the direct supervisor's group. Early-career researchers will hold seats on the facility user committee. A named EDI lead, whose time is recognised in the workload of the team, will coordinate these actions in order to limit the "minority tax" on members of underrepresented groups. Indicator: retention and completion rates, mentoring participation.

*Access to the infrastructure.* An independent access committee will allocate tunnel time with transparent rules. Autonomous operation will allow remote and flexible scheduling, which reduces barriers for trainees with caregiving duties or disabilities. Reduced user fees will be offered to trainees from underrepresented groups and to users from small institutions. Indicator: distribution of tunnel hours among users.

*Team culture and feedback.* A team culture statement will be adopted in the first year, and an anonymous annual survey and a confidential feedback channel will allow problems to be raised safely. Indicator: survey results and actions taken.

[Add Concordia institutional supports used, e.g., participation in Dimensions, and references.]

# Objective 2: Build sustainable research capacity

## 3. Infrastructure

### 3.1 Requested items and justification

All items are installed in the existing ABL wind tunnel laboratory, EV.S3-311 (1.80 m × 1.80 m cross-section, 12 m length). Item numbers are the same as in the finance module. Costs include taxes, shipping and installation.

**Module 1: Active flow control system ($393,582).** Module 1 replaces the manual configuration of the inflow by a closed-loop system and is the basis of Pillar 1.

*1a. Active grid ($165,423).* A 10 × 10 array of independently actuated flaps (100 flaps) covering the full cross-section, installed at the inlet contraction downstream of the fan. Each flap is driven by a dedicated servo actuator (MDXT62GNBECA000, 60 mm frame) from fully closed to fully open. The aluminium frame is mounted on rails in order to allow removal for conventional testing, and all actuators communicate with Module 4 through a high-speed serial bus. Need: programmable large-scale turbulence, mean shear and transient gust generation for Themes A and D, which cannot be obtained with fixed spires and barriers.

*1b. Roughness elements ($124,706).* 72 motorized prisms (100 mm × 50 mm in plan, up to 200 mm high) distributed along the floor fetch, each driven by a linear actuator (EC-R6S-200-3-ACR-WA). By varying the pattern of deployed heights, the fetch reproduces terrain from open water to dense urban without physical reconfiguration. Need: automatic convergence to code exposure categories for Themes A and B.

*1c. Flow monitoring system ($103,453).* Five multi-hole probes (FR02) at characteristic reference heights at the turntable entrance, streaming three-component velocity and static pressure to Module 4, where mean velocity, turbulence intensity, Reynolds stresses and spectra are compared with the target. Need: closed-loop feedback, and a verified and documented inflow at the start of every campaign, which is a prerequisite of the DAWT.

**Module 2: Environment monitoring ($201,311).** Module 2 characterises the three-dimensional flow around the models and adds thermal stratification.

*2a. ProCAP ($190,521).* A probe-camera acquisition platform that registers the probe tip position with machine-vision cameras while acquiring velocity data, and builds dense three-dimensional mean velocity maps over the urban model. Combined with the robotic arms, it replaces hours of point-by-point traversing. Need: wake, channelling and downwash fields for Theme B and ground truth for the DAWT (Theme C).

*2b. Smoke generator ($7,590).* A heavy-smoke generator (Ultratec 9D Power Fogger Industrial) upstream of the turntable, producing dense tracer fog that remains coherent at typical tunnel velocities (2 to 15 m/s). Need: visualisation of wakes and recirculation, and multi-view concentration images for neural-field reconstruction (Theme C).

*2c. Helium supply system ($3,200).* Compressed helium with precision regulators and repositionable injection manifolds, used as a density-scaled analogue of heated air in order to reproduce stable, neutral and unstable stratification without heat sources. Need: urban heat island, buoyant ventilation and buoyant dispersion studies (Theme B).

**Module 3: Robotics-integrated autonomous data collection ($379,177).** Module 3 is the basis of Pillar 2.

*3a. Robotic arms ($249,160).* Two six-axis arms (FANUC CRX-30iA) on pedestals at the downstream exit of the test section, with sub-millimetre repeatability, reach covering the turntable measurement volume, and custom low-interference end-effectors. Dual arms allow simultaneous measurements and reference measurements with one arm stationary. Need: autonomous probe positioning for all themes.

*3b. High-precision probes ($127,312).* 14-hole probes (Omni iProbe) with an extended angular acceptance range, which resolve the three velocity components and static pressure in separated flows, street canyons and wakes where flow angles exceed the range of conventional five-hole probes. Several units allow rotation during long campaigns while calibration is maintained. Need: turbulence statistics in complex urban flow (Themes A to D).

*3c. Cameras ($2,705).* Five cameras (11-506BFS-U3) fixed to the test-section walls. Need: real-time verification of robot positions and collision avoidance (Pillar 2), and multi-view smoke imaging (Theme C).

**Module 4: Data-Assimilated Wind Twin ($355,930).** Module 4 connects all modules into a single self-regulating platform.

*4a. GPU server ($305,930).* A 4U server (ASUS ESC8000A-E13P) with four NVIDIA H200 NVL GPUs (141 GB each) and an NVLink bridge, housed in the existing control room. It runs the real-time control of 172 actuators from the probe streams, the training and execution of the reinforcement learning policies, the neural-field reconstruction and the DAWT database.

The server is advanced research computing infrastructure in the sense of the CFI, and its local acquisition was discussed with the Digital Research Alliance of Canada on [date; outcome]. It is requested as an instrument-embedded controller for four reasons. First, the closed loop between probes and actuators requires latencies of [x ms], which a shared remote system cannot guarantee. Second, it is connected directly to the actuator buses, the probe acquisition systems, the cameras and the robot controllers, and it executes safety-critical collision checks. Third, autonomous campaigns run continuously over nights and weekends, which is incompatible with batch queues. Fourth, the camera and probe streams produce about [x GB per hour] during a campaign. The sizing of four GPUs follows from [memory needed for neural-field training on full scenarios and concurrent RL training: quantify]. Large offline training, long-term archiving and public releases of the DAWT will use the national platform: the team already holds allocations on Alliance clusters [account, RAC award], and DAWT releases will be deposited in [FRDR or Borealis].

*4b. Software, integration and installation ($50,000).* A baseline real-time control and data acquisition software platform, on which the in-house learning algorithms are built, and the installation, wiring, commissioning and verification of communication between all modules, carried out by two laboratory technicians over three months. The software configuration will be finalised once the hardware of Modules 1 to 3 is procured.

**Renovation ($150,000).** Adaptation of EV.S3-311 required to house and use the infrastructure, including the fire protection (sprinkler) requirement identified by Concordia Facilities, [electrical supply for the actuators, robots and GPU server, ventilation of the helium enclosure and smoke exhaust]. Details, cost breakdown, timeline and floor plans are provided in the renovation plans document.

Table 5. Infrastructure matched to research activities and methodologies (● essential, ○ supporting).

| Item | P1 | P2 | P3 | A | B | C | D | E | Methodology enabled |
|:-----------------------|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:----------------------------|
| 1a Active grid | ● | | ○ | ● | ○ | ○ | ● | ○ | Programmable inflow, gusts |
| 1b Roughness elements | ● | | ○ | ● | ● | ○ | ○ | ○ | Automatic exposure categories |
| 1c Monitoring probes | ● | ○ | ● | ● | ● | ● | ● | ● | Closed-loop feedback |
| 2a ProCAP | | ○ | ● | | ● | ● | | | 3D mean velocity maps |
| 2b Smoke generator | | | ● | | ● | ● | | | Visualisation, neural fields |
| 2c Helium system | | | ○ | | ● | ○ | | | Thermal stratification |
| 3a Robotic arms | | ● | ● | ○ | ● | ● | ○ | ● | Autonomous traversing |
| 3b 14-hole probes | | ● | ● | ● | ● | ● | ● | | Statistics in separated flow |
| 3c Cameras | | ● | ● | | ○ | ● | | ● | Safety, multi-view imaging |
| 4a GPU server | ● | ● | ● | ○ | ○ | ● | ○ | ● | Control, RL, assimilation |
| 4b Software, integration | ● | ● | ● | | | | | ● | Unified control framework |

P1 to P3: pillars; A to E: research themes (Section 1.1).

### 3.2 Complementarity with existing infrastructure

The existing laboratory provides the tunnel itself (1.80 m × 1.80 m, 12 m length, [fan and speed range]), the turntable, [pressure scanning system, existing probes and traversing system], the model workshop and the control room. None of the requested items duplicates this equipment; each adds a capability that the facility does not have (automated inflow, three-dimensional field measurement, stratification, robotic sensing and integrated control), while the existing pressure measurement systems remain in use for Theme A. Thus, the request upgrades a proven facility rather than creating a new one.

At partner institutions, [describe complementary infrastructure: e.g., large-scale non-synoptic simulators in Canada, structural testing at the University of Ottawa, computing resources at Mila and on Alliance clusters]. These facilities serve different scales or purposes, and none combines ABL simulation with autonomous experimentation and data assimilation. Also, the DAWT will provide validation data for the CWE models run by the team on Alliance clusters, which links the experimental and computational infrastructure of the team.

## 4. Sustainability

### 4.1 Management, operation and maintenance

The facility will be managed by the two team leaders, with a technical manager responsible for daily operation, safety and maintenance [name or position], and a user committee of [five] members, including at least one early-career researcher and one external user, which sets access rules and reviews use annually. A safety plan for unattended operation, helium and smoke will be approved by Concordia Environmental Health and Safety before commissioning. Preventive maintenance will follow vendor schedules: annual service of the robotic arms, inspection of the actuators of the grid and the roughness fetch, and periodic calibration of all probes, which are stored in a dedicated cabinet in EV.S3-311. Warranties and service contracts will cover [the robotic arms and the GPU server] in the first years. The expected useful life is [10 or more] years for the mechanical modules and about [5] years for the GPU server, which will then be renewed through [institutional funds or a future request].

### 4.2 Appropriate use: access policy and levels of use

The facility is currently used by [N] researchers and [N] trainees for about [N] hours per year. Autonomous operation will increase the available tunnel time, since campaigns will also run at night and over weekends. Table 6 gives the expected use.

Table 6. Current and expected users and use.

| User group | Current users per year | Expected users per year (Year 3) | Expected tunnel hours per year |
|:-----------------------------------|:-:|:-:|:-:|
| Team members' groups (Concordia) | [ ] | [ ] | [ ] |
| Team members' groups (other institutions) | [ ] | [ ] | [ ] |
| Other academic users (Canada, international) | [ ] | [ ] | [ ] |
| Public and private sector users | [ ] | [ ] | [ ] |
| Remote DAWT users | n/a | [ ] | n/a |

Access will follow a published policy: online booking, priority rules set by the user committee, transparent fees (internal, external academic and commercial) and the equitable access measures of Section 2.3. Commercial testing will be scheduled so that it does not displace research use, and its share is declared in the finance module.

### 4.3 Responsible and ethical data management

The project does not collect personal or health data; the cameras record only the interior of the test section. Raw and processed data will be stored on Concordia-approved systems with access limited to authorised users and multi-factor authentication, with automatic backups and a copy on Alliance storage. Each DAWT entry will carry standard metadata (inflow, morphology, stratification, instruments, calibration and uncertainty) following the FAIR principles (Wilkinson et al., 2016). Validated datasets will be released in versioned form with persistent identifiers in [FRDR or Borealis] under an open licence [specify], after a quality review. Data from confidential industry tests will be kept separate from the open DAWT, according to the contract terms. A data steward [position] will oversee the data management plan, retention and disposal.

### 4.4 Financial sustainability

The operation and maintenance costs over the first five years are estimated at [$X per year] (CAMS table "Financial resources for operation and maintenance"), mainly for [technician salary share, service contracts, probe calibration, replacement parts, helium and smoke fluid, and electricity]. These costs will be covered by the Infrastructure Operating Fund (about $177,600 over the life of the award), Concordia University [specify], and user fees from external academic and private sector users [estimate]. Research costs, such as student stipends and models, are funded separately by the team's research grants (e.g., NSERC Discovery and Alliance grants, FRQNT programs) and are not included in this plan. [Explain the renewal of the GPU server after its useful life.]

# Objective 3: Generate relevant and impactful benefits for Canadians

## 5. Benefits

### 5.1 Relevant benefits and real-world impact

*Safer and more economical buildings.* Improved wind loading data, including for non-synoptic events, will support the revision of the wind provisions of the NBCC, which affects the cost and safety of construction across Canada.

*Comfortable and safe public spaces.* Systematic pedestrian wind data will help municipalities and designers avoid uncomfortable and hazardous wind conditions around new developments.

*Health and climate adaptation.* Data on natural ventilation, heat island dynamics and pollutant dispersion under realistic stratification will support strategies that reduce heat and pollution exposure, particularly in vulnerable neighbourhoods.

*Economic benefits.* An open, validated national database reduces the cost of model validation for Canadian engineering firms and software developers, and the autonomous experimentation methods and controllers developed here can be transferred to other test facilities.

### 5.2 Knowledge mobilization, technology transfer and engagement

Results will be mobilised through four pathways. First, through code development, by contributions of team members to [NBCC and CSA committees]. Second, through partnerships with engineering firms and municipalities, structured as NSERC Alliance projects and contracts, in which partners co-define case studies and adopt the results in practice. Third, through open science, with versioned DAWT releases, open-source control and reconstruction software, and peer-reviewed publications. Fourth, through outreach to practitioners, with an annual workshop on wind tunnel and CWE practice and short courses [specify]. Inventions in autonomous control will be managed with Concordia's technology transfer office.

### 5.3 Training of highly qualified personnel

The platform offers a training environment that combines experimental wind engineering, robotics and machine learning, which does not exist elsewhere in Canada. Trainees will design autonomous campaigns, operate robotic systems, process and assimilate multi-sensor data and validate computational models. Table 7 gives the expected numbers.

Table 7. Highly qualified personnel to be trained over five years.

| HQP type | Number | Main skills |
|:----------------------------|:-:|:-------------------------------------------------------|
| Technicians, research associates | [ ] | Robotic systems, actuators, data acquisition, facility operation |
| Undergraduate students | [ ] | Wind tunnel testing, instrumentation |
| Master's students | [ ] | Experimental wind engineering, data processing, CWE validation |
| Doctoral students | [ ] | Learning-based control, data assimilation, neural fields, extreme winds |
| Postdoctoral fellows | [ ] | Campaign design, DAWT development, supervision |

Past trainees of the team hold positions in [engineering consulting firms, government agencies and universities: give numbers]. The same career paths are expected, with additional opportunities in robotics and AI. The mentoring and recruitment actions of Section 2.3 apply to all trainees.

# References

ASCE (2022). Minimum Design Loads and Associated Criteria for Buildings and Other Structures (ASCE/SEI 7-22). American Society of Civil Engineers.

Blocken, B. (2014). 50 years of computational wind engineering: Past, present and future. Journal of Wind Engineering and Industrial Aerodynamics, 129, 69-102.

Blocken, B., Stathopoulos, T., van Beeck, J.P.A.J. (2016). Pedestrian-level wind conditions around buildings: Review of wind-tunnel and CFD techniques and their accuracy for wind comfort assessment. Building and Environment, 100, 50-81.

Burger, B., et al. (2020). A mobile robotic chemist. Nature, 583, 237-241.

Burlando, M., Romanic, D., Solari, G., Hangan, H., Zhang, S. (2017). Field data analysis and weather scenario of a downburst event in Livorno, Italy, on 1 October 2012. Monthly Weather Review, 145, 3507-3527.

Carnes, M., Devine, P.G., Baier Manwell, L., et al. (2015). The effect of an intervention to break the gender bias habit for faculty at one institution: A cluster randomized, controlled trial. Academic Medicine, 90(2), 221-230.

CCA (2012). Strengthening Canada's Research Capacity: The Gender Dimension. Council of Canadian Academies, Ottawa.

Chen, Q., Poullis, C. (2022). Motion estimation for large displacements and deformations. Scientific Reports, 12(1), 9291.

Cheng, J., Qi, D., Katal, A., Wang, L.L., Stathopoulos, T. (2018). Evaluating wind-driven natural ventilation potential for early building design. Journal of Wind Engineering and Industrial Aerodynamics, 182, 160-169.

Davenport, A.G. (1961). The application of statistical concepts to the wind loading of structures. Proceedings of the Institution of Civil Engineers, 19(4), 449-472.

Diffenbaugh, N.S., Scherer, M., Trapp, R.J. (2013). Robust increases in severe thunderstorm environments in response to greenhouse forcing. Proceedings of the National Academy of Sciences, 110(41), 16361-16366.

Fritz, W.P., Bienkiewicz, B., et al. (2008). International comparison of wind tunnel estimates of wind effects on low-rise buildings: Test-related uncertainties. Journal of Structural Engineering, 134(12), 1887-1890.

Fujita, T.T. (1985). The Downburst: Microburst and Macroburst. SMRP Research Paper 210, University of Chicago.

Gaucher, D., Friesen, J., Kay, A.C. (2011). Evidence that gendered wording in job advertisements exists and sustains gender inequality. Journal of Personality and Social Psychology, 101(1), 109-128.

Gholamalipour, P., Ge, H., Stathopoulos, T. (2022). Wind-driven rain (WDR) loading on building facades: A state-of-the-art review. Building and Environment, 221, 109314.

Hernandez-Garcia, A., Saxena, N., Jain, M., Liu, C.-H., Bengio, Y. (2024). Multi-fidelity active learning with GFlowNets. Transactions on Machine Learning Research, 07/2024.

Holmes, J.D., Tse, T.K.T. (2014). International high-frequency base balance benchmark study. Wind and Structures, 18(4), 457-471.

Hunt, J.C.R., Poulton, E.C., Mumford, J.C. (1976). The effects of wind on people; new criteria based on wind tunnel experiments. Building and Environment, 11(1), 15-28.

Janssen, W.D., Blocken, B., van Hooff, T. (2013). Pedestrian wind comfort around buildings: Comparison of wind comfort criteria based on whole-flow field data for a complex case study. Building and Environment, 59, 547-562.

Jensen, M. (1958). The model-law for phenomena in natural wind. Ingeniøren, 2, 121-128.

Jordan, S.C., Johnson, T., Sterling, M., Baker, C.J. (2008). Evaluating and modelling the response of an individual to a sudden change in wind speed. Building and Environment, 43(9), 1521-1534.

Karjalainen, S. (2012). Thermal comfort and gender: A literature review. Indoor Air, 22(2), 96-109.

Kingma, B., van Marken Lichtenbelt, W. (2015). Energy consumption in buildings and female thermal demand. Nature Climate Change, 5, 1054-1056.

Macdonald, R.W., Griffiths, R.F., Hall, D.J. (1998). An improved method for the estimation of surface roughness of obstacle arrays. Atmospheric Environment, 32(11), 1857-1864.

Makita, H. (1991). Realization of a large-scale turbulence field in a small wind tunnel. Fluid Dynamics Research, 8, 53-64.

Marey, A., Lu, H., Gaur, A., Goubran, S., Aloui, M., Potsis, T., Rolnick, D., Hernandez-Garcia, A., Wang, L.L. (2026). Less is more: error-distance scaling relation for data-efficient kilometer-scale downscaling of extreme heat. arXiv:2609.40140.

Mildenhall, B., et al. (2020). NeRF: Representing scenes as neural radiance fields for view synthesis. European Conference on Computer Vision (ECCV).

Moss-Racusin, C.A., Dovidio, J.F., Brescoll, V.L., Graham, M.J., Handelsman, J. (2012). Science faculty's subtle gender biases favor male students. Proceedings of the National Academy of Sciences, 109(41), 16474-16479.

NASEM (2020). Promising Practices for Addressing the Underrepresentation of Women in Science, Engineering, and Medicine. National Academies Press, Washington, DC.

Nielsen, M.W., et al. (2017). Opinion: Gender diversity leads to better science. Proceedings of the National Academy of Sciences, 114(8), 1740-1742.

NRC (2020). National Building Code of Canada 2020. National Research Council of Canada.

Potsis, T., Aldoum, M., Wang, L.L., Stathopoulos, T. (2026). Wind tunnel measurements and LES modelling of realistic urban wind flow over downtown Montreal [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.23424666

Raissi, M., Yazdani, A., Karniadakis, G.E. (2020). Hidden fluid mechanics: Learning velocity and pressure fields from flow visualizations. Science, 367(6481), 1026-1030.

Reid, C.E., O'Neill, M.S., Gronlund, C.J., et al. (2009). Mapping community determinants of heat vulnerability. Environmental Health Perspectives, 117(11), 1730-1736.

Romanic, D., Hangan, H. (2020). Experimental investigation of the interaction between near-surface atmospheric boundary layer winds and downburst outflows. Journal of Wind Engineering and Industrial Aerodynamics, 205, 104323.

Settles, B. (2009). Active Learning Literature Survey. Computer Sciences Technical Report 1648, University of Wisconsin-Madison.

Sills, D.M.L., Kopp, G.A., et al. (2020). The Northern Tornadoes Project: Uncovering Canada's true tornado climatology. Bulletin of the American Meteorological Society, 101(12). doi:10.1175/BAMS-D-20-0012.1

Solari, G. (2020). Thunderstorm downbursts and wind loading of structures: Progress and prospect. Frontiers in Built Environment, 6, 63.

Stathopoulos, T. (1997). Computational wind engineering: Past achievements and future challenges. Journal of Wind Engineering and Industrial Aerodynamics, 67-68, 509-532.

Sutton, R.S., Barto, A.G. (2018). Reinforcement Learning: An Introduction, 2nd ed. MIT Press.

Tominaga, Y., Stathopoulos, T. (2013). CFD simulation of near-field pollutant dispersion in the urban environment: A review of current modeling techniques. Atmospheric Environment, 79, 716-730.

Wilkinson, M.D., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data, 3, 160018.

Wong, C.Y., Suleiman, W. (2024). Sensor observability analysis for maximizing task-space observability of articulated robots. IEEE Transactions on Robotics, 40, 4208-4223.

Yang, S., Wang, L.L., Stathopoulos, T., Marey, A.M. (2023). Urban microclimate and its impact on built environment -- A review. Building and Environment, 238, 110334.

Zisis, I., Stathopoulos, T., Smith, I., Doudak, G. (2011). Cladding pressures and primary structural system forces of a wood building exposed to strong winds. Canadian Journal of Civil Engineering, 38(9), 974-983.
