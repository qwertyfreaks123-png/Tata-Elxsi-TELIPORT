# TELIPORT Season 4: Round-1 Strategy Report

*Prepared 29 Oct 2026. Round 1 closes 1 Nov 2026 at 23:59 IST (your stated deadline; see the warning in §2.1).*

**How to read the sources**
- Every external claim carries a link.
- **[V]** means the page was read directly.
- **[S]** means the claim comes from a search-engine summary of that page, because this research session's network blocked the host. Re-check [S] items before you put them on the slide.
- The five case-study PDFs and the template in `problems/` were read in full.

**Caveat on team fit.** The team-profile section of the brief was blank. Wherever a score depends on your team, I assumed **2–3 CS/IT/ECE students who know Python and basic ML, have laptops only, and have no domain specialist**. §3.4 shows how the answer changes if that assumption is wrong.

---

## 1. Executive summary

- **Pick Case Study 4 (HLS: medical-device labeling automation). Fallback: Case Study 1 (ACTG: predictive maintenance).**
- **Why not CS1 first.** CS1 is the most crowded and the one where it is hardest to beat the top submissions.
  - At least four Season-4 teams have already published working C-MAPSS proofs of concept.
  - One reports test RMSE of 9.6 / 16.4 / 10.0 / 20.4 on FD001–FD004, with conformal intervals, a rule-based triage agent, MLflow and a drift-triggered retrain. That is near or above the published state of the art.
  - So you cannot win CS1 on the recipe. The recipe is already public.
- **Why CS4.**
  - The domain bar is high, which keeps the field thin. The visible competitors take an LLM/RAG-first approach.
  - The judges sell exactly this service: Tata Elxsi's packaging and labeling practice, EU MDR remediation, and the Loftware, Kallik and enLabel toolchains.
  - A working Round-2 PoC can be built on laptops with free data (FDA GUDID via openFDA) and open libraries (OCR, barcode, computer vision).
- **The slide's single differentiator: a "self-validating label".**
  - Every element on the label is generated from, and traced back to, a versioned regulatory rule and a source record.
  - Deterministic checks cover everything that can be checked deterministically: UDI/GS1 syntax and check digits, required production identifiers against the GUDID registration, and which symbols apply in which market.
  - GenAI only drafts text from an approved phrase library. Computer vision verifies the printed artwork.
  - It is proven with a **seeded-defect benchmark on real GUDID records**, framed as "AI proposes, rules verify, humans approve".
- **Biggest risk: the deadline.** Several public listings give the Round-1 close as **24 Oct 2026** (and one gives 31 Oct), not 1 Nov. Confirm the deadline on the live portal in your first hour, and plan to have a submittable version by **31 Oct 20:00**.

---

## 2. Competition and judge intelligence

### 2.1 Season 4 rules (what could be confirmed)

I could not render the gradpartners page. This session's network proxy refused `gradpartners.in` (and unstop.com and linkedin.com), so everything below comes from secondary listings, mostly [S]. **Open the page yourself and check each line.**

| Item | Finding | Source |
|---|---|---|
| Eligibility | Pre-final and final-year engineering students (B.Tech, M.Tech, integrated dual degree) graduating in 2027 or 2028. One university notice says 2026/2027 instead, so this needs checking. | [S] [Unstop S4](https://unstop.com/hackathons/tata-elxsi-teliport-season-4-gl-bajaj-institute-of-management-greater-noida-1767967/amp), [adgips](https://adgips.ac.in/tata-elxsi-teliport-season-4-registration-for-b-tech-2027-2028-batches/), [PTU notice](https://www.9curry.com/notices/eb5187) |
| Team | 2–3 members, all from the same college. Cross-year and cross-branch teams are allowed. | [S] Unstop S4 (link above) |
| Registration | Closed 23 Oct 2026. Make sure your team is actually registered. | [S] [HireToday](https://hiretoday.in/competitiondetails/40000213), adgips |
| **Round 1 deadline** | Unstop and adgips say "23 Sep 11:00 → **24 Oct 2026** 23:59 IST". A gradpartners search card shows "31 Oct 2026". Your brief says 1 Nov. **These conflict: verify immediately.** It may have been extended. | [S] Unstop S4, adgips |
| Round 1 format | "Submit a single slide (PDF format)". "Assessors and a jury shortlist the top entries." | [S] Unstop S4 |
| Template | 16:9 (13.33 × 7.5 in), exactly 2 slides: a cover ("Case Study No." and "Team Details") and one blank content slide. | [V] `problems/Teliport S4_Submission Template.pptx` |
| File type and size | Season 3 allowed ".ppt/.pptx/.pdf", "less than 5 MB". Not confirmed for Season 4. | [S] [Scribd S3 registration](https://www.scribd.com/document/984306902/Registration-for-Tata-Elxsi-TELIPORT-SEASON-3-for-2026-2027-Graduating) |
| Naming, links, appendix | **Not found.** See open questions (§8). | none |
| Intellectual property | "Once submitted, your idea becomes the exclusive property of Tata Elxsi". | [S] Unstop S4 |
| Round 2 | 14 Nov – 13 Dec 2026: a "10-slide deck plus any multimedia or prototype". | [S] Unstop S4 |
| Finale | The "top 5 teams" present on-ground to senior leaders. Date to be announced. | [S] Unstop S4 |
| Prizes | Prize pool ₹4.5 lakh. Winner ₹2,00,000; 1st runner-up ₹1,50,000; 2nd runner-up ₹1,00,000; national finalists get goodies worth ₹50,000. | [S] HireToday, PTU notice |
| Career outcomes | National finalists get PPOs. Teams selected for Round 2 get PPI opportunities ("only if the candidate meets company criteria"). The notice says "100+ positions, CTC up to ₹10 LPA". | [S] PTU notice |

**What this means for you.**
- **Reaching Round 2 is itself the career prize**, because Round-2 teams get PPI opportunities. Optimise for the shortlist first.
- Round 2 runs a full month, so Round 1 only has to *promise credibly*. It does not need to *finish*.

### 2.2 History, Seasons 1–3

- **Season 1 (2023).**
  - Rounds were idea → detailed submission → grand finale. "Top teams of each campus will be shortlisted for the Detailed Submission Round" — so shortlisting may be **per campus**.
  - Prizes: ₹2.5 L / 1.5 L / 0.5 L, each with a PPO. [S] [Unstop S1](https://unstop.com/hackathons/tata-elxsi-teliport-tata-elxsi-limited-768116)
  - The finale was in Bangalore on 15 Mar 2024, with teams from NIT Agartala, NIT Raipur, IIT Patna and Thapar. [S] [Tata Elxsi on X](https://x.com/tataelxsi/status/1764576516090765651)
- **Season 2 (2024–25).**
  - Round 1 was a 1-slide PDF. Round 2 was a 10-slide PPT for the **"top 50 shortlisted teams"**. [S] [RGUKT notice](https://hub.rgukt.ac.in/hub/notice/download/notice.upload_attach.ad0ae857f4ea76ec.5441544120456c7873692054454c49504f525420536561736f6e20322d2031372d31302d323032342d34382e706466.pdf)
  - **"Over 6000 teams"** registered, per a single source. [S] [The Hitavada](https://www.thehitavada.com/Encyc/2025/7/5/Ramdeobaba-University-students-shine-at-national-level.html)
  - If both figures hold, the implied **Round-1 → Round-2 rate is about 0.8%**. That is my arithmetic on two single-source numbers.
  - Winner: Team MechX Titans (RBU Nagpur, **Mechanical** students), with a robotic rail-wagon inspection solution. Prize ₹2 L plus a ₹10 LPA PPO. [S] Hitavada; [S] [Q1 FY26 fact sheet](https://d1y69b020rytqm.cloudfront.net/PDF/Financial-Statements/July2025/Tata-Elxsi-Q126-Fact-Sheet-2.pdf)
  - Runner-up: "The Cosmos" (NIT Raipur), GenAI that generates compliant Forward Collision Warning code and tests from requirements. [S] [LinkedIn](https://www.linkedin.com/in/raj-motwani-978143204/)
  - The finale concluded 27 Jun 2025. [S] [BSE filing](https://www.bseindia.com/xml-data/corpfiling/AttachHis/62dfeaa8-14dd-47a8-9f0e-bc41023428ff.pdf)
- **Season 3 (2025–26).**
  - Same format: 1-slide PDF, then a 10-slide PPT. [S] [gradpartners S3](https://gradpartners.in/e/Tata-Elxsi-TELIPORT-Season-3-246)
  - The finale on 5 Jun 2026 had "29 standout students from 10 teams". [S] [Q1 FY27 fact sheet](https://d1y69b020rytqm.cloudfront.net/PDF/Financial-Statements/July2026/Fact-Sheet-Q1-FY26-27.PDF)
  - Winners not found.
- **Not found for any season:** judging-panel names, past winning decks, Reddit/AmbitionBox write-ups.

**What past placed teams had in common.** This is weak evidence (two teams, my inference).
1. Each solution plugs directly into a live Tata Elxsi business line: rail inspection, and automotive safety software.
2. Each had a tangible artefact: a robot, or a working code-and-test generator.
3. Each was framed around engineering **compliance and productivity**, not a consumer app.

CS4 fits all three.

### 2.3 Season-4 competitors already visible (public GitHub, checked 28 Oct 2026)

This is a crowding proxy with a bias: only teams that publish their work show up.

| Case | Same-brief repos seen | Depth of the strongest one |
|---|---|---|
| CS1 | [self-healing-fleet](https://github.com/TabishShahMohsin/self-healing-fleet), [aeroguard](https://github.com/vishal88736/aeroguard-predictive-maintenance), [HarshalTheGamer/TATA_Elxsi](https://github.com/HarshalTheGamer/TATA_Elxsi), [anumodit740/Tata-Elxi](https://github.com/anumodit740/Tata-Elxi). "cmapss mlflow" search: [17 repos](https://github.com/search?q=cmapss+mlflow&type=repositories&s=updated&o=desc). | **Very high.** FD001–4 test RMSE 9.6 / 16.4 / 10.0 / 20.4, Mondrian conformal intervals, P1–P3 triage rules, PSI drift → champion/challenger retrain (FD003 21.2 → 9.2). [V] |
| CS2 | [packpilot](https://github.com/grv-io/packpilot), plus 2 lookalikes in ["battery pack design"](https://github.com/search?q=battery+pack+design&type=repositories&s=updated&o=desc) | Medium–high. Datasheet-backed cells, AIS-156 rule checks. [V] |
| CS3 | [aqose](https://github.com/shreyashsri79/aqose), [intentqos](https://github.com/search?q=adaptive+qos&type=repositories&s=updated&o=desc), ADAPTIVE_QOS_DEMO and others | **Very high.** Rust runtime, LightGBM on the first 8 packets driving CAKE, rollback, a written report and a video. [V] |
| CS4 | [AI-BASED-MEDICAL-DEVICE-LABELING](https://github.com/soubhagyadixit41-ops/AI-BASED-MEDICAL-DEVICE-LABELING), SanjanaBaid, LabelGuard-AI, MediScript ([search](https://github.com/search?q=medical+device+labeling&type=repositories&s=updated&o=desc)) | Medium. The one I inspected is **RAG/LLM-centric**: regulatory question answering, AI authoring, version diff. [V] |
| CS5 | [certus-vss](https://github.com/Edward-Eughene-Timothy/certus-vss), [edgecar-ai](https://github.com/meet-png/edgecar-ai), plus [11 "VehicleGPT" repos](https://github.com/search?q=VehicleGPT&type=repositories&s=updated&o=desc) (8 updated in 15 days) | High. "SQL computes, SLM explains"; ARM64 benchmark in CI. [V] |

**A public CS1 competitor slide shows what not to do.** The slide is [`Teliport_S4_Submission_Populated.pdf`](https://github.com/HarshalTheGamer/TATA_Elxsi). Its problems:
- It is dense, in four columns, and uses tiny fonts.
- It makes unsourced business claims ("−72% downtime", "$3.5M/year").
- It makes certification claims a student design cannot back ("DO-178C … certifiable").

Domain judges discount exactly this.

### 2.4 What each business unit sells: speak the judges' language

**Revenue context.** Tata Elxsi's Software Development & Services revenue in Q2 FY27 (Sep 2026) split as:
- **Transportation 55.3%**
- **Media & Communications 33.6%**
- **Healthcare & Life Sciences ≈ 9.3%**

Sources: [S] [Q2 FY27 press release](https://www.prnewswire.com/news-releases/tata-elxsi-delivers-healthy-revenue-growth-of-3-4-qoq-and-15-yoy-in-q2-fy27--302907117.html), [Upstox summary](https://upstox.com/news/market-news/earnings/tata-elxsi-q2-fy-27-results-net-profit-flat-at-170-crore-qo-q-firm-sees-broad-based-growth-across-all-three-key-verticals/article-201777/).
- HLS fell 10.7% in FY26, but management now says it has "bottomed out" (Upstox, above; [Whalesbook FY26](https://www.whalesbook.com/corporate-news/English/technology/Tata-Elxsi-FY26-Revenue-Up-08percent-Declares-indian-rupee75-Dividend/6a1d66148133c0299541d18b)).
- The IDV (industrial design) share is not disclosed.
- The expansion of "ACTG" was not found.

| BU / case | What they sell (named) | Words to use on the slide | Plug-in hooks for your solution |
|---|---|---|---|
| **HLS / CS4** | Med-device [Packaging & Labeling service](https://www.tataelxsi.com/industries/healthcare-and-life-sciences/medical-device-regulatory-compliance/medical-device-packaging-labeling) ("standardize and automate labeling workflow across multiple manufacturing sites"); [EU MDR labeling whitepaper](https://www.tataelxsi.com/storage/insights/November2022/Tata-Elxsi-Whitepaper-Impact-of-EU-MDR-on-Medical-Device-Labeling.pdf); [MDR remediation of 330 product systems](https://tataelxsi.com/storage/insights/August2021/EU-MDR-Gap-Assessment-&-Remediation-of-330-Product%20Systems.pdf); labeling jobs naming Loftware Spectrum, Kallik, enLabel and BarTender ([job post](https://tataelxsi.com/careers-experience/loftware-specialist)); [AnaTel™](https://www.tataelxsi.com/news-and-events/press-releases/tata-elxsi-launches-anatel-an-ai-native-software-development-platform-for-healthcare-and-med-tech-powered-by-openana) (AI-native SDLC with traceability matrices and audit trails, May 2026); [ViTel™](https://www.tataelxsi.com/news-and-events/press-releases/tata-elxsi-launches-vitel-a-material-intelligence-solution-for-med-tech-powered-by-viridium-ai) (material knowledge graph, May 2026) [S] | QARA, gap assessment, remediation, change control, UDI-DI/PI, eIFU, ISO 15223-1, ISO 20417, traceability matrix, audit trail, ISO 13485 | Integrate with the enterprise labeling system rather than replacing it; emit an AnaTel-style trace matrix; trigger impact analysis from a ViTel-style product graph; RA/QA e-sign-off in the loop |
| ACTG / CS1 | [TEDAx](https://www.tataelxsi.com/platforms/tedax-advanced-data-analytics-platform) analytics (anomaly detection, root-cause analysis); [AI Glass](https://www.tataelxsi.com/services/data-analytics/advanced-analytics-and-machine-learning) MLOps (drift, registry, retraining triggers); [LEXI](https://tataelxsi.com/products/ai/lexi) digital twin; [aerospace predictive maintenance](https://www.tataelxsi.com/industries/aerospace/aerospace-digitalization) [S] | drift detection, model registry, retraining trigger, RCA, fleet readiness, unplanned downtime | AI Glass-style MLOps loop; a LEXI-compatible asset twin |
| IDV / CS2 | [Battery pack development](https://tataelxsi.com/industries/automotive/battery-pack-development) (battery twins, BMS reference designs); [BMS with Renesas](https://www.tataelxsi.com/insights/case-study/next-gen-battery-management-system-bms-development); [MOBIUS+](https://www.autocarpro.in/news/tata-elxsi-and-minespider-launch-mobius-for-battery-lifecycle-traceability-124506) battery traceability; [Coalesce XR](https://www.tataelxsi.com/news-and-events/tata-elxsi-launches-coalesce-an-innovative-xr-platform-for-digital-twins-and-remote-3d-collaboration-powered-by-the-snapdragon-spaces-xr-platform) [S] | cell/module/pack, thermal runaway, SoC/SOH, battery twin, design-led engineering | Battery passport field; Coalesce-style 3D comparison view |
| MCV / CS3 | [RDK NextGen CPE](https://www.tataelxsi.com/industries/broadcast-and-media/distribution-and-delivery/rdk-nextgen-cpe-engineering) (RDK-B across 12 countries, 10M+ devices); [iCX](https://www.tataelxsi.com/platforms/icx-cpe-management-platform) CPE management; [NEURON](https://www.tataelxsi.com/platforms/neuron-autonomous-network-platform) intent-based autonomous networks (live with [Sky](https://www.tataelxsi.com/news-and-events/press-releases/tata-elxsi-and-sky-mark-a-major-milestone-in-ai-led-autonomous-network-transformation-with-neuron)) [S] | RDK-B, OpenWrt/prpl, TR-181/TR-369, QoE, truck rolls, intent, closed loop | Package as an RDK-B/OpenWrt component; expose a TR-181 data model; report telemetry to iCX |
| TBU / CS5 | [AVENIR](https://autocarpro.in/news/tata-elxsi-and-qualcomm-collaborate-to-advance-software-defined-vehicle-development-124212?amp=1) SDV framework; [TETHER](https://www.tataelxsi.com/platforms/tether-auto-connected-vehicle-platform) connected vehicle; [DevStudio.ai](https://www.tataelxsi.com/platforms/devstudioai-a-multi-agentic-design-and-engineering-studio); [eCockpit](https://www.tataelxsi.com/industries/automotive/case/ecockpit-services); [vECU virtualization](https://tataelxsi.com/industries/automotive/automotive-virtualization) [S] | SDV, vECU, SOME/IP, UDS/DoIP, DTC, AUTOSAR, ASPICE, ISO 26262 | Run as an AVENIR edge service; ingest TETHER data; validate on a vECU |

---

## 3. Decision matrix

### 3.1 Weights and why

| Column | Weight | Why this weight |
|---|---|---|
| Crowding (5 = few rivals) | 15 | A shortlist rate of about 0.8% means you must beat the top of your pool, not the median |
| Differentiation headroom | 20 | The single biggest driver of making the top 1% |
| Rubric clarity | 10 | It helps, but every case states its criteria |
| Fit to team (assumed profile) | 15 | Judges probe depth; faking domain skill shows |
| Round-2 buildability | 15 | Round 2 is a month-long PoC; you need to be able to finish it |
| Evidence availability | 10 | Open datasets, standards and tools let you put real numbers on the slide |
| Business value to Tata Elxsi | 15 | Judges reward solutions they can sell |

### 3.2 Scores (1–5), each justified in one line

**Crowding**

| Case | Score | Justification |
|---|---|---|
| CS1 | 1 | 999 GitHub repos match "cmapss" ([V](https://github.com/search?q=cmapss&type=repositories)); at least 4 Season-4 PoCs are public |
| CS2 | 4 | Only 1 confirmed Season-4 repo; the topic needs electrochemistry or thermal knowledge |
| CS3 | 3 | About 5 same-brief repos updated this month ([V](https://github.com/search?q=adaptive+qos&type=repositories&s=updated&o=desc)) |
| CS4 | 3 | 4 same-brief repos updated this week, but the pool is small ([V](https://github.com/search?q=medical+device+labeling&type=repositories&s=updated&o=desc)) |
| CS5 | 1 | 8 "VehicleGPT" repos in 15 days; "LLM in a car" is the most attractive pitch |

**Differentiation headroom**

| Case | Score | Justification |
|---|---|---|
| CS1 | 1 | A public PoC is already near state of the art across all 4 subsets with conformal intervals and drift retraining |
| CS2 | 3 | Rival platforms exist; there is room in traceability and conflict detection, which the brief stresses |
| CS3 | 2 | AI must beat CAKE, whose flow isolation already favours sparse interactive flows, so the measurable AI gain is structurally small; the top rival is Rust plus ML |
| CS4 | 4 | Visible rivals are RAG/LLM-first; a deterministic-first traceable rule engine plus a seeded-defect benchmark is clearly different |
| CS5 | 2 | "SQL computes, SLM explains" and ARM CI benchmarks are already public |

**Rubric clarity**

| Case | Score | Justification |
|---|---|---|
| CS1 | 5 | Explicit Round-1 weights and a list of Round-1 deliverables |
| CS2 | 4 | Explicit weights, but generic |
| CS3 | 4 | Measurable criteria and acceptance evidence, no weights |
| CS4 | 3 | 7 unweighted criteria, plus 10 pain points and 10 approaches |
| CS5 | 3 | 7 criteria, no weights |

**Fit to team (assumed: Python/ML generalists)**

| Case | Score | Justification |
|---|---|---|
| CS1 | 5 | A textbook ML pipeline |
| CS2 | 2 | Needs battery thermal and electrical engineering |
| CS3 | 2 | Needs Linux tc, netns and queueing theory |
| CS4 | 3 | Needs regulatory reading, which is learnable in days; the build is OCR, rules and a graph |
| CS5 | 3 | Needs embedded and automotive protocol knowledge |

**Round-2 buildability**

| Case | Score | Justification |
|---|---|---|
| CS1 | 5 | Laptop plus open data |
| CS2 | 3 | PyBaMM/liionpack exist, but credible validation is hard |
| CS3 | 4 | netns + netem + CAKE on any Linux laptop |
| CS4 | 4 | Synthetic labels from real GUDID records; OCR, barcode and SSIM libraries; no special hardware |
| CS5 | 3 | Needs a Pi 5 or ARM VM and simulated CAN/SOME-IP; <2 s is tight |

**Evidence availability**

| Case | Score | Justification |
|---|---|---|
| CS1 | 5 | Benchmark dataset plus published RMSE tables |
| CS2 | 3 | Cell databases and ageing sets, but no pack-level benchmarks |
| CS3 | 5 | flent, CAKE papers, the Comcast AQM study |
| CS4 | 4 | openFDA UDI/GUDID, the GS1 spec and CFR text are free; ISO standards are paid |
| CS5 | 4 | Pi 5 llama.cpp benchmarks, VSS, vsomeip |

**Business value to Tata Elxsi**

| Case | Score | Justification |
|---|---|---|
| CS1 | 3 | Real offerings (AI Glass, TEDAx), but not a core revenue line |
| CS2 | 3 | Real battery practice; IDV share not disclosed |
| CS3 | 4 | MCV is 33.6% of revenue and grew fastest in FY27; RDK-B CPE is core |
| CS4 | 3 | HLS is about 9% and recovering, but labeling is a named, sold service with case studies |
| CS5 | 5 | Transportation is 55%; SDV is the company's main story |

### 3.3 Totals (score × weight, maximum 500)

| Case | Crowd (15) | Diff (20) | Rubric (10) | Fit (15) | Build (15) | Evidence (10) | Business (15) | **Total** |
|---|---|---|---|---|---|---|---|---|
| CS1 Predictive maintenance | 1 | 1 | 5 | 5 | 5 | 5 | 3 | **330** |
| CS2 Battery platform | 4 | 3 | 4 | 2 | 3 | 3 | 3 | **310** |
| CS3 Adaptive QoS | 3 | 2 | 4 | 2 | 4 | 5 | 4 | **325** |
| **CS4 Med-device labeling** | 3 | 4 | 3 | 3 | 4 | 4 | 3 | **345** |
| CS5 VehicleGPT | 1 | 2 | 3 | 3 | 3 | 4 | 5 | **290** |

**Recommendation: #1 CS4. #2 fallback: CS1.**
- CS1 is the fallback because it carries the lowest execution risk if regulatory reading turns out to be impossible for you.
- If you fall back to CS1, accept that you will be competing with near-state-of-the-art public PoCs. Win on design rigour and honest evaluation, not on RMSE.

**Bluntly, the traps:**
- **CS5** is the most tempting and the worst bet for a generic team. It is the most crowded, the constraints are hard (2 GB, 2 cores, <2 s), and "LLM in the car" is exactly the deck every judge has already seen eight times this month.
- **CS3** is a trap without a Linux-networking person. The brief demands that the AI beat a deterministic baseline, and that baseline (CAKE) is excellent.

### 3.4 What would change the answer

The margins are small (345 vs 330 vs 325), so the team profile decides.

| If your team has… | Change | New result |
|---|---|---|
| A member comfortable with Linux tc, netns and iperf | CS3 fit 2 → 5 | CS3 = 370: **switch to CS3** |
| A mech/EE member who knows batteries (the Season-2 winner was a Mechanical team) | CS2 fit 2 → 5 | CS2 = 355: **switch to CS2** |
| A pharma, biomed or regulatory member | CS4 fit 3 → 5 | CS4 = 375: lock CS4 in |
| An embedded or automotive member with a Pi 5 | CS5 fit 3 → 5 | CS5 = 320: still behind; crowding kills it |
| The live page says shortlisting is per case study with a fixed number of slots | Crowding weight up | CS4 and CS2 gain further |
| Nobody will read about 40 pages of regulation in the next 24 hours | Use the fallback | **Do CS1** |

---

## 4. CS4: mapping the rubric to the slide

### 4.1 The concept, ready for the slide

**Working name: "LabelThread: self-validating labels".**
> AI proposes · rules verify · humans approve · every label element traceable to its source.

**Architecture, from left to right:**
1. **Sources.** PLM/ERP product master, specifications, the regulatory database, previous labels and artwork.
2. **Ingest and normalise.** Connectors, plus OCR and document AI for PDFs and artwork.
3. **Label Knowledge Graph.** It links Product ↔ Market ↔ Requirement clause ↔ Symbol ↔ Approved phrase ↔ Label element ↔ Approval ↔ Change order.
4. **Five engines:**
   - ① **Rule-pack engine.** Deterministic and versioned per market. Covers EU MDR Annex I §23, 21 CFR 801, ISO 15223-1 symbol applicability, and GS1/UDI syntax.
   - ② **Constrained GenAI author.** Drafts only from the approved phrase library and translation memory, and cites the source of each phrase.
   - ③ **CV verifier.** OCR, barcode decode, symbol detection, and a structural diff of approved vs revised artwork.
   - ④ **Change-impact engine.** Graph traversal answers "this parameter or regulation changed → which labels, markets and actions".
   - ⑤ **Regulatory-intelligence watcher.** Turns regulatory source diffs into *candidate* rule changes, which a regulatory-affairs reviewer must approve.
5. **Human-in-the-loop workflow.** Routed by risk and confidence; QA/RA e-sign-off.
6. **Export.** Approved templates go to the enterprise labeling system (Loftware, Kallik, BarTender), along with the audit trail and trace matrix.

**Live, real-world hooks that make this credible today:**
- **ISO 20417:2026** (Edition 2) was published 17 Mar 2026 and withdraws the 2021 edition. That is a real "regulation changed → which label specs cite the old edition?" demo. [S] [ISO](https://www.iso.org/standard/88714.html), [EVS](https://www.evs.ee/en/iso-20417-2026)
- **EUDAMED UDI/device registration** became mandatory on 28 May 2026. The legacy-device deadline is about 27–28 Nov 2026. So a label ↔ registry consistency check is topical. [S] [HPRA](https://www.hpra.ie/news-events/news/article/mandatory-use-of-eudamed-modules-for-medical-devices), [DNV](https://www.dnv.com/article/eudamed-mandatory-use-what-manufacturers-need-to-know/)
- **21 CFR 801.40.** The UDI must appear in both plain text and AIDC form, and the label must disclose the AIDC. This is fully checkable by rules. [S] [eCFR](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-H/part-801/subpart-B/section-801.40)
- **GS1 Application Identifiers.** (01) GTIN is 14 digits; (17) expiry is YYMMDD; (10) lot and (21) serial are up to 20 alphanumeric characters. These are deterministic checks. [S] [GS1 UK](https://www.gs1uk.org/knowledge-hub/how-do-i-capture-a-gtin-and-production-information-pi-in-a-barcode)
- **Free product master.** FDA GUDID is available through the [openFDA device/udi](https://open.fda.gov/apis/device/udi) endpoint and [AccessGUDID parse_udi](https://accessgudid.nlm.nih.gov/resources/developers/v3/parse_udi_api). [S]
  - The GUDID record says which production identifiers (lot, serial, expiry) the label must carry.
  - That makes a "label ↔ registration" mismatch check possible.

**Validation design (this earns "Accuracy & validation").**
- **Seeded-defect benchmark.**
  - Build *N* synthetic labels from real GUDID records.
  - Inject the defect classes the brief itself lists in pain point 10: outdated symbol, wrong identifier, missing information, inconsistent terminology, wrong revision, wrong market.
  - Report per-class recall and false-alarm rate.
  - Also report reviewer minutes per label against a **timed manual-checklist baseline** that you run yourselves.
- **Rule of honesty.** Put a number on the slide **only if you measured it.** Otherwise label it as a **"target"**, for example "Target: 100% of UDI syntax/check-digit defects; ≥ X% of symbol defects".

**Optional problem-framing statistic.** About 7.1% of 2025 recall events with a known cause were labeling-related.
- This comes from a secondary analysis of openFDA data. [S] [QIA](https://www.qi-a.com/news/what-causes-medical-device-recalls-an-analysis-of-fda-data/)
- The ~25% figure that circulates online has no source. Avoid it.
- Better: compute the share yourself from the openFDA `device/recall` root-cause field, and cite your query.

### 4.2 Rubric → slide element (nothing unscored, nothing missing)

The CS4 evaluation criteria, taken verbatim from the PDF, are the seven rows below.

| CS4 criterion | Slide element that earns it | Content cue |
|---|---|---|
| Understanding of the labeling problem | **Zone ① Problem** (top left) | "1 product change → 30+ labels × 20+ languages × N markets" (quoted from the brief); the 18-step traditional flow compressed to one line with 3 red hotspots (manual data copying, manual redlining, repeated review) |
| Regulatory/compliance awareness | **Zone ② Regulation chips** (under ①) | Chips for EU MDR Annex I §23, 21 CFR 801.20/801.40, ISO 15223-1:2021, ISO 20417:2026, IMDRF N52, and GS1 AIs (01)(17)(10)(21); plus "rule-packs are versioned per market and edition" |
| Innovation in AI-driven label design | **Engine ② callout plus the "self-validating" tagline** | GenAI constrained to an approved phrase library with a citation per phrase; symbol recommender driven by market × device attributes |
| AI/automation platform | **Zone ③ Hero architecture** (centre) | The 6-stage flow and 5 engines; each engine labelled with its named open-source components (versions in the footer) |
| End-to-end process coverage | **Zone ④ Coverage strip** (under the diagram) | 10 pain points × engines tick-grid ("10/10 covered"), mapped to the 18-step process ribbon |
| Accuracy & validation approach | **Zone ⑤ Proof and targets** (right) | Seeded-defect benchmark design, a baseline-vs-proposed table, the confidence → human-routing rule |
| Traceability & auditability | **A trace-path mini-graphic inside ③ or ⑤** | One example: `"Sterile EO" symbol → ISO 15223-1 ref → GUDID sterilization field → spec rev C → RA approval #123 → CO-456`; immutable audit log |
| *(not scored, but needed for credibility)* | **Zone ⑥ Risks and ⑦ Round-2 plan; footer** | Three risk → mitigation rows (hallucination, licensed ISO symbol artwork, OCR on low-contrast print); a 4-week Round-2 build plan; a prototype-vs-production boundary line |

**What is deliberately left out:** generic "AI market size" numbers, an AR-glasses idea (approach 9), and a "fully autonomous agents" vision as the headline.
- At most, approach 10 gets one line as "future".
- The judges asked for compliance and patient safety, and an autonomous-agents headline reads as risk.

### 4.3 Fallback (CS1) rubric mapping, in brief

| Criterion (weight) | Slide element |
|---|---|
| Problem 15 | Top strip: closed loop "sensor → RUL → work order"; the cost of unplanned vs scheduled maintenance, qualitative only |
| Architecture 20 | Hero diagram: data → features → model → agent → work order, with the MLOps loop drawn as a return arrow |
| Data engineering 15 | Box: drop flat sensors; k-means (k = 6) regime normalisation for FD002/FD004 fitted on train only ([S](https://arxiv.org/pdf/2301.05031)); causal rolling features; RUL cap at 125 ([S](https://arxiv.org/pdf/2409.19629)) |
| ML 20 | Box: model choice with reasons; evaluate on the last cycle per engine ([S](https://arxiv.org/pdf/2212.14612)); RMSE plus the NASA asymmetric score; state of the art is about 11 RMSE on FD001/FD003 ([S](https://arxiv.org/pdf/2405.12377)) |
| MLOps & agent 15 | Decision table: severity = f(RUL lower bound, anomaly score, model disagreement) → P1/P2/P3/human review; drift → retrain → champion/challenger gate |
| Dataset coverage 10 | A 4-column FD001–FD004 strip showing what changes per subset (conditions × fault modes) |
| Communication 5 | Consistent numbering and legend; one claim per box |

Your differentiator in CS1 has to be **decision quality**, not accuracy. Report the cost-weighted triage outcome ("missed P1s vs false P1s"), not just RMSE.

---

## 5. Slide layout: two wireframes

**Template geometry** ([V], from the .pptx):
- Content slide is 13.33 × 7.5 in.
- The TELIPORT logo occupies the top-left 2.6 × 0.85 in. The Tata Elxsi logo occupies the top-right 0.9 × 0.7 in.
- The default title placeholder is **1.45 in tall**. Shrink it to about 0.55 in; otherwise you lose 20% of the slide.
- **Usable area:** x 0.3 → 13.0 in, y 0.85 → 7.35 in (about 12.7 × 6.5 in).
- Keep the logos untouched.

**Font floor:**
- Body text: **10 pt minimum**. Diagram labels: **9 pt minimum**. Nothing below 8 pt, anywhere.
- Title: 22–24 pt. Key numbers: 20–28 pt.
- Rationale: in a PDF viewer about 1,440 px wide, the slide renders at roughly 108 px per inch, so 10 pt ≈ 15 px (readable) and 8 pt ≈ 12 px (strain).

**Other rules:**
- Use at most 2 accent colours plus grey. Red is reserved for "problem/hotspot".
- Number the zones ①–⑦ so the reading order is explicit.

### Layout A, "Problem → System → Proof" (recommended)
```
┌──────────────────────────────────────────────────────────────────────────────────┐
│[TELIPORT]   LabelThread — self-validating medical-device labels (24pt)   [TATA]  │
│             AI proposes · rules verify · humans approve · every element traced   │
├───────────────┬──────────────────────────────────────────────┬───────────────────┤
│① PROBLEM      │③ ARCHITECTURE (hero, ~48% of area)            │⑤ PROOF & TARGETS  │
│ 1 change →    │ Sources ─► Ingest/OCR ─► LABEL KNOWLEDGE GRAPH│ Baseline │ Ours   │
│ 30+ labels ×  │                          │  ┌─①Rule-packs──┐  │ manual   │ rules+ │
│ 20+ languages │                          ├──┤ ②GenAI(lib)  │  │ checklist│ CV+HITL│
│ ▬▬▬▬▬▬▬▬▬▬▬▬  │                          │  │ ③CV verifier │  │ Seeded-defect bench │
│ process line  │                          │  │ ④Impact      │  │ recall / false-alarm│
│ ●hotspot ×3   │                          │  └─⑤Reg-watch───┘  │ min per label       │
├───────────────┤                 HITL e-sign ─► Loftware/Kallik│ (measured or TARGET)│
│② REGULATION   │    trace: symbol→clause→GUDID→spec→approval→CO├───────────────────┤
│ [MDR AnxI §23]├──────────────────────────────────────────────┤⑥ RISKS→MITIGATION  │
│ [21CFR801.40] │④ COVERAGE: 10 pain points × engines  ✓✓✓✓✓✓✓✓✓✓│ 3 rows             │
│ [ISO15223-1]  │   process ribbon: Gap→Content→Redline→Review…  ├───────────────────┤
│ [ISO20417:26] │                                              │⑦ ROUND-2 PLAN wk1-4│
│ [GS1 AIs]     │                                              │ PoC scope boundary │
├───────────────┴──────────────────────────────────────────────┴───────────────────┤
│ Stack: Tesseract 5.5 · zxing-cpp 3.1 · OpenCV · scikit-image SSIM · Neo4j/NetworkX│
│ · FastAPI · open SLM · Data: openFDA GUDID · Prototype ≠ production: no validated │
│ QMS / Part 11 certification claimed                                     (9pt)    │
└──────────────────────────────────────────────────────────────────────────────────┘
 column widths ≈ 3.0in | 6.4in | 3.0in, gutters 0.15in
```
- **Reading order** is ①②, then ③④, then ⑤⑥⑦, which mirrors "why → what → proof".
- **Why it wins:** a judge scanning left to right meets the criteria in the PDF's own order.

### Layout B, "Hero band" (Z-pattern)
```
┌──────────────────────────────────────────────────────────────────────────────────┐
│[TELIPORT]  Title + one-line promise                                      [TATA]  │
│ KPI chips:  [10/10 pain points]  [5 market rule-packs]  [target: 0 missed UDI]   │
├──────────────────────────────────────────────────────────────────────────────────┤
│③ FULL-WIDTH ARCHITECTURE (12.7in × 2.8in) with numbered callouts ①–⑤ on engines  │
│ Sources → Ingest → Knowledge Graph → Engines → HITL → Labeling system + audit    │
├────────────────────┬────────────────────┬────────────────────┬───────────────────┤
│ PROBLEM + REG      │ VALIDATION         │ TRACEABILITY       │ ROUND-2 PLAN +    │
│ hotspots, chips    │ seeded-defect,     │ one worked trace   │ RISKS             │
│                    │ baseline vs ours   │ path + audit log   │                   │
└────────────────────┴────────────────────┴────────────────────┴───────────────────┘
```
- **Strength:** gives the diagram the most width.
- **Weakness:** the problem is pushed to the bottom left, so a tired reviewer sees the solution before the "why".
  - Use B only if your architecture won't fit in 6.4 in.

**Recommendation: Layout A.** Build it as native PowerPoint shapes, not a pasted screenshot, so the text stays sharp in the PDF.

### 5.1 The "judge in 60 seconds" test

| Time | The reviewer must already know | Carried by |
|---|---|---|
| 10 s | What it is, for whom, and why it's different: "self-validating labels; deterministic rules plus constrained AI; traceable" | Title, tagline, one KPI/target |
| 30 s | How it works end to end; which regulations it encodes; that the AI is bounded and humans approve | Zone ③ arrows, Zone ② chips, the HITL box |
| 60 s | How you'll prove it, what's real vs future, what you build in Round 2 | Zones ⑤⑥⑦ and the footer |

Test it on two people outside the team. Show the slide for 60 s, take it away, and ask them to say back the three things above. Fix whatever they miss.

### 5.2 Credibility signals to include

- **Quantified targets** labelled as targets, plus any measured spike result with its N.
- **Named components with versions**, all [V] on PyPI/GitHub, 28 Oct 2026:
  - zxing-cpp 3.1.1 (https://pypi.org/project/zxing-cpp/)
  - Tesseract 5.5.x (https://github.com/tesseract-ocr/tesseract)
  - PaddleOCR 3.7.0 (https://pypi.org/project/paddleocr/)
  - python-doctr 1.1.0 (https://pypi.org/project/python-doctr/)
  - opencv-python 5.0 (https://pypi.org/project/opencv-python/)
  - scikit-image 0.26 SSIM (https://pypi.org/project/scikit-image/)
- **An explicit baseline vs proposed:** a manual checklist, timed by you, against the tool.
- **A prototype-vs-production boundary.** For example: "PoC uses synthetic labels and public GUDID data; production needs a validated QMS (ISO 13485), Part 11 e-records and licensed ISO symbol artwork".
- **Three risks with mitigations:**
  - GenAI hallucination → phrase library plus rule gate.
  - Low-contrast print OCR → barcode-first verification plus human review.
  - ISO symbol licensing → use the standard's references, not redistributed artwork.
- **A one-line Round-2 build plan:**
  - Week 1: rule-pack and GS1/UDI checks.
  - Week 2: CV diff and symbol checks.
  - Week 3: graph and impact analysis.
  - Week 4: seeded-defect benchmark and demo.

---

## 6. Mistakes to avoid

1. **LLM-for-everything.** "GenAI generates compliant labels" with no deterministic gate is the median CS4 deck. Judges in a regulated domain read it as risk.
2. **Unsourced business numbers** ("−72% cost", "$3.5M/yr"). Use targets plus a measurement plan instead. A public Season-4 deck already does this (§2.3); don't be the second.
3. **Claiming certification** (FDA-cleared, Part 11-compliant, DO-178C). Say "designed to support" and state the boundary.
4. **Buzzword stacking** (blockchain + AR + agents + digital twin). Each technology must name the pain point it removes; anything else gets cut.
5. **A microscopic font** to cram everything in. Honour the 10 pt floor. Cut text, not size.
6. **Ignoring stated constraints.** Examples: "no LLM" in CS1's agent, "no cloud" and "≤2 GB" in CS5, "AI must beat a deterministic baseline" in CS3. In CS4 the equivalent is "accuracy & validation" and "traceability", which are explicit criteria and must appear on the slide.
7. **Wrong regulatory details.** Examples: getting the UDI structure wrong (DI vs PI), citing ISO 20417:2021 as current, or inventing symbol counts. One error discredits the whole slide with an RA judge.
8. **Changing the template.** Do not move or remove the logos, add slides, or change the aspect ratio. Fill in "Case Study No. 4" and the team details on the cover.
9. **A screenshot of a diagram** that turns blurry in the PDF.
10. **Submitting at 23:50.** Portals crash. See the buffer in §7.

---

## 7. Execution plan (Thu 29 Oct → Sun 1 Nov, IST)

**Roles, for a team of 3** (for 2 people, B also takes C's role):
- **A: Regulatory/domain lead.** Owns rule-packs, regulation chips and the coverage matrix.
- **B: Tech lead.** Owns the architecture, the evidence spike and the validation design.
- **C: Design/evidence lead.** Owns the template, layout, diagram rendering, citations and the checklist.

**Thursday 29 Oct**

| Time | A | B | C |
|---|---|---|---|
| 10:00–11:00 | **All:** log in to the portal and confirm the deadline, file rules and registration. Re-read the CS4 PDF together. Go/no-go on CS4 vs CS1 using §3.4. | | |
| 11:00–15:00 | Read MDR Annex I §23, 21 CFR 801.20/801.40/830, the IMDRF N52 principles, and ISO 15223-1/20417 summaries. Draft rule-pack v0 (≈20 rules, each with its clause ID). | Architecture v1; data plan; pull ~200 GUDID records via openFDA | Set up Layout A in the real template; shrink the title; build the grid and styles |
| 15:00–19:00 | Pain-point → engine coverage matrix; condensed process line with hotspots | **Evidence spike:** GS1 element-string parser, GTIN check digit, (17) date validation, PI-required vs GUDID flags, run on real records plus seeded defects | Native-shape architecture diagram v1 |
| 19:00–22:00 | **All:** assemble v0 (complete, ugly). | | |

**Friday 30 Oct**

| Time | A | B | C |
|---|---|---|---|
| 09:00–13:00 | Regulation chips, trace-path example | Spike results (measured, with N) or targets; validation design | v1 layout |
| 13:00–14:00 | **All:** 60-second test with two outsiders; note what they missed. | | |
| 14:00–20:00 | Risks and mitigations; Round-2 plan | Footer stack with versions; prototype-vs-production line | Density pass: cut text, enforce the font floor |
| 20:00–22:00 | **All:** v2. Export to PDF and check it at 100% and 50% zoom. | | |

**Saturday 31 Oct**

| Time | Work |
|---|---|
| 10:00–14:00 | **Domain red-team.** Send v2 to a biomed or pharma faculty member or a senior with regulatory-affairs/QA exposure. Fix every factual issue. |
| 14:00–19:00 | Polish: alignment, colour, consistent numbering; re-verify every number and clause ID against its source. |
| **20:00** | **Freeze v3, which is fully submittable.** If the portal allows re-upload, **submit v3 now**. This hedges the 31 Oct date conflict. |

**Sunday 1 Nov**

| Time | Work |
|---|---|
| 09:00–13:00 | Final polish only. No new content. |
| 13:00–15:00 | Final export; run the checklist below. |
| **≤ 17:00** | **Final upload.** This leaves ≥ 6 h 59 m of buffer. Screenshot the confirmation. |
| 17:00–23:59 | Buffer only: portal issues, re-upload if corrupted. |

### Pre-submission checklist
- [ ] The deadline, file type, size limit and naming rule were confirmed on the live page (and screenshotted).
- [ ] The cover says "Case Study No. 4" (or 1); team name, member names, college and year are filled in. Logos are untouched.
- [ ] Exactly the template's 2 slides at 16:9, unless the portal says otherwise.
- [ ] Every one of the 7 criteria is visibly answered (tick against §4.2).
- [ ] No text below 9 pt, body text ≥ 10 pt; checked at 100% zoom in the exported PDF.
- [ ] Every number is either measured (with N and method) or explicitly a "target". No unsourced $ or % figures.
- [ ] Regulatory references are exact (edition years, clause numbers) and match the sources.
- [ ] Library versions are listed; data sources are named.
- [ ] Prototype-vs-production boundary, risks and Round-2 plan are present.
- [ ] Fonts are embedded and the PDF is under 5 MB (to be safe). The file opens correctly on another machine.
- [ ] Nothing in the deck you are not willing to give to Tata Elxsi (IP clause).
- [ ] Uploaded before 17:00 on 1 Nov; confirmation screenshot saved.

---

## 8. Open questions for you

1. **Team profile.** Size, branches/years, skills, hardware and available hours. §3.4 shows exactly which answers flip the pick.
2. **The real Round-1 deadline** on your portal: 24 Oct, 31 Oct or 1 Nov? Is re-upload allowed before the deadline?
3. **Are you registered?** Public listings say registration closed 23 Oct.
4. **File rules:** PDF only or PPTX allowed? Size limit? Naming convention? Are hyperlinks (for example to a GitHub demo) or an appendix allowed? A competitor repo interprets the format as "2 slides total".
5. **Shortlisting:** per campus, per case study, or national? Season 1 shortlisted "top teams of each campus".
6. **IP:** given the "exclusive property" clause, are you comfortable working in a *public* GitHub repo? Several rivals do.
7. Do you have access to a biomed or pharma faculty member or alumnus for the Saturday red-team?

---

## 9. Sources

**Local, read in full**
- `problems/Case Study 1_ACTG_Predictive_Maintenance.pdf`
- `problems/Case Study 2_IDV_Battery_Energy_System.pdf`
- `problems/Case Study 3_MCV_Adaptive QoS Engine for Mixed Home Broadband Traffic.pdf`
- `problems/Case Study 4_HLS_End-to-End Medical Device Labeling Automation Management.pdf`
- `problems/Case Study 5_TBU_Vehicle Information using On-Device SLM or LLM.pdf`
- `problems/Teliport S4_Submission Template.pptx`

**Competition**
- https://gradpartners.in/e/Tata-Elxsi-TELIPORT-Season-4-347 (not renderable from this session: proxy 403)
- https://unstop.com/hackathons/tata-elxsi-teliport-season-4-gl-bajaj-institute-of-management-greater-noida-1767967/amp
- https://adgips.ac.in/tata-elxsi-teliport-season-4-registration-for-b-tech-2027-2028-batches/
- https://www.9curry.com/notices/eb5187
- https://hiretoday.in/competitiondetails/40000213
- https://www.scribd.com/document/984306902/Registration-for-Tata-Elxsi-TELIPORT-SEASON-3-for-2026-2027-Graduating
- https://unstop.com/hackathons/tata-elxsi-teliport-tata-elxsi-limited-768116
- https://x.com/tataelxsi/status/1764576516090765651
- https://hub.rgukt.ac.in/hub/notice/download/notice.upload_attach.ad0ae857f4ea76ec.5441544120456c7873692054454c49504f525420536561736f6e20322d2031372d31302d323032342d34382e706466.pdf
- https://gradpartners.in/e/Tata-Elxsi-TELIPORT-Season-2-156
- https://www.thehitavada.com/Encyc/2025/7/5/Ramdeobaba-University-students-shine-at-national-level.html
- https://www.linkedin.com/in/raj-motwani-978143204/
- https://www.bseindia.com/xml-data/corpfiling/AttachHis/62dfeaa8-14dd-47a8-9f0e-bc41023428ff.pdf
- https://d1y69b020rytqm.cloudfront.net/PDF/Financial-Statements/July2025/Tata-Elxsi-Q126-Fact-Sheet-2.pdf
- https://gradpartners.in/e/Tata-Elxsi-TELIPORT-Season-3-246
- https://d1y69b020rytqm.cloudfront.net/PDF/Financial-Statements/July2026/Fact-Sheet-Q1-FY26-27.PDF

**Season-4 competitor repos**
- https://github.com/TabishShahMohsin/self-healing-fleet
- https://github.com/vishal88736/aeroguard-predictive-maintenance
- https://github.com/HarshalTheGamer/TATA_Elxsi
- https://github.com/anumodit740/Tata-Elxi
- https://github.com/grv-io/packpilot
- https://github.com/shreyashsri79/aqose
- https://github.com/soubhagyadixit41-ops/AI-BASED-MEDICAL-DEVICE-LABELING
- https://github.com/Edward-Eughene-Timothy/certus-vss
- https://github.com/meet-png/edgecar-ai

**Crowding searches**
- https://github.com/search?q=cmapss&type=repositories
- https://github.com/search?q=cmapss+mlflow&type=repositories&s=updated&o=desc
- https://github.com/search?q=battery+pack+design&type=repositories&s=updated&o=desc
- https://github.com/search?q=adaptive+qos&type=repositories&s=updated&o=desc
- https://github.com/search?q=medical+device+labeling&type=repositories&s=updated&o=desc
- https://github.com/search?q=VehicleGPT&type=repositories&s=updated&o=desc

**Tata Elxsi: financials**
- https://www.prnewswire.com/news-releases/tata-elxsi-delivers-healthy-revenue-growth-of-3-4-qoq-and-15-yoy-in-q2-fy27--302907117.html
- https://upstox.com/news/market-news/earnings/tata-elxsi-q2-fy-27-results-net-profit-flat-at-170-crore-qo-q-firm-sees-broad-based-growth-across-all-three-key-verticals/article-201777/
- https://www.whalesbook.com/corporate-news/English/technology/Tata-Elxsi-FY26-Revenue-Up-08percent-Declares-indian-rupee75-Dividend/6a1d66148133c0299541d18b

**Tata Elxsi: HLS**
- https://www.tataelxsi.com/industries/healthcare-and-life-sciences/medical-device-regulatory-compliance/medical-device-packaging-labeling
- https://www.tataelxsi.com/storage/insights/November2022/Tata-Elxsi-Whitepaper-Impact-of-EU-MDR-on-Medical-Device-Labeling.pdf
- https://tataelxsi.com/storage/insights/August2021/EU-MDR-Gap-Assessment-&-Remediation-of-330-Product%20Systems.pdf
- https://tataelxsi.com/careers-experience/loftware-specialist
- https://www.tataelxsi.com/news-and-events/press-releases/tata-elxsi-launches-anatel-an-ai-native-software-development-platform-for-healthcare-and-med-tech-powered-by-openana
- https://www.tataelxsi.com/news-and-events/press-releases/tata-elxsi-launches-vitel-a-material-intelligence-solution-for-med-tech-powered-by-viridium-ai

**Tata Elxsi: ACTG**
- https://www.tataelxsi.com/platforms/tedax-advanced-data-analytics-platform
- https://www.tataelxsi.com/services/data-analytics/advanced-analytics-and-machine-learning
- https://tataelxsi.com/products/ai/lexi
- https://www.tataelxsi.com/industries/aerospace/aerospace-digitalization

**Tata Elxsi: IDV**
- https://tataelxsi.com/industries/automotive/battery-pack-development
- https://www.tataelxsi.com/insights/case-study/next-gen-battery-management-system-bms-development
- https://www.autocarpro.in/news/tata-elxsi-and-minespider-launch-mobius-for-battery-lifecycle-traceability-124506
- https://www.tataelxsi.com/news-and-events/tata-elxsi-launches-coalesce-an-innovative-xr-platform-for-digital-twins-and-remote-3d-collaboration-powered-by-the-snapdragon-spaces-xr-platform

**Tata Elxsi: MCV**
- https://www.tataelxsi.com/industries/broadcast-and-media/distribution-and-delivery/rdk-nextgen-cpe-engineering
- https://www.tataelxsi.com/platforms/icx-cpe-management-platform
- https://www.tataelxsi.com/platforms/neuron-autonomous-network-platform
- https://www.tataelxsi.com/news-and-events/press-releases/tata-elxsi-and-sky-mark-a-major-milestone-in-ai-led-autonomous-network-transformation-with-neuron

**Tata Elxsi: TBU**
- https://autocarpro.in/news/tata-elxsi-and-qualcomm-collaborate-to-advance-software-defined-vehicle-development-124212?amp=1
- https://www.tataelxsi.com/platforms/tether-auto-connected-vehicle-platform
- https://www.tataelxsi.com/platforms/devstudioai-a-multi-agentic-design-and-engineering-studio
- https://www.tataelxsi.com/industries/automotive/case/ecockpit-services
- https://tataelxsi.com/industries/automotive/automotive-virtualization

**CS4 regulation and data**
- https://www.iso.org/standard/88714.html
- https://www.evs.ee/en/iso-20417-2026
- https://www.iso.org/standard/77326.html
- https://compliancenavigator.bsigroup.com/en/medicaldeviceblog/updated-requirements-and-guidance-on-symbols-for-use-with-medical-devices/
- https://www.hpra.ie/news-events/news/article/mandatory-use-of-eudamed-modules-for-medical-devices
- https://www.dnv.com/article/eudamed-mandatory-use-what-manufacturers-need-to-know/
- https://www.ecfr.gov/current/title-21/chapter-I/subchapter-H/part-801/subpart-B/section-801.40
- https://www.fda.gov/regulatory-information/search-fda-guidance-documents/unique-device-identification-system-form-and-content-unique-device-identifier-udi
- https://www.gs1uk.org/knowledge-hub/how-do-i-capture-a-gtin-and-production-information-pi-in-a-barcode
- https://open.fda.gov/apis/device/udi
- https://accessgudid.nlm.nih.gov/resources/developers/v3/parse_udi_api
- https://www.qi-a.com/news/what-causes-medical-device-recalls-an-analysis-of-fda-data/
- https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02017R0745-20230320
- https://www.imdrf.org/documents/principles-labelling-medical-devices-and-ivd-medical-devices

**CS4 tools**
- https://pypi.org/project/zxing-cpp/
- https://github.com/tesseract-ocr/tesseract
- https://pypi.org/project/paddleocr/
- https://pypi.org/project/python-doctr/
- https://pypi.org/project/opencv-python/
- https://pypi.org/project/scikit-image/

**CS1 fallback**
- https://arxiv.org/pdf/2301.05031
- https://arxiv.org/pdf/2409.19629
- https://arxiv.org/pdf/2212.14612
- https://arxiv.org/pdf/2405.12377
- https://pypi.org/project/mlflow/
- https://pypi.org/project/lightgbm/
