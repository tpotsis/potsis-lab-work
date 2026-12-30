# Objective 1: Strengthen researchers' ability to excel and compete internationally

## 1. Research

### 1.1 Research program, innovative aspects and breakthrough potential

**Context**

Buildings and cities in the atmospheric boundary layer (ABL) are exposed to wind, and design criteria are needed in order to establish safe and economical structures and comfortable, healthy outdoor environments. Since the model law of Jensen (1958) and the statistical framework of Davenport (1961), the ABL wind tunnel has been the reference tool of wind engineering, and the wind provisions of the National Building Code of Canada (NRC, 2020) and of ASCE 7 (ASCE, 2022) rest largely on wind tunnel data, some of them collected in the existing Concordia wind tunnel. Also, wind tunnel experiments are the main source of validation data for computational wind engineering (CWE), which has grown into a practical design tool over the last three decades (Stathopoulos, 1997; Blocken, 2014) and is now the subject of a prestandard for the structural design of buildings (ASCE, 2026). For example, pedestrian-level wind comfort assessments rely on wind tunnel and CFD studies whose accuracy depends directly on the quality of the experimental reference (Blocken et al., 2016), while near-field pollutant dispersion, natural ventilation and urban wind energy models still lack systematic experimental datasets over realistic urban geometries (Potsis et al., 2023).

**The gap**

The way wind tunnel experiments are conducted has changed little over the last decades, while the questions posed to them have changed considerably. From the team's perspective, three shortcomings limit current ABL facilities, some more than others. First, the target inflow is obtained through manual iterations of spires, barriers and roughness fetch, which is slow and operator-dependent, and cannot easily reproduce transient non-synoptic events, such as the downburst-like outflows and gust fronts described by Fujita (1985) and De Gaetano et al. (2014). These events are becoming more relevant, since climate change is expected to increase the frequency and intensity of severe convective environments (Diffenbaugh et al., 2013; Solari, 2020). In Canada specifically, they are already more frequent than historical records suggest (Sills et al., 2020). Second, measurements are acquired point by point with manually positioned probes, so that a comprehensive survey of a single urban configuration requires weeks of operator time. Third, the resulting datasets are case and application specific (e.g., pedestrian winds, pollutant dispersion, structural loads) and too small to validate CWE systematically or to train generalizable data-driven models, which require thousands of consistent and well-documented cases. These shortcomings motivate the proposed platform.

**The proposed research program**

The project transforms the Concordia ABL wind tunnel, the first dedicated ABL facility in Quebec and one of very few in Canadian universities, into a Robotics-Integrated Autonomous (RIA) research platform with a continuously growing Data-Assimilated Wind Twin (DAWT). The platform consists of four modules (Figure 1), [which provide three major functionalities and support five research capacities]{.mark .new}. An interactive HTML model was built that displays the four modules and includes a demonstration of the operation of the proposed wind tunnel. It can be downloaded at [DropBoxLink](https://www.dropbox.com/scl/fi/awm7wpmzdr199jhjhphee/Concordia_CFI.html?rlkey=n6uwgfzhl2r7alh81h7258jin&st=f6smokho&dl=0).

![](media_03_v2/media/image1.jpeg){width="6.5in" height="4.364583333333333in"}

**Figure 1.** The four modules of the proposed platform and their location in the Concordia ABL wind tunnel.

**[Major functionality 1]{.mark .new}: Advanced atmospheric simulation and environmental monitoring**

A programmable active grid of 100 independently actuated flaps and 72 motorized roughness elements, governed by continuous feedback from five multi-hole probes in the incident flow, will converge autonomously toward prescribed profiles of mean velocity, turbulence intensity, integral length scale and spectra. These targets correspond to the exposure categories of building codes, to analytical expressions and to field-measured datasets of extreme events. Also, a helium supply system with repositionable injection manifolds will introduce buoyant sources, such as urban heat plumes, exhausts and ventilation openings, into the simulated flow, and a heavy-smoke generator will visualize their dispersion. Thus, the same controlled atmospheric flow will serve both wind loading and environmental monitoring studies. Active grids have been used to generate large-scale turbulence since the work of Makita (1991). Automated roughness fetches and computer-controlled fan arrays have been developed in recent years (Catarelli et al., 2020; Rajasekara Babu et al., 2025), and downburst-like outflows have been generated in conventional tunnels with active blade systems (Aboutabikh et al., 2019; Le and Caracoglia, 2019). Helium has been used in this wind tunnel in order to model the dispersion of buoyant anthropogenic heat in an urban environment (Zheng et al., 2027). Although significant progress has been achieved in these areas, [this functionality]{.mark .new} will show how atmospheric simulation can be integrated into a closed loop with the measurements, and how buoyant plumes and their dispersion can be monitored under the same controlled incident flow.

**[Major functionality 2]{.mark .new}: Robotics-integrated autonomous experimentation**

Two six-axis robotic arms will position high-precision 14-hole probes throughout the measurement volume. Active learning (Settles, 2009) will select the most informative measurement locations given the current state of knowledge, and reinforcement learning (Sutton and Barto, 2018) will optimize the facility settings toward prescribed experimental objectives, while machine-vision cameras verify positioning and prevent collisions. Autonomous laboratories have transformed experimentation in chemistry and materials science (e.g., Burger et al., 2020). In wind engineering, active learning has recently been used to select roughness configurations in a boundary layer wind tunnel (Shields et al., 2023), and a robot-guided multi-hole probe has been steered by real-time uncertainty estimates in an aerodynamic wind tunnel (Humml et al., 2023). In both cases, the inflow and the sampling were treated separately. The proposed platform links them: the same loop decides the inflow and where to measure with the robotic arms, and assimilates each measurement into the DAWT.

**[Major functionality 3]{.mark .new}: Data-Assimilated Wind Twin**

The multi-sensor observations, namely the monitoring probes, the robotic 14-hole probes, the ProCAP three-dimensional mean velocity maps and the multi-view smoke imagery, will be assimilated into physically consistent three-dimensional reconstructions of each tested scenario. Neural-field methods, such as neural radiance fields (Mildenhall et al., 2020) and physics-informed reconstruction of velocity from flow visualization (Raissi et al., 2020), make this assimilation feasible today. Each reconstruction is stored with its full metadata (inflow, morphology, wind direction), and non-stationary events are stored as phase-averaged reconstructions over repeated runs. Thus, the DAWT grows with every experiment into a persistent, queryable and expandable research resource.

**[Research capacities]{.mark .new}**

**[Research capacity A]{.mark .new}: Structural wind engineering and code development (Wang, Stathopoulos, Doudak)**

High-resolution wind loading datasets on buildings under conventional and extreme wind scenarios, in order to examine the adequacy of code provisions for exposure, shielding and non-synoptic events, including for mass timber and low-rise buildings.

**[Research capacity B]{.mark .new}: Environmental wind engineering and urban microclimate (Wang, Ge, Snaiki, Qi)**

Systematic investigation of pedestrian-level wind comfort, natural ventilation of buildings and street canyons, pollutant dispersion and urban heat island dynamics, including the buoyant sources of [Major functionality 1]{.mark .new}. Building on the helium experiments of the team in this wind tunnel (Zheng et al., 2027) and on recent advances in the simulation of stable and convective boundary layers in wind tunnels (Marucci and Carpentieri, 2020), stratification effects can potentially be studied in the future.

**[Research capacity C]{.mark .new}: Urban turbulence and data assimilation (Wang, Stathopoulos, Poullis)**

Fundamental study of urban turbulence structure and development of neural-field methods that reconstruct continuous velocity and concentration fields from sparse probes and multi-view smoke images; generation of validation datasets for CWE models used by the team and by the wider community.

**[Research capacity D]{.mark .new}: Extreme wind modeling (Stathopoulos, Romanic, Snaiki)**

Reproduction of the near-surface characteristics of downburst outflows and gust fronts, such as the nose-shaped velocity profile and the rapid ramp-up and decay of wind speed. The facility will also enable the study of how urban roughness modifies these outflow features, as well as the resulting building loads.

**[Research capacity E]{.mark .new}: Autonomous systems and AI in physical experiments (Hernandez-Garcia, Wong)**

The facility as a testbed for reinforcement learning, active learning and multi-robot coordination under real physical noise, delays and safety constraints, which simulated environments cannot reproduce.

**Breakthrough potential**

Three outcomes would represent clear advances at the international level. First, [to the team's knowledge, one of the first experimental databases]{.mark .new} of urban wind fields that spans hundreds of combinations of urban morphology, inflow condition and wind direction, which would allow CWE and data-driven models to be validated and trained across, rather than within, configurations. Second, automated and repeatable generation of downburst-like outflows over systematically varied urban terrain, which would provide the ensemble statistics of non-stationary wind loads that single experiments cannot. Third, a demonstration that autonomous experimentation can reduce the cost of a full wind tunnel campaign significantly while improving repeatability, which opens the way to industrial use.

**National and international positioning**

Several wind tunnels in Europe, the United States and Canada have developed some of the components proposed here, such as active grids, automated roughness fetches, fan arrays and environmental wind tunnels with controlled stratification (e.g., Catarelli et al., 2020; Marucci and Carpentieri, 2020). Actively controlled multiple-fan wind tunnels were introduced more than two decades ago (Cao et al., 2001), and over the last decade research groups in China have made significant progress with them and have successfully implemented parts of the concept proposed here (Rajasekara Babu et al., 2025). The proposed renovation builds on this experience. [To the team's knowledge, however, the proposed facility will be among the first to combine all four modules]{.mark .new}, and in particular a data-assimilated wind twin (Module 4) that connects the inflow control, the robotic sampling and the flow reconstruction in a single loop. [Also, the platform is modular: each module can be adopted by other Canadian wind tunnel facilities, separately or together, and its control and reconstruction software will be shared openly.]{.mark .new}

### 1.2 Approach, methodology and key challenges

**[Major functionality 1]{.mark .new} methodology**

The inflow will be treated as a control problem. Target states will be defined from the exposure categories of the NBCC and ASCE 7, from analytical expressions and from field-measured profiles, in terms of mean velocity, turbulence intensity, integral length scale and spectra. The five monitoring probes measure the difference between the simulated and the target flow, and the controller adjusts the flaps of the active grid and the roughness elements in order to reduce it. Thus, the configuration that is set today by hand, by trial and error, will be found by the facility itself.

The search starts from a physically informed initial state, namely morphometric relations for the roughness (Macdonald et al., 1998) and a calibration map of the grid measured during commissioning. It is then refined by learning-based optimization. Reinforcement learning (Sutton and Barto, 2018) and Bayesian optimization are the two families of methods that will be tried, both acting on groups of actuators rather than on each one, so that the problem remains tractable. The robotic arms will verify that the converged inflow is uniform across the turntable. For non-synoptic events, the same principle applies in time: the flap programs are corrected from run to run until the measured ramp-up and decay match the target downburst or gust front histories (e.g., Burlando et al., 2017; Romanic and Hangan, 2020), and each event is repeated, typically 10 to 20 times, in order to obtain ensemble statistics. Helium releases and smoke visualization start only after the inflow has converged, so that every buoyant source is studied under a documented incident flow.

**[Major functionality 2]{.mark .new} methodology**

The principle of [Major functionality 2]{.mark .new} is that the experiment decides where to measure next. In a conventional campaign, the measurement grid is fixed in advance, and many points sample regions where the flow is already known. Here, after each measurement, a model of the flow and of its uncertainty is updated, and active learning (Settles, 2009) directs the probes to the locations that best capture the various turbulence states of the flow, such as separated shear layers, wakes, recirculation zones and channeling between buildings. Thus, fewer measurements describe the flow field better. Various strategies will be tried, from uncertainty sampling with Gaussian process models to multi-fidelity active learning (Hernandez-Garcia et al., 2024), which can combine measurements of different cost and accuracy, such as ProCAP maps and probe traverses.

Each campaign starts from a verified inflow ([Major functionality 1]{.mark .new}). The selected locations are checked against experimental constraints, such as reach, collision of the two arms and proximity to buildings, with the cameras and a digital replica of the model. One arm can remain fixed as a reference while the other traverses. Models are built from modular building blocks, so that various plan densities, height variabilities and wind directions can be covered with short changeovers. The autonomous campaigns will be validated against conventional manual traverses on the existing benchmark model of downtown Montreal (Potsis et al., 2026).

**[Major functionality 3]{.mark .new} methodology**

The principle of [Major functionality 3]{.mark .new} is that no single instrument sees the whole flow, but together they constrain it. The probes give accurate but sparse velocity statistics, ProCAP gives dense mean velocity maps, and the smoke images give dense but indirect information on the flow structures. A neural field represents the flow as a continuous function of space and is trained to agree with all observations at once, with the governing equations as soft constraints (Raissi et al., 2020). Methods that will be tried include physics-informed neural networks and neural radiance fields adapted to smoke imagery (Mildenhall et al., 2020).The reconstruction is validated on probe measurements left out of training, and on wind directions and urban layouts not used in training. For non-stationary events, phase-averaged reconstructions over the repeated runs, synchronized to the flap trigger, are stored. Each validated reconstruction is archived in the DAWT with its inflow, morphology and wind direction.

**Implementation schedule**

The implementation is planned over three years from the funding decision (Table 1).

***Table 1**. Implementation schedule*

| Activity | Year 1 | Year 2 | Year 3 |
|----------------------------------------------------------------|:--------:|:--------:|:--------:|
| Procurement, renovation of EV.S3-311 | ● |  |  |
| Installation and commissioning of Modules 1 and 4 | ● | ○ |  |
| Installation of Modules 2 and 3; integration | ○ | ● |  |
| Closed-loop inflow convergence ([Major functionality 1]{.mark .new}) |  | ● | ○ |
| Autonomous campaigns and validation ([Major functionality 2]{.mark .new}) |  | ○ | ● |
| First public DAWT release ([Major functionality 3]{.mark .new}) |  |  | ● |

**Key challenges and mitigation.**

Table 2 summarizes the main technical risks and how the team will mitigate them.

***Table 2**. Key challenges and mitigation.*

  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Challenge                                              Mitigation
  ------------------------------------------------------ ----------------------------------------------------------------------------------------------------------------------------------------------------------
  Convergence of 172 actuators toward a target profile   Staged control (morphometric initial state, then learning on a reduced parametrization); fixed configurations retained as fall-back

  Aerodynamic interference of the arms and probes        Arms mounted at the downstream exit of the test section; interference quantified during deployment against fixed reference probes

  Robot vibration contaminating turbulence statistics    Settling time before acquisition; comparison with a stationary arm; vibration monitoring

  Safe unattended operation                              Five cameras for collision avoidance; software interlocks and emergency stop; operating procedures approved by Concordia Environmental Health and Safety

  Use of helium and heavy smoke                          Ventilated cylinder enclosure, existing cylinder racks and Concordia compressed gas protocols; smoke tests under exhaust

  Integration of heterogeneous hardware                  Dedicated software and integration budget; vendor-supported interfaces; staged commissioning module by module
  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

### 1.3 Equity, diversity and inclusion in the research design

Exposure to wind discomfort, heat and air pollution in cities is not shared equally. Older adults, people with reduced mobility, outdoor workers and residents of dense neighborhoods with little vegetation are more affected by strong winds and heat (Jordan et al., 2008; Reid et al., 2009), and pedestrian comfort criteria were derived from limited populations (Hunt et al., 1976; Janssen et al., 2013). The research design addresses this in four ways. First, the urban morphologies tested in [Research capacity B]{.mark .new} will include neighborhoods with high social vulnerability to heat and wind, selected with municipal partners in Quebec. Second, the sensitivity of comfort and safety assessments to the criteria adopted for different user groups will be examined explicitly. Third, the active learning strategy will document how configurations are selected, in order to avoid datasets biased toward common morphologies and to make the coverage of the DAWT transparent. Fourth, open access to the DAWT will allow researchers at institutions without a wind tunnel, including smaller institutions, to conduct wind engineering research. Sex and gender considerations do not apply directly to the physical measurements; however, they are considered where human comfort criteria are involved (Karjalainen, 2012; Kingma and van Marken Lichtenbelt, 2015).

## 2. Team

### 2.1 Experience, expertise and roles

The team was assembled so that each [major functionality]{.mark .new} is led by members with the necessary expertise, and so that established leaders in wind engineering work alongside early-career researchers in robotics, computer vision and machine learning.

The platform requires seven critical competencies, and each one is covered by one or more team members. Structural wind engineering is covered by Stathopoulos, Wang and Doudak. Environmental wind engineering and urban microclimate are covered by Wang, Ge, Snaiki and Qi, with contributions from Stathopoulos and Romanic. Extreme winds are covered by Stathopoulos, Romanic and Snaiki. Urban turbulence and data assimilation are covered by Stathopoulos, Wang and Poullis, with contributions from Romanic. Robotics is covered by Wong. Artificial intelligence, namely reinforcement learning and active learning, is covered by Hernandez-Garcia, with contributions from Wong and Snaiki. Computer vision and neural fields are covered by Poullis.

**Prof. Theodore Stathopoulos** (Professor, Concordia, Building, Civil and Environmental Engineering; team leader) leads [Research capacities A, C and D]{.mark .new}. After his PhD at the University of Western Ontario, he joined Concordia in 1979 and co-founded the Building Aerodynamics Laboratory, which houses the wind tunnel upgraded by this project. His modeling of wind load effects on low-rise buildings forms the basis of the wind design of low-rise buildings in the NBCC. His contributions to wind engineering and CWE have been recognized with the Alan G. Davenport Medal of the International Association for Wind Engineering (2012), honorary doctorates from the Aristotle University of Thessaloniki (2011) and Eindhoven University of Technology (2015), Fellowship of the Canadian Academy of Engineering and of the Institution of Civil Engineers (2016), and the Honoris Genius award of the Ordre des ingénieurs du Québec (2020). Also, he has served as Editor of the Journal of Wind Engineering and Industrial Aerodynamics.

**Prof. Liangzhu (Leon) Wang** (Professor and Associate Director of the Centre for Zero Energy Building Studies, Concordia, Building, Civil and Environmental Engineering; team leader) leads [Research capacities B and C]{.mark .new} and the development of the DAWT. After his PhD at Purdue University (2007) and postdoctoral research at the US National Institute of Standards and Technology, he has developed urban microclimate, ventilation and CFD models, including the multi-GPU CityFFD solver for urban microclimate simulations. He has published over 240 papers and led over \$16 million in research funding, about one third of it from industry. He is a Fellow of ASHRAE and of the International Building Performance Simulation Association, and has held editorial roles for various journals, including Energy and Buildings and Science and Technology for the Built Environment.

**Prof. Ghasan Doudak** (Professor, University of Ottawa, Civil Engineering) contributes to [Research capacity A]{.mark .new} on the wind response of timber and hybrid buildings. Before joining the University of Ottawa, he was a manager at the Canadian Wood Council, where he contributed to the development of codes, standards and design tools for wood structures. His research on timber buildings under extreme loads has generated field and wind tunnel data used to assess existing building codes, and has shaped Canadian provisions for wind-, seismic- and blast-resistant timber design, including the CSA S850 blast design standard. He already collaborates with researchers at Concordia and McGill.

**Prof. Hua Ge** (Professor and Concordia University Research Chair, Tier II, in high-performance building envelopes for climate-resilient buildings, Concordia, Building, Civil and Environmental Engineering) contributes to [Research capacity B]{.mark .new} on wind-driven rain, the hygrothermal performance of building envelopes and the effects of urban microclimate on buildings. She directed the Building Science Centre of Excellence at the British Columbia Institute of Technology (2004 to 2009) before joining Concordia in 2012. Her expertise combines large-scale laboratory testing, field monitoring and CFD in order to quantify wind-driven rain loads, including their change under climate change, and she is a member of ASHRAE Technical Committee 4.4.

**Prof. Reda Snaiki** (Professor, ÉTS, Département de génie de la construction; early-career, PhD 2020, University at Buffalo) contributes to [Research capacities B and D]{.mark .new} with physics-informed machine learning for wind hazards. His work includes knowledge-enhanced deep learning models of hurricane and extratropical cyclone winds, a hybrid analytical and physics-informed graph neural network model of tornado wind fields (2026), multiresolution dynamic mode decomposition for the reconstruction of wind pressures around buildings (2024), and a review of machine learning applications in wind engineering (2022).

**Prof. Dahai Qi** (Associate Professor, Université de Sherbrooke, Department of Civil and Building Engineering, since 2023; Assistant Professor from 2018) contributes to [Research capacity B]{.mark .new} on building ventilation, smoke control and fire safety. His recent work addresses urban microclimates in building performance simulation for climate resilience (2026) and the effect of trees on street canyon microclimate, and he leads funded research on wildfire-resilient building ventilation systems. His experience with smoke and buoyant plumes is directly relevant to the smoke and helium capabilities of Module 2.

**Prof. Charalambos Poullis** (Professor, Concordia, Computer Science and Software Engineering, since 2015) leads the neural-field reconstruction of [Research capacity C]{.mark .new}. His research bridges computer vision and computer graphics, with a focus on 3D reconstruction, segmentation and feature extraction from large-scale geospatial data and from underwater environments with difficult lighting, and he has led European Union funded projects on 3D reconstruction. This experience transfers directly to the reconstruction of smoke fields from multi-view images under the low-light conditions of flow visualization. He directs the Immersive and Creative Technologies Lab at Concordia University.

**Prof. Djordje Romanic** (Associate Professor, McGill, Atmospheric and Oceanic Sciences) leads [Research capacity D]{.mark .new}. His group studies thunderstorm winds, downbursts and tornadoes, urban boundary layers and wind energy, combining analytical models, numerical modeling and wind tunnel experiments. He developed the first analytical model of the nonlinear interaction between ABL and downburst winds, validated against wind tunnel and full-scale radar measurements, and he contributed to large-scale downburst experiments at the WindEEE Dome within the European THUNDERR project. The open questions of his group, namely how urban environments and changes in surface roughness modify downburst outflows, are exactly those that Module 1 makes accessible. His group operates a long-range Doppler lidar in downtown Montreal, whose wind profiles can provide field-measured targets for the inflow control of [Major functionality 1]{.mark .new} and for [Research capacity D]{.mark .new}.

**Prof. Alex Hernandez-Garcia** (Assistant Professor, Université de Montréal, Département d'informatique et de recherche opérationnelle; core academic member of Mila; IVADO professor) leads the active learning and reinforcement learning of [Research capacity E]{.mark .new}. After his PhD at the University of Osnabrück (2020) and postdoctoral research with Yoshua Bengio and David Rolnick, he develops machine learning methods for scientific discovery motivated by the climate crisis, including generative flow networks (GFlowNets) for AI-driven scientific discovery and multi-fidelity active learning (2024). The latter finds high-value candidates at a fraction of the experimental budget when cheap and expensive measurements coexist, which corresponds directly to the combination of fast monitoring probes and full robotic campaigns in the proposed facility.

**Prof. Christopher Yee Wong** (Assistant Professor, Concordia, Mechanical, Industrial and Aerospace Engineering, since 2024; director of the Living with Assistive and Interactive Robots (LAIR) Lab) leads the robotics of [Major functionality 2]{.mark .new} and [Research capacity E]{.mark .new}. After his PhD at the University of Toronto (2017), postdoctoral research at Université de Sherbrooke and in Japan and France, and a research associate position at McGill, he develops safe autonomous robotic systems, with research on robot kinematics (including sensor observability analysis for articulated robots), machine learning and computer vision for robots. This expertise addresses the collision-aware autonomous manipulation required in the test section.

[Three team members are early-career researchers: Snaiki (PhD 2020), Hernandez-Garcia (PhD 2020) and Wong (Assistant Professor since 2024). The facility will give them access to experimental capabilities that are rare in Canada at an early stage of their independent careers, and each of them plans to use it in line with their current research. Snaiki will train and validate his physics-informed machine learning models of hurricane, tornado and downburst winds on the non-stationary inflows generated by the programmable flaps and on the dense three-dimensional data of the facility. Hernandez-Garcia will use the facility as the first physical testbed of his multi-fidelity active learning and GFlowNet methods, in which the next experiment is decided in a closed loop with real measurements. Wong will use the robotic arms operating in the flow as a testbed for his research on sensor observability and collision-aware motion of articulated robots. Thus, the facility will provide them with unique datasets for publications, a competitive advantage in NSERC Discovery and Alliance and FRQNT applications, and a strong asset in order to attract graduate students and postdoctoral fellows.]{.mark .new}

![](fig_team_schematic_v1.png){width="6.5in" height="4.3in"}

[**Figure [X].** Team expertise and institutions (left), the facility with its four modules and three major functionalities (center), the five research capacities that it enables (right), and the existing links through which the user base can expand (bottom). ECR: early-career researcher.]{.mark .new}

**Highly qualified personnel for installation and integration**

The software installation, hardware integration and commissioning of all four modules will be carried out in-house by qualified personnel already active in the laboratory. Since the wind tunnel was established in 1984, successive generations of graduate students, technicians and research associates have conducted experiments, manufactured physical models and maintained the facility\'s mechanical, electrical and data acquisition systems. This forty-year continuity of hands-on expertise ensures that the team has the in-house knowledge and technical support required for the integration of all modules, from wiring and communication verification between the active grid, motorized roughness elements, robotic arms, camera system and GPU server, to the installation and testing of the real-time control and data acquisition software platform (item 4b). Commissioning will proceed module by module over approximately six months (Table 1), with each module verified independently before the closed-loop system is tested end-to-end.

### 2.2 Engagement of collaborators, partners and communities

The team members have an established record of collaboration documented by joint publications that span the scope of the proposed platform. In structural wind engineering and urban aerodynamics, Stathopoulos and Doudak studied wind loads on wood-frame buildings through combined full-scale and wind tunnel measurements (Zisis et al., 2011), while Stathopoulos and Wang reviewed urban microclimate research methods covering field measurements, wind tunnel modeling and CFD (Yang et al., 2023). Stathopoulos and Ge co-authored a state-of-the-art review of wind-driven rain loading on building facades (Gholamalipour et al., 2022). In building ventilation, Qi, Wang and Stathopoulos developed a CFD-based framework for evaluating wind-driven natural ventilation potential during early building design (Cheng et al., 2018). Bridging machine learning and atmospheric science, Wang and Hernandez-Garcia demonstrated data-efficient kilometer-scale downscaling of extreme heat using structure-preserving deep learning (Marey et al., 2026). Wang and Stathopoulos published the first open wind tunnel and LES dataset of realistic urban wind flow over downtown Montreal (Potsis et al., 2026). In AI-driven experimental design, Hernandez-Garcia developed multi-fidelity active learning with GFlowNets (Hernandez-Garcia et al., 2024), the method that will drive the autonomous point selection of [Major functionality 2]{.mark .new}. Wong developed sensor observability analysis for articulated robots (Wong and Suleiman, 2024), which transfers directly to the collision-aware robotic traversing of Module 3. Poullis developed large-scale 3D reconstruction from aerial imagery (Chen and Poullis, 2022), and his experience with multi-view geometry under difficult imaging conditions will be applied to the neural-field reconstruction of smoke and flow fields from the images of Module 2 ([Research capacity C]{.mark .new}).

The platform will deepen these collaborations and engage partners outside academia through the following channels:

- *Engineering consulting firms.* [The collaboration with RWDI was recently strengthened by the Volt-Age Impact project "Transforming Built and Urban Microclimates: Advancing Resilience Science for Vulnerable Populations in a Decarbonized and Electrified Canada", led by Wang with Stathopoulos and Ge, and the platform will contribute to deepening it.]{.mark .new} Wind engineering consultancies such as RWDI and WSP will be engaged during and after the project in order to demonstrate the practical value of the autonomous facility and the DAWT for industry workflows. These firms routinely commission wind tunnel studies and rely on computational tools calibrated against experimental data; the high-resolution datasets produced by the platform will offer a new benchmark for validating and improving their methods. Collaborations will be structured through NSERC Alliance projects and service contracts, in which the firms contribute cash or in-kind support and gain priority access to the facility and its data products.

- *Municipalities.* The City of Montreal, through its urban planning department, will contribute neighborhood-scale case studies for pedestrian wind comfort and urban heat assessments under [Research capacity B]{.mark .new}. The autonomous facility will allow systematic testing of proposed urban configurations before construction, and the results will inform updates to the city\'s urban design guidelines and public space standards.

- *Code committees.* Stathopoulos has contributed to the wind provisions of the NBCC for over three decades, and Doudak contributed to CSA S850 for blast-resistant timber design and to the wood design provisions of the NBCC. The experimental data from [Research capacities A and D]{.mark .new}, particularly on non-synoptic wind loads and low-rise buildings, will feed directly into future code revision cycles through these established channels.

- *Mila.* Mila provides machine learning expertise through Hernandez-Garcia, a core academic member of Mila and an IVADO professor. Mila and Concordia already collaborate in many projects, and the platform will create further opportunities for student co-supervision and joint projects.

- *Canadian and international wind tunnel facilities.* The WindEEE Dome at Western, through Prof. Romanic\'s established collaboration with the facility, will provide complementary large-scale non-synoptic wind simulations (tornadoes, downbursts) that exceed the scale of the Concordia tunnel. Joint campaigns will compare downburst outflow measurements at both facilities in order to bridge the gap between simulator-scale and tunnel-scale reproduction of extreme winds.

### 2.3 Inclusive work environment

The team is committed to equity, diversity and inclusion in all aspects of the project, following the three pillars of Concordia\'s institutional EDI action plan and the Gina Cody School\'s commitment to advancing EDI in research labs and across industry. Positions for students, postdoctoral fellows and technicians will be advertised broadly, with inclusive job descriptions and diverse selection panels (Gaucher et al., 2011; Carnes et al., 2015). Each trainee will have a structured mentoring plan with two supervisors, at least one from outside their home group, and early-career researchers will hold seats on the facility user committee. An independent access committee will allocate tunnel time with transparent rules, and autonomous operation will allow remote and flexible scheduling, which reduces barriers for trainees with caregiving duties or disabilities. An anonymous annual survey will track team climate, and results will be reviewed by the user committee. Sex and gender considerations do not apply directly to the physical measurements; however, they are considered where human comfort criteria are involved (Karjalainen, 2012; Kingma and van Marken Lichtenbelt, 2015).

# Objective 2: Build sustainable research capacity

## 3. Infrastructure

### 3.1 Requested items and justification

All items are installed in the existing ABL wind tunnel laboratory, EV.S3-311 (1.80 m × 1.80 m cross-section, 12 m length). Item numbers are the same as in the finance module. Costs include taxes, shipping and installation.

**Module 1: Active flow control system (\$393,582).** Module 1 replaces the manual configuration of the inflow by a closed-loop system and is the basis of [Major functionality 1]{.mark .new} (Figure 2).

![](media_03_v2/media/image2.png){width="5.833333333333333in" height="2.6368405511811024in"}

**Figure 2.** Schematic of Module 1: the active grid (1a) at the inlet, the motorized roughness elements (1b) along the floor fetch and the flow monitoring probes (1c) at the turntable entrance.

*1a. Active grid (\$165,423).* A 10 × 10 array of independently actuated flaps (100 flaps) covering the full cross-section, installed at the inlet contraction downstream of the fan. Each flap is driven by a dedicated servo actuator (MDXT62GNBECA000, 60 mm frame) from fully closed to fully open. The aluminum frame is mounted on rails in order to allow removal for conventional testing, and all actuators communicate with Module 4 through a high-speed serial bus. The active grid provides the programmable turbulence, mean shear and gusts of [Research capacities A and D]{.mark .new}, which fixed spires and barriers cannot produce.

*1b. Roughness elements (\$124,706).* 72 motorized prisms (100 mm × 50 mm in plan, up to 200 mm high) distributed along the floor fetch, each driven by a linear actuator (EC-R6S-200-3-ACR-WA). By varying the pattern of deployed heights, the fetch reproduces terrain from open water to dense urban without physical reconfiguration. The elements reach the code exposure categories of [Research capacities A and B]{.mark .new} automatically.

*1c. Flow monitoring system (\$103,453).* Five multi-hole probes (FR02) at characteristic reference heights at the turntable entrance, streaming three-component velocity and static pressure to Module 4, where mean velocity, turbulence intensity, Reynolds stresses and spectra are compared with the target. The system closes the control loop and documents the inflow of every campaign, which is a prerequisite of the DAWT.

**Module 2: Environment monitoring (\$201,311).** Module 2 characterizes the three-dimensional flow around the models and adds buoyant sources (Figure 3). The helium system and the smoke generator serve the environmental monitoring of [Major functionality 1]{.mark .new}, ProCAP serves the autonomous campaigns of [Major functionality 2]{.mark .new}, and the ProCAP maps and smoke images feed the DAWT of [Major functionality 3]{.mark .new}.

![](media_03_v2/media/image3.png){width="5.833333333333333in" height="3.3429483814523184in"}

**Figure 3.** Schematic of Module 2 over an urban model on the turntable: a ProCAP measurement plane (2a), a smoke source (2b, S1) and a helium injection point (2c, H1).

*2a. ProCAP (\$190,521).* A probe-camera acquisition platform that registers the probe tip position with machine-vision cameras while acquiring velocity data, and builds dense three-dimensional mean velocity maps over the urban model. The robotic arms only position the probe. ProCAP adds the synchronization of the probe and the cameras, and the software that records velocity while the probe moves continuously and builds the mean velocity map in real time. Thus, combined with the robotic arms, it replaces hours of stop-and-measure traversing. ProCAP provides the wake, channeling and downwash fields of [Research capacity B]{.mark .new} and the ground truth of the DAWT ([Research capacity C]{.mark .new}).

*2b. Smoke generator (\$7,590).* A heavy-smoke generator (Ultratec 9D Power Fogger Industrial) upstream of the turntable, producing dense tracer fog that remains coherent at typical tunnel velocities (2 to 15 m/s). The generator serves the visualization of wakes, recirculation and the dispersion of buoyant sources ([Major functionality 1]{.mark .new}), and the multi-view images of the neural-field reconstruction ([Research capacity C]{.mark .new}).

*2c. Helium supply system (\$3,200).* Compressed helium with precision regulators and repositionable injection manifolds. Helium is used as a density-scaled analog of heated air in order to model buoyant sources, such as plumes, exhausts and ventilation openings, without heat sources, as in the recent study of the team in this wind tunnel (Zheng et al., 2027). The system enables the anthropogenic heat, buoyant ventilation and buoyant dispersion studies of [Major functionality 1]{.mark .new} and [Research capacity B]{.mark .new}.

**Module 3: Robotics-integrated autonomous data collection (\$379,177).** Module 3 is the basis of [Major functionality 2]{.mark .new} (Figure 4).

![](media_03_v2/media/image4.png){width="5.833333333333333in" height="4.370311679790026in"}

**Figure 4.** Schematic of Module 3 at the downstream end of the test section: the two robotic arms (3a, Arm A and Arm B) positioning the 14-hole probes (3b) over the turntable, and the five cameras (3c).

*3a. Robotic arms (\$249,160).* Two six-axis arms (FANUC CRX-30iA) on pedestals at the downstream exit of the test section, with sub-millimeter repeatability, reach covering the turntable measurement volume, and custom low-interference end-effectors. Dual arms allow simultaneous measurements and reference measurements with one arm stationary. The arms position the probes autonomously in all [research capacities]{.mark .new}.

*3b. High-precision probes (\$127,312).* 14-hole probes (Omni iProbe) with an extended angular acceptance range, which resolve the three velocity components and static pressure in separated flows, street canyons and wakes where flow angles exceed the range of conventional five-hole probes. The probes acquire time series at more than 1 kHz, which is sufficient to resolve the turbulence statistics of the flow. Several units allow rotation during long campaigns while calibration is maintained. The probes provide mean velocity and turbulence statistics in complex urban flow ([Research capacities A to D]{.mark .new}).

*3c. Cameras (\$2,705).* Five cameras (11-506BFS-U3) fixed to the test-section walls. The cameras verify the robot positions for collision avoidance ([Major functionality 2]{.mark .new}) and record multi-view smoke images ([Research capacity C]{.mark .new}).

**Module 4: Data-Assimilated Wind Twin (\$355,930).** Module 4 connects all modules into a single self-regulating platform (Figure 5).

![](fig5_module4_v4.png){width="6.5in" height="4.947916666666667in"}

**Figure 5.** Module 4 connects the measurements in the wind tunnel (left) with the tunnel controls and the DAWT database (right). [Major functionality 1]{.mark .new} adjusts the active grid and the roughness elements until the measured inflow matches the target profile. [Major functionality 2]{.mark .new} moves the probes on the robotic arms to new locations around the model. [Major functionality 3]{.mark .new} combines all observations into one 3D flow field, which is stored in the DAWT database.

*4a. GPU server (\$305,930).* A 4U server (ASUS ESC8000A-E13P) with four NVIDIA H200 NVL GPUs (141 GB each) and an NVLink bridge, housed in the existing control room. It runs the real-time control of 172 actuators from the probe streams, the training and execution of the reinforcement learning policies, the neural-field reconstruction and the DAWT database. The server provides the computing power of all three [major functionalities]{.mark .new}, in particular the real-time control of [Major functionalities 1 and 2]{.mark .new} and the DAWT of [Major functionality 3]{.mark .new} ([Research capacities C and E]{.mark .new}).

*4b. Software, integration and installation (\$50,000).* A baseline real-time control and data acquisition software platform, on which the in-house learning algorithms are built, and the installation, wiring, commissioning and verification of communication between all modules, carried out by two laboratory technicians over three months. The software configuration will be finalized once the hardware of Modules 1 to 3 is procured. The software and integration connect Modules 1 to 4 into the single control framework on which all three [major functionalities]{.mark .new} operate.

**Renovation (\$150,000).** Adaptation of EV.S3-311 required to house and use the infrastructure, identified by Concordia Facilities. Details, cost breakdown, timeline and floor plans are provided in the renovation plans document.

Table 3 matches each item to the [major functionalities and research capacities]{.mark .new} that it serves and to the methodology that it enables.

***Table 3**. Infrastructure matched to research activities and methodologies*

*(● essential, ○ supporting; [F1 to F3: major functionalities; A to E: research capacities]{.mark .new}, Section 1.1.)*

  -------------------------------------------------------------------------------------------------------
  Item                            F1      F2     F3    A   B   C   D   E  Methodology enabled
  -------------------------- ------------ ----- ----- --- --- --- --- --- -------------------------------
  1a Active grid                  ●              ○     ●   ○   ○   ●   ○  Programmable inflow, gusts
                                                     
  1b Roughness elements           ●              ○     ●   ●   ○   ○   ○  Automatic exposure categories
                                                     
  1c Monitoring probes            ●       ○      ●     ●   ●   ●   ●   ●  Closed-loop feedback
                                                     
  2a ProCAP                               ○      ●         ●   ●          3D mean velocity maps
                                                     
  2b Smoke generator          ○                  ●         ●   ●          Visualization, neural fields
                                                     
  2c Helium system            ●                  ○         ●   ○          Buoyant sources
                                                     
  3a Robotic arms                         ●      ●     ○   ●   ●   ○   ●  Autonomous traversing
                                                     
  3b 14-hole probes                       ●      ●     ●   ●   ●   ●      Statistics in separated flow
                                                     
  3c Cameras                              ●      ●         ○   ●       ●  Safety, multi-view imaging
                                                     
  4a GPU server                   ●       ●      ●     ○   ○   ●   ○   ●  Control, RL, assimilation
                                                     
  4b Software, integration        ●       ●      ●                     ●  Unified control framework
  -------------------------------------------------------------------------------------------------------

### 3.2 Complementarity with existing infrastructure

The existing laboratory provides the tunnel itself (1.80 m × 1.80 m, 12 m length), turntable, pressure scanning system, the model workshop and the control room. None of the requested items duplicates this equipment; each adds a capability that the facility does not have (automated inflow, three-dimensional field measurement, buoyant sources, robotic sensing and integrated control), while the existing pressure measurement systems remain in use for [Research capacity A]{.mark .new}.

## 4. Sustainability

### 4.1 Management, operation and maintenance

The facility will be managed by the two team leaders, with a technical manager responsible for daily operation, safety and maintenance. A facility committee comprising all ten team members will oversee strategic decisions, access policies and research priorities. The committee will meet regularly, maintain a shared calendar and produce detailed progress and operation reports for the facility. At least one early-career researcher and one external user will be invited as standing observers. A safety plan for unattended operation, helium and smoke will be approved by Concordia Environmental Health and Safety before commissioning. Preventive maintenance will follow vendor schedules: annual service of the robotic arms, inspection of the actuators of the grid and the roughness fetch, and periodic calibration of all probes, which are stored in a dedicated cabinet in EV.S3-311. The expected useful life is at least 30 years for the mechanical modules, consistent with the demonstrated longevity of well-maintained wind tunnel infrastructure (the Concordia tunnel itself has operated continuously since 1984, and the DNW Large Low-Speed Facility in the Netherlands was designed for 20 years but remains in full operation after more than 50). The expected useful life of the GPU server is approximately five years, in line with the industry-standard depreciation schedule for data center accelerators. The GPU server will be renewed through the Concordia Infrastructure Operating Fund, NSERC and FRQNT grants, and user fee revenue. The upgraded facility will also serve as a foundation for new research funding from NSERC (Discovery, Alliance and CREATE programs), FRQNT (Team and Strategic Cluster grants), CFI and other sources, as well as revenue from commercial wind tunnel services for the private sector, which will sustain the platform beyond the life of the present award.

### 4.2 Appropriate use: access policy and levels of use

The facility currently supports eight researchers and two trainees, who collectively use the tunnel for approximately 1,300 hours per year. Autonomous operation will increase the effective capacity substantially, since campaigns can run unattended 24 hours a day and on weekends, and each campaign can conclude faster with guaranteed repeatability. By Year 3, the team expects the user base to grow to include all ten team members and their research groups at Concordia and partner institutions, external academic users from other Canadian and international universities, and private sector clients commissioning commercial wind studies. In addition, remote users will access the DAWT database for computational validation and data-driven modeling without requiring physical tunnel time.

Access will follow a published policy: online booking, priority rules set by the facility committee, and transparent fees differentiated by user category (internal, external academic and commercial). The equitable access measures of Section 2.3 will apply to all users. Commercial testing will be scheduled at lower priority so that it does not displace research use, and its revenue share is declared in the finance module.

### 4.3 Responsible and ethical data management

The project does not collect personal or health data; the cameras record only the interior of the test section. Raw and processed data will be stored on Concordia-approved systems with access limited to authorized users and multi-factor authentication, with automatic backups and a copy on Alliance storage. Each DAWT entry will carry standard metadata (inflow, morphology, wind direction, instruments, calibration and uncertainty) following the FAIR principles (Wilkinson et al., 2016). Data from confidential industry tests will be kept separate from the open DAWT, according to the contract terms.

### 4.4 Financial sustainability

The operation and maintenance costs over the first five years are estimated at \$35,000 per year (CAMS table "Financial resources for operation and maintenance"), mainly for technician salary share, service contracts, probe calibration, replacement parts, helium and smoke fluid, and electricity. These costs will be covered by the Infrastructure Operating Fund (about \$177,600 over the life of the award). Research costs, such as student stipends and models, are funded separately by the team's research grants (e.g., NSERC Discovery and Alliance grants, FRQNT programs) and are not included in this plan.

# Objective 3: Generate relevant and impactful benefits for Canadians

## 5. Benefits

### 5.1 Relevant benefits and real-world impact

*Safer and more economical buildings.* Improved wind loading data, including for non-synoptic events, will support the revision of the wind provisions of the NBCC, which affects the cost and safety of construction across Canada. The derecho of 21 May 2022, which crossed southern Ontario and Quebec and caused fatalities and widespread damage, showed how exposed Canadian communities are to thunderstorm winds whose profiles and time histories differ from the synoptic winds on which conventional design is based. Wind caused most of its property damage, and its insured losses exceeded \$875 million (IBC, 2022). Post-tropical storm Fiona followed in September 2022, with wind gusts above 100 km/h in Atlantic Canada and eastern Quebec and more than \$800 million in insured damage (IBC, 2023). In 2024, 129 tornadoes were verified in Canada, the second highest number on record, over the longest tornado season documented since at least 1980 (Western University, 2025). In June 2026, two days of storms with tornadoes, hail and damaging winds caused more than \$840 million in insured losses in Manitoba and Saskatchewan (IBC, 2026a). Also, annual insured losses from severe weather in Canada above \$1 billion have become the norm, and they totaled \$37 billion between 2016 and 2025, compared with \$14 billion over the previous decade (IBC, 2026b).

*Comfortable and safe public spaces.* Systematic pedestrian wind data will help municipalities and designers avoid uncomfortable and hazardous wind conditions around new developments.

*Health and climate adaptation.* Data on natural ventilation, heat island dynamics and pollutant dispersion, including buoyant releases, will support strategies that reduce heat and pollution exposure, particularly in vulnerable neighborhoods.

*Economic benefits.* An open, validated national database reduces the cost of model validation for Canadian engineering firms and software developers, and the autonomous experimentation methods and controllers developed here can be transferred to other test facilities. [Since the platform is modular, other Canadian wind tunnels can adopt one or more of its modules according to their needs.]{.mark .new}

### 5.2 Knowledge mobilization, technology transfer and engagement

Results will be mobilized through four pathways. First, through code development, by contributions of team members to NBCC and CSA committees. Second, through partnerships with engineering firms and municipalities, structured as NSERC Alliance projects and contracts, in which partners co-define case studies and adopt the results in practice. Third, through open science, with versioned DAWT releases, open-source control and reconstruction software, and peer-reviewed publications. Fourth, through outreach to practitioners, with an annual workshop on wind tunnel and CWE practice and short courses.

### 5.3 Training of highly qualified personnel

The platform offers a training environment that combines experimental wind engineering, robotics and machine learning, which does not exist elsewhere in Canada. The new infrastructure will enrich this environment in three ways. First, trainees will gain hands-on experience with closed-loop experimental systems, including programmable active grids, robotic probe traversing and real-time GPU-based control, skills that are increasingly demanded in both research and industry. Second, the autonomous operation of the facility will expose trainees to the full cycle of AI-driven experimentation: formulating a measurement objective, encoding it as a reward or acquisition function, running an autonomous campaign and critically evaluating the result against conventional methods. Third, the interdisciplinary structure of the team, spanning structural engineering, atmospheric science, robotics, computer vision and machine learning, will give each trainee regular exposure to methods and perspectives outside their home discipline through joint supervision, shared campaigns and the facility committee meetings. Table 4 gives the expected numbers over five years.

***Table 4**. Highly qualified personnel to be trained over five years.*

  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------
               HQP type               Number                                                          Main skills
  ---------------------------------- -------- ---------------------------------------------------------------------------------------------------------------------------
   Technicians, research associates     3                   Robotic systems, actuator maintenance, data acquisition hardware, facility operation and safety

        Undergraduate students          15                         Wind tunnel testing, instrumentation, physical model fabrication, data collection

          Master\'s students            10                  Experimental wind engineering, data processing, CWE validation, urban microclimate measurement

          Doctoral students             8      Learning-based control, data assimilation, neural-field reconstruction, extreme wind modeling, autonomous campaign design

         Postdoctoral fellows           4                  Campaign design and supervision, DAWT development, multi-sensor data fusion, technology transfer
  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------

Past trainees of the team hold positions in engineering consulting firms (RWDI, WSP, NCK Engineering, Gradient Wind), government agencies (National Research Council, Environment and Climate Change Canada) and universities in Canada and internationally. The same career paths are expected for the trainees of this project, with additional opportunities in robotics, AI and autonomous systems that reflect the broader skill set acquired through the platform. The mentoring and equitable recruitment actions of Section 2.3 apply to all trainees.

# References

Aboutabikh, M., Ghazal, T., Chen, J., Elgamal, S., Aboshosha, H. (2019). Designing a blade-system to generate downburst outflows at boundary layer wind tunnel. Journal of Wind Engineering and Industrial Aerodynamics, 186, 169-191. https://doi.org/10.1016/j.jweia.2019.01.005

ASCE (2022). Minimum Design Loads and Associated Criteria for Buildings and Other Structures (ASCE/SEI 7-22). American Society of Civil Engineers.

ASCE (2026). Prestandard for Use of Computational Wind Engineering in Building Design. American Society of Civil Engineers, Reston, VA. https://doi.org/10.1061/9780784487150

Blocken, B. (2014). 50 years of computational wind engineering: Past, present and future. Journal of Wind Engineering and Industrial Aerodynamics, 129, 69-102.

Blocken, B., Stathopoulos, T., van Beeck, J.P.A.J. (2016). Pedestrian-level wind conditions around buildings: Review of wind-tunnel and CFD techniques and their accuracy for wind comfort assessment. Building and Environment, 100, 50-81.

Burger, B., et al. (2020). A mobile robotic chemist. Nature, 583, 237-241.

Burlando, M., Romanic, D., Solari, G., Hangan, H., Zhang, S. (2017). Field data analysis and weather scenario of a downburst event in Livorno, Italy, on 1 October 2012. Monthly Weather Review, 145, 3507-3527.

Cao, S., Nishi, A., Hirano, K., Ozono, S., Miyagi, H., Kikugawa, H., Matsuda, Y., Wada, Y. (2001). An actively controlled wind tunnel and its application to the reproduction of the atmospheric boundary layer. Boundary-Layer Meteorology, 101, 61-76. https://doi.org/10.1023/A:1019288828837

Carnes, M., Devine, P.G., Baier Manwell, L., et al. (2015). The effect of an intervention to break the gender bias habit for faculty at one institution: A cluster randomized, controlled trial. Academic Medicine, 90(2), 221-230.

Catarelli, R.A., Fernández-Cabán, P.L., Phillips, B.M., Bridge, J.A., Masters, F.J., Gurley, K.R., Prevatt, D.O. (2020). Automation and new capabilities in the University of Florida NHERI Boundary Layer Wind Tunnel. Frontiers in Built Environment, 6, 558151. https://doi.org/10.3389/fbuil.2020.558151

Chen, Q., Poullis, C. (2022). Motion estimation for large displacements and deformations. Scientific Reports, 12(1), 9291.

Cheng, J., Qi, D., Katal, A., Wang, L.L., Stathopoulos, T. (2018). Evaluating wind-driven natural ventilation potential for early building design. Journal of Wind Engineering and Industrial Aerodynamics, 182, 160-169.

Davenport, A.G. (1961). The application of statistical concepts to the wind loading of structures. Proceedings of the Institution of Civil Engineers, 19(4), 449-472.

De Gaetano, P., Repetto, M.P., Repetto, T., Solari, G. (2014). Separation and classification of extreme wind events from anemometric records. Journal of Wind Engineering and Industrial Aerodynamics, 126, 132-143. <https://doi.org/10.1016/j.jweia.2014.01.006>

Diffenbaugh, N.S., Scherer, M., Trapp, R.J. (2013). Robust increases in severe thunderstorm environments in response to greenhouse forcing. Proceedings of the National Academy of Sciences, 110(41), 16361-16366.

Fujita, T.T. (1985). The Downburst: Microburst and Macroburst. SMRP Research Paper 210, University of Chicago.

Gaucher, D., Friesen, J., Kay, A.C. (2011). Evidence that gendered wording in job advertisements exists and sustains gender inequality. Journal of Personality and Social Psychology, 101(1), 109-128.

Gholamalipour, P., Ge, H., Stathopoulos, T. (2022). Wind-driven rain (WDR) loading on building facades: A state-of-the-art review. Building and Environment, 221, 109314.

Hernandez-Garcia, A., Saxena, N., Jain, M., Liu, C.-H., Bengio, Y. (2024). Multi-fidelity active learning with GFlowNets. Transactions on Machine Learning Research, 07/2024.

Humml, J., Schaufelberger, F., Rösgen, T., Meyer, D.W. (2023). Real-time flow measurement system: Physics-informed reconstruction and sampling strategy. Flow, 3, E3. https://doi.org/10.1017/flo.2022.32

Hunt, J.C.R., Poulton, E.C., Mumford, J.C. (1976). The effects of wind on people; new criteria based on wind tunnel experiments. Building and Environment, 11(1), 15-28.

IBC (2022). Derecho storm ranks 6th largest insured loss event in Canadian history. Insurance Bureau of Canada, 15 June 2022. https://www.ibc.ca/news-insights/news/derecho-storm-ranks-6th-largest

IBC (2023). Insured damages from Hurricane Fiona now over \$800 million. Insurance Bureau of Canada, 5 January 2023. https://www.ibc.ca/news-insights/news/insured-damages-from-hurricane-fiona-now-over-800-million

IBC (2026a). Severe weather losses in Manitoba and Saskatchewan climb above \$840 million. Insurance Bureau of Canada, 4 August 2026. https://www.ibc.ca/news-insights/news/severe-weather-losses-in-manitoba-and-saskatchewan-climb-above-840-million

IBC (2026b). Severe weather-related insured losses in Canada exceed \$2.4 billion in 2025. Insurance Bureau of Canada, 20 January 2026. https://www.newswire.ca/news-releases/severe-weather-related-insured-losses-in-canada-exceed-2-4-billion-in-2025-860293953.html

Janssen, W.D., Blocken, B., van Hooff, T. (2013). Pedestrian wind comfort around buildings: Comparison of wind comfort criteria based on whole-flow field data for a complex case study. Building and Environment, 59, 547-562.

Jensen, M. (1958). The model-law for phenomena in natural wind. Ingenioren, 2, 121-128.

Jordan, S.C., Johnson, T., Sterling, M., Baker, C.J. (2008). Evaluating and modelling the response of an individual to a sudden change in wind speed. Building and Environment, 43(9), 1521-1534.

Karjalainen, S. (2012). Thermal comfort and gender: A literature review. Indoor Air, 22(2), 96-109.

Kingma, B., van Marken Lichtenbelt, W. (2015). Energy consumption in buildings and female thermal demand. Nature Climate Change, 5, 1054-1056.

Le, V., Caracoglia, L. (2019). Generation and characterization of a non-stationary flow field in a small-scale wind tunnel using a multi-blade flow device. Journal of Wind Engineering and Industrial Aerodynamics, 186, 1-16. https://doi.org/10.1016/j.jweia.2018.12.017

Macdonald, R.W., Griffiths, R.F., Hall, D.J. (1998). An improved method for the estimation of surface roughness of obstacle arrays. Atmospheric Environment, 32(11), 1857-1864.

Makita, H. (1991). Realization of a large-scale turbulence field in a small wind tunnel. Fluid Dynamics Research, 8, 53-64.

Marey, A., Lu, H., Gaur, A., Goubran, S., Aloui, M., Potsis, T., Rolnick, D., Hernandez-Garcia, A., Wang, L.L. (2026). Less is more: error-distance scaling relation for data-efficient kilometer-scale downscaling of extreme heat. arXiv:2609.40140.

Marucci, D., Carpentieri, M. (2020). Stable and convective boundary-layer flows in an urban array. Journal of Wind Engineering and Industrial Aerodynamics, 200, 104140. https://doi.org/10.1016/j.jweia.2020.104140

Mildenhall, B., et al. (2020). NeRF: Representing scenes as neural radiance fields for view synthesis. European Conference on Computer Vision (ECCV).

NRC (2020). National Building Code of Canada 2020. National Research Council of Canada.

Potsis, T., Tominaga, Y., Stathopoulos, T. (2023). Computational wind engineering: 30 years of research progress in building structures and environment. Journal of Wind Engineering and Industrial Aerodynamics, 234, 105346. <https://doi.org/10.1016/j.jweia.2023.105346>

Potsis, T., Aldoum, M., Wang, L.L., Stathopoulos, T. (2026). Wind tunnel measurements and LES modelling of realistic urban wind flow over downtown Montreal \[Dataset\]. Zenodo. <https://doi.org/10.5281/zenodo.23424666>

Raissi, M., Yazdani, A., Karniadakis, G.E. (2020). Hidden fluid mechanics: Learning velocity and pressure fields from flow visualizations. Science, 367(6481), 1026-1030.

Rajasekara Babu, K.B., Hu, G., Noack, B.R., Kwok, K.C.S. (2025). From active grids to fan-array wind generators: A review of turbulence generation, control, and artificial intelligence integration in wind tunnels. Physics of Fluids, 37(8), 081304. https://doi.org/10.1063/5.0279910

Reid, C.E., O\'Neill, M.S., Gronlund, C.J., et al. (2009). Mapping community determinants of heat vulnerability. Environmental Health Perspectives, 117(11), 1730-1736.

Romanic, D., Hangan, H. (2020). Experimental investigation of the interaction between near-surface atmospheric boundary layer winds and downburst outflows. Journal of Wind Engineering and Industrial Aerodynamics, 205, 104323.

Settles, B. (2009). Active Learning Literature Survey. Computer Sciences Technical Report 1648, University of Wisconsin-Madison.

Shields, M.D., Gurley, K.R., Catarelli, R., Chauhan, M., Ojeda-Tuz, M., Masters, F.J. (2023). Active learning applied to automated physical systems increases the rate of discovery. Scientific Reports, 13, 8402. https://doi.org/10.1038/s41598-023-35257-7

Sills, D.M.L., Kopp, G.A., et al. (2020). The Northern Tornadoes Project: Uncovering Canada\'s true tornado climatology. Bulletin of the American Meteorological Society, 101(12). doi:10.1175/BAMS-D-20-0012.1

Solari, G. (2020). Thunderstorm downbursts and wind loading of structures: Progress and prospect. Frontiers in Built Environment, 6, 63.

Stathopoulos, T. (1997). Computational wind engineering: Past achievements and future challenges. Journal of Wind Engineering and Industrial Aerodynamics, 67-68, 509-532.

Sutton, R.S., Barto, A.G. (2018). Reinforcement Learning: An Introduction, 2nd ed. MIT Press.

Tominaga, Y., Stathopoulos, T. (2013). CFD simulation of near-field pollutant dispersion in the urban environment: A review of current modeling techniques. Atmospheric Environment, 79, 716-730.

Western University (2025). Northern Tornadoes Project tracks longest Canadian tornado season. Western News, 6 February 2025. https://news.westernu.ca/2025/02/tornado-canada-2024/

Wilkinson, M.D., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. Scientific Data, 3, 160018.

Wong, C.Y., Suleiman, W. (2024). Sensor observability analysis for maximizing task-space observability of articulated robots. IEEE Transactions on Robotics, 40, 4208-4223.

Yang, S., Wang, L.L., Stathopoulos, T., Marey, A.M. (2023). Urban microclimate and its impact on built environment \-- A review. Building and Environment, 238, 110334.

Zheng, K., Geng, X., Aldoum, M., Potsis, T., Stathopoulos, T., Wang, L.L., Zhang, X., Qi, D. (2027). A helium-based wind tunnel study on anthropogenic heat dispersion in urban environment. Building and Environment, 308, 115578. https://doi.org/10.1016/j.buildenv.2026.115578

Zisis, I., Stathopoulos, T., Smith, I., Doudak, G. (2011). Cladding pressures and primary structural system forces of a wood building exposed to strong winds. Canadian Journal of Civil Engineering, 38(9), 974-983.
