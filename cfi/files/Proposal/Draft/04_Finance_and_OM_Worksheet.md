# Finance module and O&M worksheet (CAMS data entry)

Budget source: **CFI_PS_TS_LW.pdf, Table 1 (final, $1,480,000, after taxes)**. Specs and vendors: CFI_WindTunnel.pdf. Quotes: Stage1/Quotes/Module1 to Module4.

Rules applied (PPG 4.6, CAMS guide 6.6):
- List the **full cost** of each item, including taxes net of credits, shipping, duties, brokerage and installation. No taxes on any in-kind portion.
- Report the **expected cost at the anticipated acquisition date** (inflation, exchange rate). **No generic contingency** on equipment (contingency is allowed only on renovation, at most 10%).
- Group items into functional groupings in CAMS; justify each item in the Infrastructure section (03, Section 3.1).
- Keep quotes and price lists on file; the CFI can request them. The cost of obtaining quotes is not eligible.
- Item numbers must be **identical** in the CAMS finance module, the assessment criteria text and the Québec SiiR form (Étape 4).

---

## Part A: Cost of individual items

| Item no. | Item (functional group) | Vendor (country) | Quote / spec file | Location | Total cost (CAD) | Basis of cost (to fill: quote amount, currency, FX rate, tax, shipping/duties, installation, price at acquisition date) |
|---|---|---|---|---|---|---|
| 1a | Active grid (10 × 10 motorized flaps) | Electromate Inc. (Canada) | Q1ab.pdf / S1a.pdf | Concordia, EV.S3-311 | 165,423 | [quote $153,100 in Oct. doc; uplift factor 1.0805] |
| 1b | Motorized roughness elements (72) | Electromate Inc. (Canada) | Q1ab.pdf / S1b.pdf | Concordia, EV.S3-311 | 124,706 | [quote $115,416; 1.0805] |
| 1c | Flow monitoring system (5 multi-hole probes) | HangHua (China) | Q1c.pdf / S1c.pdf | Concordia, EV.S3-311 | 103,453 | [quote $95,746; 1.0805; import duties?] |
| 2a | ProCAP probe-camera system | Evolution Measurement (UK) | Q2a.pdf / S2a.pdf | Concordia, EV.S3-311 | 190,521 | [quote $160,334; 1.188; GBP FX + duties?] |
| 2b | Heavy-smoke generator | Ultratec (Canada) | Q2b.pdf / S2b.pdf | Concordia, EV.S3-311 | 7,590 | [quote $6,387; 1.188] |
| 2c | Helium supply system (cylinders, regulators, manifolds) | Air Liquide (Canada) | Q2c.pdf | Concordia, EV.S3-311 | 3,200 | [quote $2,693; 1.188; confirm starter-kit treatment] |
| 3a | Two six-axis robotic arms (FANUC CRX-30iA) + end-effectors | Vention (Canada) | Q3a.pdf / S3a.pdf | Concordia, EV.S3-311 | 249,160 | [quote $232,737; 1.0706] |
| 3b | 14-hole high-precision probes | Evolution Measurement (UK) | Q3b.pdf / S3b.pdf | Concordia, EV.S3-311 | 127,312 | [quote $118,920; 1.0706] |
| 3c | Five machine-vision cameras | Edmund Optics (Canada) | Q3c.pdf / S3c.pdf | Concordia, EV.S3-311 | 2,705 | [quote $2,527; 1.0704] |
| 4a | GPU server, 4 × NVIDIA H200 NVL | Images et Technologie (Canada) | Q4.pdf | Concordia, EV.S3-311 control room | 305,930 | [quote $297,914; 1.0269] ARC: Alliance consultation required |
| 4b | Control software, integration and installation (2 technicians × 3 months) | TBD | n/a | Concordia, EV.S3-311 | 50,000 | [software estimate + salary/benefits basis per PPG 4.6.1] |
| 5 | Renovation of EV.S3-311 | Concordia GCS | Renovation PDF | Concordia, EV.S3-311 | 150,000 | [GCS estimate: direct + soft + contingency ≤ 10%] |
| | **Total eligible costs** | | | | **1,480,000** | |

Check: Module 1 = 393,582; Module 2 = 201,311; Module 3 = 379,177; Module 4 = 355,930; renovation = 150,000; total = 1,480,000.

---

## Part B: Contributions from eligible partners

The CFI amount is calculated automatically as total eligible costs minus eligible partner contributions, at most 40%.

| Partner | Type | Cash (CAD) | In-kind (CAD) | Total (CAD) | Status / plan to secure (must be secured within 9 months of decision) |
|---|---|---|---|---|---|
| Gouvernement du Québec (MES / MDEIE, PSOv3) | Provincial government | 592,000 | 0 | 592,000 | Request submitted via SiiR by the competition deadline (a provincial request is an acceptable plan, PPG 4.8) |
| Concordia University | Institution (counted as cash) | [ ] | 0 | [ ] | [OVPRII to confirm source] |
| Vendors (bundled single line) | Firms | 0 | [ ] | [ ] | [Only documented discounts on quotes; fair market value; no tax on in-kind] |
| **Total partner contributions** | | | | **888,000** | 60% |
| **CFI (calculated)** | | | | **592,000** | 40.0% |

Notes:
- Concordia + vendor in-kind must equal $296,000 (20%).
- Non-eligible partners (NSERC, SSHRC, CIHR, programs they administer, e.g., CRC, CFREF, NFRF) cannot leverage CFI funds (PPG 4.8).
- Partner support for research costs (not infrastructure) is described in the text only, not entered here.

---

## Part C: Financial resources for operation and maintenance (Project module, first 5 years after implementation)

Do not include research costs. List the Infrastructure Operating Fund (IOF) under "institutional contribution". IOF allocation = 30% of the CFI contribution = **$177,600** if funded at $592,000. Enter the table exactly in the categories shown in CAMS; the rows below are the working estimate.

**C1. Annual O&M costs (CAD)**

| Cost category | Y1 | Y2 | Y3 | Y4 | Y5 | Total | Basis |
|---|---|---|---|---|---|---|---|
| Technical personnel (facility technician, % FTE) | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [salary × FTE] |
| Service contracts / extended warranties (robots, GPU server, actuators) | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [vendor quotes] |
| Probe calibration (14-hole, multi-hole, ProCAP) | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [vendor rates] |
| Maintenance, repairs and replacement parts (actuators, flaps) | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [% of capital] |
| Consumables to operate (helium, smoke fluid); IOF cap 10% of cumulative IOF | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [Air Liquide / Ultratec] |
| Software licences / subscriptions | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| Electricity (GPU server, tunnel fan share) | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [CFI electricity rate tables] |
| **Total** | | | | | | | |

**C2. Funding sources for O&M (CAD)**

| Source | Y1 | Y2 | Y3 | Y4 | Y5 | Total |
|---|---|---|---|---|---|---|
| Institutional contribution (incl. IOF $177,600) | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| User fees: internal | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| User fees: external academic | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| User fees / contracts: private sector | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| Other (specify) | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |
| **Total** (should equal C1) | | | | | | |

If some items have a useful life shorter or longer than five years (e.g., GPU server, actuators), explain their O&M needs over their useful life in Section 4.4 of the assessment criteria.

---

## Part D: Infrastructure utilization

| Use | Share of use (%) | Comment |
|---|---|---|
| Research and technology development (CFI-eligible), incl. associated training | [ ] | |
| Other uses (e.g., paid commercial testing not part of research, teaching labs) | [ ] | If > 0, costs of affected items must be pro-rated |
| **Total** | 100 | |
