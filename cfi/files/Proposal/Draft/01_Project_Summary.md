<!--
CAMS upload: Project module > Project summary (PDF)
Limit: 3 pages in English. Audience: Multidisciplinary Assessment Committee (MAC) and S-MAC (non-specialists).
"This summary must address how the proposal meets the competition objectives." It is the ONLY section given to the S-MAC.
Header on every page: Concordia University | Project summary | 48097 ; empty footer ; Letter, 1" margins, 12 pt.
Budget figures from CFI_PS_TS_LW.pdf (final). Items in [brackets] must be completed or verified.
Target length: about 1,300 words + Figure 1 (module schematic, reduced) to fit 3 pages.
-->

# Project summary

## Next-Generation ABL Wind Tunnel: Robotics-Integrated Autonomous Experimentation and Data-Assimilated 3D Wind Twin

### Context and need

Wind is both a resource and a hazard for Canadian cities. It governs the structural loads on buildings, the comfort and safety of pedestrians, the natural ventilation of street canyons and the dispersion of pollutants, while extreme non-synoptic events such as thunderstorm downbursts and gust fronts are expected to become more frequent under climate change. Atmospheric boundary layer (ABL) wind tunnels remain the reference tool for these problems, and building codes such as the NBCC and ASCE 7 rely on them. However, conventional ABL testing depends on manual configuration of spires, barriers and roughness elements, and on manual traversing of probes. A single survey of one urban configuration can require weeks of specialised operator time. Thus, existing facilities produce datasets that are case-specific and too small in order to validate numerical models systematically or to train generalisable data-driven models.

Concordia University operates the first dedicated ABL wind tunnel in Québec (EV.S3-311, 1.8 m × 1.8 m cross-section), one of very few in Canadian universities, with decades of contributions to structural and environmental wind engineering. This project transforms that facility into a Robotics-Integrated Autonomous (RIA) research platform with a continuously growing Data-Assimilated Wind Twin (DAWT). The project does not create a facility from scratch; it upgrades an existing, internationally recognised laboratory, which reduces implementation risk.

### Research program

The research program rests on three interconnected pillars. The first is advanced atmospheric simulation, where a programmable active grid and motorized roughness elements, governed by real-time flow monitoring, autonomously converge toward prescribed wind profiles, including thunderstorm downbursts and gust fronts that no facility in Québec can currently reproduce. The second is robotics-integrated autonomous experimentation, in which two six-axis robotic arms, coordinated by reinforcement learning and active learning algorithms, execute full measurement campaigns over urban configurations, replacing weeks of manual effort with hours of unattended operation. The third is the DAWT, a digital replica of urban wind environments that assimilates probe measurements, ProCAP three-dimensional velocity reconstructions and neural-field models derived from multi-view smoke imagery into a persistent, queryable and expandable research resource.

The platform serves various research areas led by a team from Concordia, McGill, the University of Ottawa, ÉTS, Université de Sherbrooke and Mila (Université de Montréal): structural wind engineering and code development (Wang, Stathopoulos, Doudak); pedestrian-level wind comfort, natural ventilation, pollutant dispersion and urban heat island dynamics under controlled thermal stratification (Wang, Ge, Snaiki, Qi); urban turbulence and neural-field flow reconstruction (Wang, Stathopoulos, Poullis); extreme wind modelling (Stathopoulos, Romanic); and reinforcement learning, active learning and robot coordination in physical experiments (Hernandez-Garcia, Wong).

### Requested infrastructure

The infrastructure is organised in four integrated modules (Figure 1), all installed in the existing laboratory.

| Module | Main components | Cost (CAD, incl. taxes) |
|---|---|---|
| 1. Active flow control | 10 × 10 motorized active grid (100 flaps); 72 motorized roughness prisms; 5 multi-hole monitoring probes for closed-loop feedback | $393,582 |
| 2. Environment monitoring | ProCAP probe-camera 3D velocity system; heavy-smoke generator; helium injection for thermal stratification | $201,311 |
| 3. Robotics-integrated data collection | 2 six-axis robotic arms; 14-hole high-precision probes; 5 machine-vision cameras | $379,177 |
| 4. Data-Assimilated Wind Twin | GPU server (4 × NVIDIA H200 NVL) for real-time control, RL and data assimilation; software, integration and installation | $355,930 |
| Renovation | Adaptation of EV.S3-311 [scope from GCS: sprinklers, services] | $150,000 |
| **Total** | | **$1,480,000** |

[Figure 1: schematic of the four modules in the tunnel, from CFI_PS_TS_LW.pdf, reduced to about one third of a page.]

Module 4 is the decision-making core: without it, the grid, roughness elements, probes, ProCAP and robots would remain isolated instruments that require manual coordination. With it, the facility becomes a single self-regulating platform capable of designing, executing and optimising experimental campaigns with minimal human intervention.

### How the proposal meets the competition objectives

**Objective 1: Strengthen researchers' ability to excel and compete internationally.** No Canadian institution currently operates an ABL wind tunnel that combines programmable flow generation, buoyancy-controlled thermal stratification, autonomous robotic sensing and a growing data-assimilated digital twin, and the authors are not aware of a facility that combines them internationally [verify and cite benchmarks, e.g., active-grid and robotic facilities abroad]. The platform allows the team to address questions that are currently out of reach, for example the systematic mapping of pedestrian-level wind and pollutant fields over hundreds of urban morphologies, or the repeatable reproduction of downburst outflows for structural loading. Also, the team combines established leaders in wind engineering with early-career researchers in robotics, computer vision and machine learning, and the research design accounts for [EDI in research design, one sentence].

**Objective 2: Build sustainable research capacity.** The infrastructure builds directly on an existing facility with the space, ceiling clearance, structural support and control room already in place. It will be managed by [governance: facility director, technical staff, user committee] under a user access policy open to internal, external academic and industrial users. Operation and maintenance will be supported by the Infrastructure Operating Fund, Concordia, and user fees from [industry / consulting] testing, as detailed in the proposal. The DAWT database itself is a durable national resource, curated under a data management plan with open access to [scope] for the Canadian research community.

**Objective 3: Generate relevant and impactful benefits for Canadians.** The datasets will support the validation and updating of wind provisions in building codes, safer and more comfortable public spaces, natural ventilation and heat mitigation strategies for climate adaptation, and the evaluation of computational tools used by Canadian engineering consultancies and municipalities. Knowledge will be mobilised through [code committees, partner firms, municipalities, open data releases]. The platform will train about [N] highly qualified personnel per year (graduate students, postdoctoral fellows and technicians) in a combination of experimental wind engineering, robotics and machine learning that is in demand in industry and government. The project aligns with Concordia's 2023 to 2028 Strategic Research Plan (Theme 1: Digital Technologies; Theme 4: Sustainable and Carbon-Neutral Future) and with federal priorities on climate resilience and artificial intelligence.
