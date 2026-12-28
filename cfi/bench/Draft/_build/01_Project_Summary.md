::: {custom-style="Title"}
Next-Generation ABL Wind Tunnel: Robotics-Integrated Autonomous Experimentation and Data-Assimilated 3D Wind Twin
:::

## Context and objectives

Wind is at the same time a resource and a hazard for Canadian cities. It governs the structural loads on buildings, the comfort and safety of pedestrians, the natural ventilation of streets and the dispersion of pollutants, while extreme non-synoptic events, such as thunderstorm downbursts and gust fronts, are expected to become more frequent under a changing climate. Atmospheric boundary layer (ABL) wind tunnels remain the reference tool for these problems, and the wind provisions of building codes, such as the National Building Code of Canada (NBCC), rely on them. However, conventional ABL testing depends on the manual configuration of spires, barriers and roughness elements and on the manual positioning of probes, so that a single survey of one urban configuration can require weeks of specialised effort. Thus, the datasets produced are case-specific and too small in order to validate computational models systematically or to train generalisable data-driven models.

This project transforms the ABL wind tunnel of Concordia University, the first dedicated ABL facility in Québec and one of very few in Canadian universities, into a Robotics-Integrated Autonomous (RIA) research platform with a continuously growing Data-Assimilated Wind Twin (DAWT). The project does not create a facility from scratch. It upgrades an existing laboratory with decades of internationally recognised contributions to structural and environmental wind engineering, which considerably reduces the implementation risk.

## Research program

The research program rests on three interconnected pillars. The first is advanced atmospheric simulation [and environmental monitoring]{.mark .new}, where a programmable active grid and motorized roughness elements, governed by real-time flow monitoring, autonomously converge toward prescribed wind profiles, including thunderstorm downbursts and gust fronts that no facility in Québec can currently reproduce[, and where helium injection and heavy smoke introduce and visualize buoyant sources under the same controlled flow]{.mark .new}. The second is robotics-integrated autonomous experimentation, in which two six-axis robotic arms, coordinated by reinforcement learning and active learning algorithms, execute full measurement campaigns over urban configurations and replace weeks of manual effort with hours of unattended operation. The third is the DAWT, a digital replica of urban wind environments that assimilates probe measurements, three-dimensional velocity reconstructions and neural-field models derived from multi-view smoke imagery into a persistent, queryable and expandable research resource.

The platform serves various research areas, led by a team from Concordia University, McGill University, the University of Ottawa, École de technologie supérieure (ÉTS), Université de Sherbrooke and Mila (Université de Montréal): structural wind engineering and code development (Wang, Stathopoulos, Doudak); pedestrian-level wind comfort, natural ventilation, pollutant dispersion and urban heat island dynamics, including buoyant releases modelled with helium (Wang, Ge, Snaiki, Qi); urban turbulence and neural-field flow reconstruction (Wang, Stathopoulos, Poullis); extreme wind modelling (Stathopoulos, Romanic[, Snaiki]{.mark .new}); and reinforcement learning, active learning and robot coordination in physical experiments (Hernandez-Garcia, Wong).

## Requested infrastructure

The infrastructure is organised in four integrated modules (Figure 1 and Table 1), all installed in the existing laboratory (EV.S3-311). Module 4 is the decision-making core of the facility. Without it, the grid, roughness elements, probes and robots would remain isolated instruments that require manual coordination; with it, the facility becomes a single self-regulating platform that designs, executes and optimises experimental campaigns with minimal human intervention.

![Figure 1. Schematic of the four modules in the Concordia ABL wind tunnel (1.80 m × 1.80 m cross-section, 12 m length).](fig_modules.png){width=5.6in}

Table 1. Requested infrastructure (CAD, including taxes).

| Module | Main components | Cost |
|:----------------------|:--------------------------------------------------------------|-------------:|
| 1. Active flow control | 10 × 10 motorized active grid; 72 motorized roughness prisms; 5 multi-hole monitoring probes | $393,582 |
| 2. Environment monitoring | ProCAP probe-camera 3D velocity system; heavy-smoke generator; helium injection | $201,311 |
| 3. Robotics-integrated data collection | Two six-axis robotic arms; 14-hole probes; 5 machine-vision cameras | $379,177 |
| 4. Data-Assimilated Wind Twin | GPU server (4 × NVIDIA H200 NVL); control software, integration and installation | $355,930 |
| Renovation | Adaptation of EV.S3-311 (fire protection, services) | $150,000 |
| **Total** | | **$1,480,000** |

## How the project meets the competition objectives

**Objective 1: Strengthen researchers' ability to excel and compete internationally.** To the best of the team's knowledge, no Canadian institution operates an ABL wind tunnel that combines programmable flow generation, autonomous robotic sensing and a growing data-assimilated digital twin. The platform allows the team to address questions that are currently out of reach, for example the systematic mapping of pedestrian-level wind and pollutant fields over hundreds of urban morphologies, or the repeatable reproduction of downburst outflows for structural loading. Also, the team combines established leaders in wind engineering with early-career researchers in robotics, computer vision and machine learning, and the research design explicitly considers how wind and heat exposure in cities affect different population groups.

**Objective 2: Build sustainable research capacity.** The infrastructure builds directly on an existing facility in which the space, structural support and control room are already in place. It will be managed by the two team leaders with a technical manager and a user committee that includes early-career and external members, under an access policy open to academic, public and private users. Operation and maintenance will be supported by the Infrastructure Operating Fund (about $177,600 over the life of the award), Concordia University and user fees. The DAWT database itself is a durable national resource, curated under a data management plan and released in versioned open datasets for the Canadian research community.

**Objective 3: Generate relevant and impactful benefits for Canadians.** The datasets will support the update of wind provisions in building codes, the design of safer and more comfortable public spaces, natural ventilation and heat mitigation strategies for climate adaptation, and the validation of the computational tools used by Canadian engineering firms and municipalities. Knowledge will be mobilised through code committees, partner firms, municipal guidelines and open data and software releases. The platform will train about [40]{.mark .new} highly qualified personnel over five years (technicians, undergraduate and graduate students, and postdoctoral fellows) in a combination of experimental wind engineering, robotics and machine learning that is in demand in industry and government. The project aligns with Concordia's 2023 to 2028 Strategic Research Plan (Theme 1: Digital Technologies; Theme 4: Securing a Sustainable and Carbon-Neutral Future) and with federal priorities on climate resilience and artificial intelligence.
