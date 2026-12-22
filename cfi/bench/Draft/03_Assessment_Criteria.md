<!--
CAMS upload: Project module > Assessment criteria (PDF)
Limit: 25 pages in English (total project cost <= $10M). References, figures and tables count toward the limit.
Order is mandatory: address criteria and sub-criteria in the order of Part 3, Stream 1 of the 2027 call.
Header on every page: Concordia University | Assessment criteria | 48097 ; empty footer ; Letter, 1" margins, 12 pt, single column.
Rating scale used by the Expert Committee for each criterion: 4+ exceeds / 4 satisfies in all aspects / 3 minor weaknesses /
2 partially / 1 does not. Three or more "3" ratings, or any "2" or "1", stops the proposal before the MAC.
So every sub-criterion below must be answered explicitly, with its own heading.

Most frequent weaknesses in 2025 IF Expert Committee reports (CFI analysis, June 2026), to pre-empt:
 Research: lack of methodological detail (48%), lack of detail on activities (36%), challenges and mitigation not described (35%).
 Team: missing specific expertise (34%), unclear roles (21%), limited/weak EDI actions (18%).
 Infrastructure: some equipment not justified / not linked to activities (45%), weak complementarity (26%),
   limited information on similar existing infrastructure (12%).
 Sustainability: limited information on optimal use (37%), data management (26%), equitable access (25%), O&M budget (21%).
 Benefits: limited specific benefits (21%), limited KM/tech transfer pathways (21%), weak EDI in training (19%).

Suggested page budget (25 p.):
 Objective 1  Research 8.0 p. | Team 4.0 p.
 Objective 2  Infrastructure 4.5 p. | Sustainability 3.5 p.
 Objective 3  Benefits 3.0 p.
 References 2.0 p.
Figures: Module schematic (reuse), closed-loop control diagram, DAWT data-flow diagram, Gantt chart.
Text below: first draft from CFI_PS_TS_LW.pdf, CFI_WindTunnel.pdf and EOI_CFI_LW_TS.pdf. [Brackets] = to complete.
Do not invent numbers or citations; every [cite] must be filled from the team's publications.
-->

# OBJECTIVE 1: STRENGTHEN RESEARCHERS' ABILITY TO EXCEL AND COMPETE INTERNATIONALLY

## 1. Research

*Criterion standard: The research program is innovative, feasible and internationally competitive.*

### 1.1 Research program, innovative aspects and breakthrough potential, in the national and international context

*Required: details of the program, innovative aspects and breakthrough potential; position nationally and internationally; benchmarks and references.*

**1.1.1 Context and gap.** Wind tunnel testing in the atmospheric boundary layer has been the basis of wind engineering since the seminal work of Jensen (1958) and Davenport [cite], and it remains the reference for building codes and for the validation of computational wind engineering (CWE) [cite]. However, the way experiments are conducted has changed little. From the authors' perspective, three shortcomings limit current ABL facilities: first, the target inflow is obtained through manual iterations of spires, barriers and roughness fetch, which is slow, operator-dependent and unable to reproduce transient non-synoptic events; second, measurements are acquired point by point with manually positioned probes, so that a comprehensive survey of one configuration requires weeks; third, the resulting datasets are case-specific and too small in order to validate CWE models systematically or to train generalisable data-driven models [cite]. This motivated the proposed Robotics-Integrated Autonomous (RIA) platform and the Data-Assimilated Wind Twin (DAWT).

**1.1.2 International benchmarks.** [Table 1.1: comparison with leading facilities. Rows: Concordia (proposed), e.g., active-grid ABL tunnels, multi-fan tunnels, downburst simulators, robotic traversing facilities, autonomous laboratories in other fields. Columns: programmable inflow, transient/non-synoptic capability, thermal stratification, robotic sensing, autonomous campaign control, data assimilation/digital twin. Use published facility descriptions only.]

**1.1.3 Three research pillars.**

*Pillar 1: Advanced atmospheric simulation.* A programmable active grid (100 flaps) and 72 motorized roughness elements, governed by continuous monitoring from five multi-hole probes, autonomously converge toward prescribed mean velocity, turbulence intensity and integral length scale profiles corresponding to the exposure categories of the NBCC and ASCE 7, or to field-measured datasets. Also, spatially and temporally varying flap patterns allow the generation of transient gust signatures representative of thunderstorm downbursts and gust fronts, which no facility in Québec can currently reproduce.

*Pillar 2: Robotics-integrated autonomous experimentation.* Two six-axis robotic arms position 14-hole probes throughout the measurement volume. Reinforcement learning (RL) and active learning (AL) select the most informative measurement locations given the current state of knowledge, while machine-vision cameras verify positioning and avoid collisions. Thus, a campaign that currently demands weeks of manual effort can be completed in hours of unattended operation [quantify from a pilot: points per hour now vs expected].

*Pillar 3: Data-Assimilated Wind Twin.* The multi-sensor observations (monitoring probes, robotic 14-hole probes, ProCAP 3D mean velocity fields and multi-view smoke imagery) are assimilated into physically consistent three-dimensional reconstructions of each tested scenario using neural-field methods. These reconstructions accumulate into a persistent, queryable and expandable database that grows with every experiment.

**1.1.4 Research themes enabled.** [One paragraph each, with objectives and expected outcomes:]
- Theme A: Structural wind engineering and code development under synoptic and non-synoptic winds (Wang, Stathopoulos, Doudak).
- Theme B: Environmental wind engineering: pedestrian-level wind comfort, natural ventilation, pollutant dispersion and urban heat island dynamics under controlled thermal stratification (Wang, Ge, Snaiki, Qi).
- Theme C: Urban turbulence and data assimilation: neural-field flow reconstruction from sparse probes and smoke imagery (Wang, Stathopoulos, Poullis).
- Theme D: Extreme wind modelling: downburst outflows and gust fronts (Stathopoulos, Romanic).
- Theme E: Autonomous systems and AI: RL, AL and robot coordination in physical experimental environments (Hernandez-Garcia, Wong).

**1.1.5 Breakthrough potential.** [Two or three concrete breakthroughs, each tied to a theme, e.g., the first systematic experimental database of urban wind over hundreds of morphologies; closed-loop reproduction of downburst outflows in an ABL tunnel; physical testbed for RL in real experiments.]

### 1.2 Approach, methodology, key challenges and how the team will overcome them

*Required: approach, methodology, key challenges and mitigation.*

**1.2.1 Methodology per pillar.** [For each pillar: experimental procedure, control algorithm, measured quantities (mean, std and peak pressures; velocity statistics; spectra), validation targets and acceptance margins.]

**1.2.2 Implementation timeline.** [Figure: Gantt chart. Year 1: procurement, renovation, installation and commissioning of Modules 1 and 4. Year 2: Modules 2 and 3, integration, closed-loop convergence tests. Year 3: autonomous campaigns, first DAWT release.]

**1.2.3 Key challenges and mitigation.**

| Challenge | Risk | Mitigation |
|---|---|---|
| Closed-loop convergence of 172 actuators to a target profile | Slow or non-unique convergence | [Staged control: physics-based initial configuration, then RL refinement; fall back to fixed configurations] |
| Aerodynamic interference of robotic arms and probes | Contaminated measurements | Arms mounted downstream at the test-section exit; [interference quantified during commissioning against fixed-probe reference] |
| Vibration of robots affecting probe readings | Noise in turbulence statistics | [Settling time, accelerometer check, comparison with stationary arm] |
| Safety of unattended operation | Collisions, equipment damage | Five cameras for collision avoidance; [interlocks, Concordia EHS procedures] |
| Helium and smoke use | EHS compliance | Ventilated enclosure, existing cylinder racks, Concordia compressed gas protocols (flagged in GCS Go/No-Go) |
| Integration of heterogeneous hardware | Delays | Software and integration budget, two technicians for three months; vendor-supported interfaces |

### 1.3 Equity, diversity and inclusion in the research design

*Required: how EDI principles have been considered and applied to the design of the research program; where not applicable, explain why.*

[Draft points, to be developed with references: (a) urban wind comfort and heat exposure affect population groups differently (older adults, people with mobility limitations, outdoor workers, low-income neighbourhoods with less green space); select case-study morphologies to include such neighbourhoods; (b) pedestrian comfort criteria are derived from limited populations; examine sensitivity of criteria to different user groups; (c) open access to DAWT data so that researchers without a wind tunnel, including at smaller institutions, can use it; (d) bias in RL/AL sampling: document how the active learning selects configurations, to avoid datasets biased toward common morphologies.]

## 2. Team

*Criterion standard: The team members and their partners have all the experience and expertise to conduct the proposed activities and will do so in an inclusive work environment.*

### 2.1 Experience, expertise and roles of team members, with competency matrix

*Required: how experience, expertise and roles meet the needs of the program; include a competency matrix.*

[One short paragraph per member: role in the project, most relevant expertise, two or three significant contributions (qualitative, DORA-consistent, not only h-index).]

**Table 2.1: Competency matrix** (● lead expertise, ○ contributing; based on the theme assignments in CFI_PS_TS_LW.pdf, each member to confirm)

| Team member (institution, career stage) | Role | Structural WE | Environmental WE / urban microclimate | Extreme winds | Turbulence / data assimilation | Robotics / control | AI: RL / AL | Computer vision / neural fields |
|---|---|---|---|---|---|---|---|---|
| L. Wang (Concordia, [stage]) | Team leader | ● | ● | | ● | | | |
| T. Stathopoulos (Concordia, [stage]) | Team leader | ● | | ● | ● | | | |
| G. Doudak (Ottawa, [stage]) | Member | ● | | | | | | |
| H. Ge (Concordia, [stage]) | Member | | ● | | | | | |
| R. Snaiki (ÉTS, [stage]) | Member | | ● | [ ] | | | [ ] | |
| D. Qi (Sherbrooke, [stage]) | Member | | ● | | | | | |
| C. Poullis (Concordia, [stage]) | Member | | | | ● | | | ● |
| D. Romanic (McGill, [stage]) | Member | | | ● | | | | |
| A. Hernandez-Garcia (UdeM / Mila, [stage]) | Member | | | | | | ● | |
| C. Y. Wong (Concordia, [stage]) | Member | | | | | ● | ○ | |
| [Facility technician / manager] | Operation | | | | | | | |

[Note: up to 10 team members have CVs appended. Other users (e.g., from the EOI list) can be described in the text and in the user table of Section 4.2.]

### 2.2 Engagement of collaborators, partners and communities

*Required: how collaborators, partners and communities are meaningfully engaged to support the program.*

[Describe research partners, not vendors: engineering consulting firms, municipalities (e.g., Ville de Montréal), code committees (NBCC wind provisions), Mila, other universities. For each: what they contribute (data, case studies, co-supervision, cash/in-kind), and how they use results. Existing collaborations and joint publications strengthen this sub-criterion.]

### 2.3 Inclusive work environment: evidence-based, specific and concrete actions

*Required: actions that enable full participation of individuals from underrepresented groups and early-career researchers. It is insufficient to rely only on institutional policies. Plans must cover recruitment and support after hiring, with supporting references and mechanisms to measure whether they work.*

[Draft a team plan with references and indicators, for example:
- Recruitment: inclusive job postings, diverse hiring panels, targeted outreach (e.g., to women in engineering and Indigenous student networks) [cite evidence].
- Retention and support: structured mentorship, early-career researchers on the facility user committee, clearly named EDI lead with time recognised (attention to "minority tax").
- Access: independent access committee; reduced or waived user fees for trainees from underrepresented groups and small institutions.
- Team culture statement and safe feedback mechanism; annual anonymous survey.
- Indicators: composition of trainees and users, retention, survey results; reviewed yearly.
- Institutional support: Concordia Dimensions participation [verify].]

# OBJECTIVE 2: BUILD SUSTAINABLE RESEARCH CAPACITY

## 3. Infrastructure

*Criterion standard: The requested infrastructure is necessary and appropriate to conduct the research program.*

### 3.1 Each requested item and justification of its need, with a table matching infrastructure to activities

*Required: each item and justification; table matching infrastructure to proposed activities and methodologies. Item numbering must match the finance module and the Québec SiiR form.*

**Module 1: Active flow control system ($393,582).**
*1a. Active grid ($165,423).* A 10 × 10 array of independently actuated flaps (100 flaps) covering the 1.8 m × 1.8 m cross-section, installed at the inlet contraction downstream of the fan. Each flap is driven by a dedicated servo actuator (MDXT62GNBECA000, 60 mm frame), from fully closed to fully open. The aluminium frame is rail-mounted in order to allow removal for conventional testing. The actuators communicate with Module 4 through a high-speed serial bus. Need: programmable large-scale turbulence, mean shear and transient gust generation (Pillar 1, Themes A and D).
*1b. Roughness elements ($124,706).* 72 motorized prisms (100 mm × 50 mm in plan, up to 200 mm high) on the floor fetch, each driven by an EC-R6S-200-3-ACR-WA linear actuator, reproducing terrain categories from open water to dense urban without physical reconfiguration. Need: automatic convergence to code exposure categories (Pillar 1, Themes A and B).
*1c. Flow monitoring system ($103,453).* Five FR02 multi-hole probes at characteristic reference heights at the turntable entrance, streaming three-component velocity and static pressure to Module 4, where mean velocity, turbulence intensity, Reynolds stress and spectra are compared to the target. Need: closed-loop feedback and documented, repeatable inflow for every campaign.

**Module 2: Environment monitoring ($201,311).**
*2a. ProCAP ($190,521).* Probe-camera acquisition platform registering the probe tip position with machine-vision cameras while acquiring velocity data, building dense 3D mean velocity maps over the urban model; accelerated by the robotic arms. Need: 3D wake, channelling and downwash fields for pedestrian wind and ventilation; ground truth for the DAWT (Themes B and C).
*2b. Smoke generator ($7,590).* Heavy-smoke generator (Ultratec 9D Power Fogger Industrial) upstream of the turntable for flow visualisation; concentration fields captured by Module 3c feed neural-field reconstruction (Theme C).
*2c. Helium ($3,200).* Compressed helium with regulators and repositionable manifolds as a density-scaled analogue of heated air, in order to reproduce stable, neutral and unstable stratification without heat sources (Theme B). [Note: verify that cylinders bought at start-up qualify as a starter kit; recurrent gas purchases are consumables, not eligible as infrastructure (PPG 4.6) but eligible under IOF within limits.]

**Module 3: Robotics-integrated autonomous data collection ($379,177).**
*3a. Robotic arms ($249,160).* Two FANUC CRX-30iA six-axis arms on pedestals at the downstream exit of the test section, with sub-millimetre repeatability and custom low-interference end-effectors, under coordinated control by Module 4. Dual arms allow simultaneous measurements and reference measurements with one arm stationary (Pillar 2, all themes).
*3b. High-precision probes ($127,312).* 14-hole Omni iProbes with extended angular acceptance for separated flows, street canyons and wakes, resolving three velocity components and static pressure; several units for rotation during long campaigns (Themes A to D).
*3c. Cameras ($2,705).* Five cameras (11-506BFS-U3) on the test-section walls for robot monitoring and collision avoidance and for multi-view smoke imaging (Theme C, Pillar 2).

**Module 4: Data-Assimilated Wind Twin ($355,930).**
*4a. GPU server ($305,930).* 4U ASUS ESC8000A-E13P with four NVIDIA H200 NVL GPUs (141 GB each) and NVLink bridge, housed in the existing control room. It runs real-time control of 172 actuators from probe streams, RL policy training and execution, neural-field reconstruction and the DAWT database. [ARC justification, required: this is an instrument-embedded control and acquisition system that must sit on the tunnel's local network for closed-loop latency of [X ms]; it is not shared general-purpose computing. State the outcome of the consultation with the Digital Research Alliance of Canada, and that large offline training and long-term archiving will use Alliance national resources where appropriate.]
*4b. Software, integration and installation ($50,000).* Baseline real-time control and data acquisition software, plus integration and installation by two laboratory technicians for three months in order to wire, commission and verify communication between all modules. [Eligible as personnel directly involved in installation (PPG 4.6.1); describe tasks.]

**Renovation ($150,000).** [Scope from GCS: sprinkler requirement noted in the Go/No-Go table, electrical, ventilated helium enclosure, cabling routes. Details in the separate renovation PDF.]

**Table 3.1: Infrastructure matched to research activities and methodologies**

| Item | Pillar 1 Atmospheric simulation | Pillar 2 RIA experimentation | Pillar 3 DAWT | Theme A Structural | Theme B Environmental | Theme C Turbulence / DA | Theme D Extreme winds | Theme E AI / robotics | Methodology enabled |
|---|---|---|---|---|---|---|---|---|---|
| 1a Active grid | ● | | ○ | ● | ○ | ○ | ● | ○ | Programmable inflow, gust generation |
| 1b Roughness elements | ● | | ○ | ● | ● | ○ | ○ | ○ | Automatic exposure categories |
| 1c Monitoring probes | ● | ○ | ● | ● | ● | ● | ● | ● | Closed-loop feedback, inflow record |
| 2a ProCAP | | ○ | ● | | ● | ● | | | 3D mean velocity maps |
| 2b Smoke generator | | | ● | | ● | ● | | | Visualisation, neural fields |
| 2c Helium | | | ○ | | ● | ○ | | | Thermal stratification |
| 3a Robotic arms | | ● | ● | ○ | ● | ● | ○ | ● | Autonomous traversing |
| 3b 14-hole probes | | ● | ● | ● | ● | ● | ● | | Turbulence statistics in separated flow |
| 3c Cameras | | ● | ● | | ○ | ● | | ● | Safety, multi-view imaging |
| 4a GPU server | ● | ● | ● | ○ | ○ | ● | ○ | ● | Real-time control, RL, assimilation |
| 4b Software/integration | ● | ● | ● | | | | | ● | Unified control framework |

### 3.2 Complementarity with existing infrastructure at the institution and at partner institutions

*Required: how the request complements existing infrastructure.*

[Describe the existing ABL tunnel (dimensions, fan, turntable, pressure scanners, Cobra probes, current traversing system, control room) and what each module adds. State that no requested item duplicates existing equipment. Describe complementary facilities at partners (e.g., downburst simulators, CFD/HPC resources at the Alliance, Mila computing, Ottawa structural labs) and similar facilities elsewhere in Canada, explaining why they cannot serve this program. Also, explain that the DAWT will provide validation data for the team's CWE work (LES and LES-DT) run on Alliance clusters.]

## 4. Sustainability

*Criterion standard: The infrastructure will be well managed, appropriately used and financially sustainable to ensure reliable long-term operation.*

### 4.1 Management, operation and maintenance

*Required: how the infrastructure will be managed, operated and maintained.*

[Governance: facility director(s), technical manager, user committee including early-career and external members; safety officer for helium, smoke and robotics; preventive maintenance schedule; calibration of probes (cabinet in EV.S3-311); vendor warranties and service contracts; useful life of each module and replacement plan beyond five years.]

### 4.2 Appropriate use: user access policy and current and expected levels of use

*Required: user access policy; current and expected levels of use.*

**Table 4.1: Users and expected use** [fill from records]

| User group | Current users (per year) | Expected users (per year, Year 3) | Expected tunnel hours / year | Access mode |
|---|---|---|---|---|
| Team members' groups (Concordia) | [ ] | [ ] | [ ] | Booking, internal rate |
| Team members' groups (other universities) | [ ] | [ ] | [ ] | Booking, internal rate |
| Other academic users (Canada, international) | [ ] | [ ] | [ ] | External academic rate |
| Industry / consulting / municipalities | [ ] | [ ] | [ ] | Commercial rate (non-research share declared in finance module) |
| DAWT database users (remote) | n/a | [ ] | n/a | Open access [licence] |

[Access policy: transparent booking, priority rules, fee structure, equitable access measures (see 2.3). Autonomous operation allows night and weekend campaigns, which increases capacity: quantify.]

### 4.3 Responsible and ethical data management

*Required: plans for responsible and ethical data management.*

[No personal or health data are collected; camera images are of the test section only. State: storage on Concordia-approved systems and Alliance storage, backups, access control and multi-factor authentication, metadata standard and FAIR principles, versioned DAWT releases with DOIs (e.g., Borealis / FRDR), licence, retention and disposal policy, roles (data steward). Industry-confidential tests are separated from the open DAWT.]

### 4.4 Financial sustainability: O&M costs and revenue sources

*Required: details of O&M costs and revenue sources. Must be consistent with the CAMS table "Financial resources for operation and maintenance" (first 5 years).*

[Summarise the CAMS table (see 04_Finance_and_OM_Worksheet.md, Part C): technician salary, service contracts, calibration, replacement parts, helium and smoke consumables, electricity; sources: Infrastructure Operating Fund (30% of CFI contribution, about $177,600, counted as institutional contribution), Concordia, user fees, research grants for research costs only.]

# OBJECTIVE 3: GENERATE RELEVANT AND IMPACTFUL BENEFITS FOR CANADIANS

## 5. Benefits

*Criterion standard: The project will generate relevant and impactful benefits for Canadians. The team members and their partners have defined pathways for real-world uptake through knowledge mobilization, technology transfer and end user engagement.*

### 5.1 Relevant benefits and their real-world impact for Canadians

*Required: relevant benefits and their real-world impact (health, environmental, sociocultural, economic).*

[Draft points: safer and more economical structures through improved wind load data for the NBCC (economic, safety); pedestrian comfort and safety in dense Canadian cities (sociocultural); natural ventilation and heat island mitigation, pollutant exposure reduction (health, environmental); preparedness for downbursts and gust fronts (climate resilience); a national open experimental database that reduces the cost of model validation for Canadian firms and researchers (economic); made-in-Canada autonomous experimentation know-how.]

### 5.2 Knowledge mobilization, technology transfer and engagement with partners and end users

*Required: plans for KM, technology transfer and engagement (communities, public or private sector).*

[Pathways: input to code committees (NBCC, CSA) [names and roles of team members]; NSERC Alliance projects with consulting firms; municipal guidelines for wind comfort; open DAWT releases, software and RL controllers as open-source tools; workshops for practitioners; possible IP on control methods managed through Concordia's technology transfer office.]

### 5.3 Training of highly qualified personnel

*Required: numbers by type; skills acquired; how the infrastructure enriches training; potential career paths; career paths of past HQP.*

**Table 5.1: HQP to be trained (over [5] years)**

| HQP type | Number | Skills acquired |
|---|---|---|
| Technicians / research associates | [ ] | Robotic systems, actuators, data acquisition, facility operation |
| Undergraduate students | [ ] | Wind tunnel testing, instrumentation |
| Master's students | [ ] | Experimental WE, data processing, CWE validation |
| PhD students | [ ] | RL / AL control, data assimilation, neural fields, extreme winds |
| Postdoctoral fellows | [ ] | Facility-scale campaign design, DAWT development |

[Career paths of past HQP of the team (consulting firms, government, academia), with counts. How EDI is integrated in training and mentorship (link to 2.3).]

# REFERENCES

[Numbered or author-year list. Counts toward the 25 pages.]
