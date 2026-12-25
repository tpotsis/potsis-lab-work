### 1.1 Research program, innovative aspects and breakthrough potential

**Context**

Buildings and cities in the atmospheric boundary layer (ABL) are exposed to wind, and design criteria need to be addressed in order to establish safe and economical structures and comfortable, healthy outdoor environments. Since the model law of Jensen (1958) and the statistical framework of Davenport (1961), the ABL wind tunnel has been the reference tool of wind engineering, and the wind provisions of the National Building Code of Canada (NRC, 2020) and of ASCE 7 (ASCE, 2022) rest largely on wind tunnel data, some of them collected in the existing Concordia wind tunnel. Also, wind tunnel experiments are the main source of validation data for computational wind engineering (CWE), which has grown into a practical design tool over the last three decades (Stathopoulos, 1997; Blocken, 2014) and is now the subject of a prestandard for the structural design of buildings (ASCE, 2026). For example, pedestrian-level wind comfort assessments rely on wind tunnel and CFD studies whose accuracy depends directly on the quality of the experimental reference (Blocken et al., 2016), while near-field pollutant dispersion models still lack systematic experimental datasets over realistic urban geometries (Tominaga and Stathopoulos, 2013).

**The gap**

Although the experimental approach has remained largely stable, new questions are now posed to wind tunnel technology, while the way experiments are conducted has changed little. From the team's perspective, three shortcomings limit current ABL facilities, in some cases more than others.

First, the target inflow is obtained through manual iterations of spires, barriers and roughness fetch, which is slow, operator-dependent and unable to reproduce transient non-synoptic events, such as the downbursts and gust fronts described by Fujita (1985), which are becoming more relevant for design conditions due to the impact of climate change in terms of frequency and intensity of severe convective environments (Diffenbaugh et al., 2013; Solari, 2020), while severe convective storms in Canada are already more frequent than historical records suggest (Sills et al., 2020). Second, measurements are acquired point by point with manually positioned probes, so that a comprehensive survey of a single urban configuration requires weeks of operator time. Third, the resulting datasets are case-specific and too small in order to validate CWE models systematically or to train generalizable data-driven models, which require thousands of consistent and well-documented cases. This inspired the proposed platform.

**The proposed research program**

The project transforms the Concordia ABL wind tunnel, the first dedicated ABL facility in Québec and one of very few in Canadian universities, into a Robotics-Integrated Autonomous (RIA) research platform with a continuously growing Data-Assimilated Wind Twin (DAWT). The research program rests on four modules (Figure 1) and is based on three pillars that relate to five research themes in total.

![**Figure 1.** The four modules of the proposed platform and their location in the Concordia ABL wind tunnel.](fig_modules.png){width=6in}

**Pillar 1: Advanced atmospheric simulation**

A programmable active grid of 100 independently actuated flaps and 72 motorized roughness elements, governed by continuous feedback from five multi-hole probes, will converge autonomously toward prescribed profiles of mean velocity, turbulence intensity, integral length scale and spectra, corresponding to the exposure categories of building codes or to field-measured datasets. Active grids have been used to generate large-scale turbulence since the work of Makita (1991). Also, automated roughness fetches and computer-controlled fan arrays have been developed in recent years (Catarelli et al., 2020; Rajasekara Babu et al., 2025), and downburst-like outflows have been generated in conventional tunnels with active blade systems (Aboutabikh et al., 2019; Le and Caracoglia, 2019). Some questions remain open, however, since these systems control the inflow alone. Here, the active grid and the motorized roughness fetch are controlled within the same loop that steers the robotic probes and updates the DAWT, and spatially and temporally varying flap patterns are used in order to generate transient gust signatures representative of the near-surface features of downbursts and gust fronts.

**Pillar 2: Robotics-integrated autonomous experimentation**

Two six-axis robotic arms will position high-precision 14-hole probes throughout the measurement volume. Active learning (Settles, 2009) will select the most informative measurement locations given the current state of knowledge, and reinforcement learning (Sutton and Barto, 2018) will optimize the facility settings toward prescribed experimental objectives, while machine-vision cameras verify positioning and prevent collisions. Autonomous laboratories have transformed experimentation in chemistry and materials science (e.g., Burger et al., 2020). In wind engineering, active learning has recently been used to select roughness configurations in a boundary layer wind tunnel (Shields et al., 2023), and a robot-guided multi-hole probe has been steered by real-time uncertainty estimates in an aerodynamic wind tunnel (Humml et al., 2023). In both cases, the inflow and the sampling were treated separately. The proposed platform links them: the same loop decides the inflow and where to measure with the robotic arms, and assimilates each measurement into the DAWT.

**Pillar 3: Data-Assimilated Wind Twin**

The multi-sensor observations, namely the monitoring probes, the robotic 14-hole probes, the ProCAP three-dimensional mean velocity maps and the multi-view smoke imagery, will be assimilated into physically consistent three-dimensional reconstructions of each tested scenario. Neural-field methods, such as neural radiance fields (Mildenhall et al., 2020) and physics-informed reconstruction of velocity from flow visualization (Raissi et al., 2020), make this assimilation feasible today. Each reconstruction is stored with its full metadata (inflow, morphology, wind direction), and non-stationary events are stored as phase-averaged reconstructions over repeated runs. Thus, the DAWT grows with every experiment into a persistent, queryable and expandable research resource.

**Research themes**

**Theme A: Structural wind engineering and code development (Wang, Stathopoulos, Doudak)**

High-resolution wind loading datasets on buildings under conventional and extreme wind scenarios, in order to examine the adequacy of code provisions for exposure, shielding and non-synoptic events, including for mass timber and low-rise buildings.

**Theme B: Environmental wind engineering and urban microclimate (Wang, Ge, Snaiki, Qi)**

Systematic investigation of pedestrian-level wind comfort, natural ventilation of buildings and street canyons, pollutant dispersion and urban heat island dynamics. The team has recently used helium in this wind tunnel in order to model the dispersion of buoyant anthropogenic heat in an urban environment (Zheng et al., 2027). Building on this work and on recent advances in the simulation of stable and convective boundary layers in wind tunnels (Marucci and Carpentieri, 2020), stratification effects can potentially be studied in the future.

**Theme C: Urban turbulence and data assimilation (Wang, Stathopoulos, Poullis)**

Fundamental study of urban turbulence structure and development of neural-field methods that reconstruct continuous velocity and concentration fields from sparse probes and multi-view smoke images; generation of validation datasets for CWE models used by the team and by the wider community.

**Theme D: Extreme wind modeling (Stathopoulos, Romanic, Snaiki)**

Reproduction of the near-surface characteristics of downburst outflows and gust fronts, such as the nose-shaped velocity profile and the rapid ramp-up and decay of wind speed. The facility will also enable the study of how urban roughness modifies these outflow features, as well as the resulting building loads.

**Theme E: Autonomous systems and AI in physical experiments (Hernandez-Garcia, Wong)**

The facility as a testbed for reinforcement learning, active learning and multi-robot coordination under real physical noise, delays and safety constraints, which simulated environments cannot reproduce.

**Breakthrough potential**

Three outcomes would represent clear advances at the international level. First, the first experimental database of urban wind fields that spans hundreds of combinations of urban morphology, inflow condition and wind direction, which would allow CWE and data-driven models to be validated and trained across, rather than within, configurations. Second, automated and repeatable generation of downburst-like outflows over systematically varied urban terrain, which would provide the ensemble statistics of non-stationary wind loads that single experiments cannot. Third, a demonstration that autonomous experimentation can reduce the cost of a full wind tunnel campaign significantly while improving repeatability, making way for industrial integration.

**National and international positioning**

Several wind tunnels in Europe, the United States and Canada have developed some of the components proposed here, such as active grids, automated roughness fetches, fan arrays and environmental wind tunnels with controlled stratification (e.g., Catarelli et al., 2020; Marucci and Carpentieri, 2020). Actively controlled multiple-fan wind tunnels were introduced more than two decades ago (Cao et al., 2001), and over the last decade research groups in China have made significant progress with them and have successfully implemented parts of the concept proposed here (Rajasekara Babu et al., 2025). The proposed renovation builds on this experience. To the team's knowledge, however, no existing wind tunnel combines all four modules in one facility, and in particular a data-assimilated wind twin (Module 4) that connects the inflow control, the robotic sampling and the flow reconstruction in a single loop. Module 4 is thus the main step forward of this proposal.

