# Citibank — AI Pre-Sales Brief
### Improving Operational Efficiency, Customer Experience & Regulatory Standing Through AI

---

## 1. Executive Summary

**Recommendation:** Citi should launch a governed AI program anchored in three high-priority use cases — AML/KYC alert triage augmentation, regulatory change impact assessment, and U.S. Personal Banking contact center agent augmentation — sequenced to deliver measurable efficiency gains while directly strengthening the data governance and controls infrastructure that regulators are actively scrutinizing.

The core insight driving this recommendation is that Citi's remaining OCC and Federal Reserve consent orders are not a barrier to AI investment — they are a strategic frame for it. AI use cases that simultaneously reduce operational cost *and* improve auditability, data lineage, and compliance controls will earn faster internal approval, align with leadership's transformation narrative, and be viewed favorably by regulators. Use cases that require clean customer data or carry higher model risk are sequenced after this foundation is in place.

The value opportunity is material: AML operations, regulatory change management, and contact center servicing collectively represent significant labor cost and regulatory risk exposure at Citi's scale. With $11.8 billion in annual technology spend and an existing Google Cloud/Vertex AI partnership already in place, the infrastructure to move quickly exists. What is needed is a disciplined, governance-first deployment roadmap — which this brief provides.

---

## 2. Company & Industry Context

**Business Model & Scale**
Citi is a global universal bank serving individuals, corporations, and governments across more than 160 countries, organized into five segments: Services, Markets, Banking, Wealth, and U.S. Personal Banking. 2024 revenue was $81.1 billion; net income was $12.7 billion. The bank facilitates more than $3.3 trillion in annual cross-border transactions.

**Strategic Pivot**
Citi is actively divesting consumer banking operations in 13 international markets to concentrate capital and management attention on core franchises — primarily the United States, Mexico, and its institutional businesses. This focus shift makes U.S. Personal Banking a high-priority investment target and creates organizational pressure to do more with leaner operations.

**Technology Investment & Modernization**
Citi has spent over $30 billion on technology in the past three years, including $11.8 billion in 2024 alone. A multi-year strategic agreement with Google Cloud, announced in October 2024, is the centerpiece of its infrastructure modernization. The bank has retired over 1,250 legacy applications since 2022 and is rebuilding its CitiDirect® platform on a cloud-native, microservices architecture. Thirty thousand developers have been equipped with generative AI coding assistants.

**The Defining Constraint: Active Regulatory Enforcement**
Citi continues to operate under two enforcement actions from the OCC and Federal Reserve, both originating from a 2020 consent order citing failures in risk management, data governance, and internal controls. A 2024 amendment added a $136 million fine for insufficient progress on data management. As of late 2025, one amended order has been lifted, but the original enforcement actions remain active.

This regulatory context is not incidental — it shapes the feasibility, sequencing, and governance requirements for every AI initiative. For Citi, AI governance is inseparable from enterprise controls governance. Model explainability, auditability, and data lineage are non-negotiable requirements, not nice-to-haves.

---

## 3. Where AI Can Create Value

The following map covers Citi's major business functions on a MECE basis, identifying where AI creates meaningful value and flagging readiness constraints.

| Business Function | AI Value Opportunity | Readiness Signal |
|---|---|---|
| **Financial Crime & Compliance Operations** | Alert triage augmentation, KYC document intelligence, SAR narrative drafting | High — structured data exists; regulatory alignment strong |
| **Regulatory Affairs / Legal** | Regulatory change monitoring, controls gap mapping, policy update workflows | High — text-based inputs; low customer data risk; directly addresses consent order agenda |
| **U.S. Personal Banking — Contact Center** | Real-time agent assist, after-call work automation, complaint classification | Medium-High — well-understood deployment pattern; knowledge base quality is key dependency |
| **Transaction Services / CitiDirect** | Trade finance document extraction, payment instruction validation, SWIFT message processing | Medium — high-value but complex multi-jurisdictional document flows; benefits from in-flight CitiDirect modernization |
| **Corporate & Investment Banking — Credit** | Credit memo drafting, underwriting analyst augmentation, covenant monitoring | Medium — structured credit data required; MRM burden is high for credit decision-adjacent models |
| **Internal Audit & Controls** | Workpaper generation, evidence triage, controls testing automation | Medium — high governance alignment; lower urgency than front-line operations |
| **Technology & Engineering** | AI-augmented code review, legacy code documentation, mainframe modernization acceleration | High feasibility — already deployed (GitHub Copilot, Devin); incremental expansion is low-risk |
| **Wealth Management** | Client proposal generation, CIO commentary drafting, portfolio commentary personalization | Medium — lower priority given international divestiture strategy; U.S. wealth segment is viable target |
| **Markets / Trading** | Quantitative research augmentation, earnings summarization, regulatory reporting | Medium — specialized domain; existing quant infrastructure complicates integration |
| **HR & Workforce** | Policy Q&A, onboarding automation, internal knowledge search | Low-Medium — lower strategic priority; high replicability across peers |

**Headline observation:** The highest near-term value is concentrated in compliance operations and customer servicing — both areas where AI augments human judgment in high-volume, rule-intensive workflows without requiring autonomous decision-making.

---

## 4. Prioritized Use-Case Shortlist

### Ranked Shortlist

| Priority | Use Case | Function | Impact | Feasibility | Time to Value |
|---|---|---|---|---|---|
| **1** | AML/KYC Alert Triage & Investigation Augmentation | Financial Crime / Compliance Ops | High | Medium | 4–8 months |
| **2** | Regulatory Change Impact Assessment & Controls Mapping | Regulatory Affairs / Compliance | High | Medium | 3–6 months |
| **3** | U.S. Personal Banking Contact Center Agent Augmentation | Retail Customer Experience | High | Medium-High | 3–5 months |
| **4** | CitiDirect Document Intelligence (Trade Finance & Payments) | Transaction Services / Ops | High | Medium | 6–9 months |
| **5** | Credit Memo & Underwriting Analyst Augmentation | Corporate & Investment Banking | Medium-High | Medium | 6–9 months |
| **6** | Internal Audit Workpaper Generation & Evidence Triage | Internal Audit / Controls | Medium | Medium-High | 3–5 months |
| **7** | Developer Velocity: Code Review & Legacy Modernization | Technology / Engineering | Medium | High | Weeks–months |
| **8** | Wealth Management Client Proposal & Commentary Generation | Wealth / Relationship Mgmt | Medium | Medium-High | 3–5 months |

### Prioritization Rationale

The sequencing is governed by a single governing principle: **AI use cases that simultaneously improve operations and serve the regulatory remediation agenda are prioritized, because they are the ones Citi's leadership will fund, risk teams will approve, and regulators will view favorably.**

**Why Priority 1 (AML/KYC) leads:** It sits at the intersection of three converging forces. First, it directly addresses one of the consent order domains — financial crime controls — giving it regulatory justification. Second, it operates on structured transactional data that Citi already governs, reducing data readiness risk. Third, it generates measurable, auditable efficiency gains (analyst hours saved, false positive reduction rates) that can be reported to regulators as concrete transformation evidence. Citi's existing AI investment in fraud detection means some model risk governance precedent likely exists, shortening the MRM approval path.

**Why Priority 2 (Regulatory Change) goes second:** The primary inputs are regulatory text documents — ideally suited to large language models and carrying low privacy risk. This use case produces output that regulators themselves can evaluate: well-documented, traceable impact assessments. It also addresses the systemic issue the consent orders cite directly (inadequate controls monitoring), and it compounds in value by reducing the risk of future enforcement actions.

**Why Priority 3 (Contact Center) ranks third:** U.S. Personal Banking is Citi's stated strategic core post-divestiture. Contact center agent augmentation is among the most proven, lowest-risk AI deployment patterns in banking. The customer-facing risk is low because AI assists agents, not customers directly. Its placement here — ahead of other high-value use cases — reflects both the large addressable cost base and the relative implementation maturity of this pattern.

**Priorities 4–8** are high-value but carry higher data readiness requirements, greater MRM overhead, or sit in business units where Citi's strategic focus is narrowing. They are best sequenced after the governance and data infrastructure built under the first three use cases is operational.

---

### Value Models for Top 3 Use Cases

#### Priority 1: AML/KYC Alert Triage & Investigation Augmentation

**Value Driver 1 — Labor efficiency in alert review:**
> `(AML Analyst FTEs) × (% time on alert triage and documentation) × (AI-driven reduction in that time) × (Loaded annual cost per FTE)`
>
> *Benchmark assumption:* Industry research at Tier-1 banks indicates analysts spend 60–70% of time on data gathering and documentation (vs. judgment). AI augmentation typically reduces this component by 30–50% in comparable deployments.

**Value Driver 2 — Regulatory risk reduction:**
> This is not a cost saving — it is a risk-adjusted expected value reduction. A single enforcement action (e.g., the 2024 $136M fine) dwarfs the cost of an AI program. Improved controls documentation and alert throughput directly reduce this tail risk. Treat as a strategic multiplier, not a line item.

**Value Driver 3 — Capacity leverage against growing transaction volumes:**
> As Citi's cross-border transaction volumes grow, alert volumes grow proportionally. AI augmentation decouples analyst headcount growth from transaction volume growth — a long-term cost containment driver.

**Inputs needed to model:**
- Current AML analyst FTE count (first- and second-line financial crime functions)
- Current alert volume and confirmed false positive rate
- Average time per alert review (baseline measurement)
- Loaded FTE cost (fully burdened)
- Current AML operations budget (to contextualize the opportunity)

**Benchmark range:** Industry benchmarks suggest 20–40% reduction in analyst time per alert in comparable augmentation deployments. Exact value is highly sensitive to Citi's actual FTE count and alert volumes — *must be validated in discovery.*

---

#### Priority 2: Regulatory Change Impact Assessment & Controls Mapping

**Value Driver 1 — Labor efficiency in impact assessment:**
> `(Regulatory analyst / lawyer FTEs on change monitoring) × (% time on research and document production) × (AI-driven reduction) × (Loaded cost per FTE)`
>
> *Benchmark assumption:* Impact assessments that currently take weeks can be reduced to days with AI-generated first-pass drafts; LLM summarization of regulatory text is a well-documented capability.

**Value Driver 2 — Coverage expansion:**
> AI can monitor all 160+ jurisdictions simultaneously — a scope that manual processes cannot match. Coverage gaps represent latent regulatory risk that is currently unpriced.

**Value Driver 3 — Fine exposure reduction:**
> Improved regulatory tracking directly reduces the probability of a missed requirement. Given Citi's active enforcement status, even a small reduction in that probability has significant expected value.

**Inputs needed to model:**
- Regulatory affairs / compliance FTE count dedicated to change monitoring
- Number of regulatory events processed annually across all jurisdictions
- Average time per impact assessment (current baseline)
- Any known backlogs or coverage gaps in non-U.S. jurisdictions

---

#### Priority 3: U.S. Personal Banking Contact Center Agent Augmentation

**Value Driver 1 — Average Handle Time (AHT) reduction:**
> `(Annual contact volume) × (Average handle time reduction, in minutes) × (Agent cost per minute)`
>
> *Benchmark range:* Industry benchmarks for AI-augmented agent assist show AHT reductions of 10–25% in comparable banking contact center deployments.

**Value Driver 2 — After-call work (ACW) reduction:**
> `(Annual contact volume) × (Average ACW reduction, in minutes) × (Agent cost per minute)`
>
> *Benchmark range:* AI-automated call summarization and CRM disposition drafting typically reduces ACW by 30–50%.

**Value Driver 3 — First-contact resolution improvement:**
> Better real-time policy guidance reduces unnecessary escalations and repeat contacts — a secondary cost and customer satisfaction driver.

**Value Driver 4 — Complaint handling quality:**
> Improved complaint classification and resolution pathway guidance reduces CFPB-reportable complaint rates — a regulatory and reputational benefit.

**Inputs needed to model:**
- Annual U.S. Personal Banking contact volume (voice + digital)
- Current AHT and ACW baselines
- Fully loaded agent cost per hour
- Current first-contact resolution rate and repeat contact rate
- CFPB complaint volume (to frame regulatory risk dimension)

---

## 5. Recommended Solution & Architecture

### Governing Architectural Principles

Five cross-cutting principles apply to both use cases below:

1. **Human-in-the-loop is non-negotiable.** AI produces structured analysis; humans make every decision. This is both a design preference and a regulatory requirement under active enforcement.
2. **Auditability over capability.** Explainability, reasoning traces, and data lineage matter more than raw model performance. Every architecture includes comprehensive logging.
3. **Perimeter-first deployment.** All designs route data through Citi's own cloud infrastructure (Google Vertex AI, Amazon Bedrock, or Azure AI — all support in-account deployment where customer and transaction data does not leave Citi's controlled perimeter). Specific model versions and pricing must be confirmed at implementation time.
4. **RAG before fine-tuning.** Both designs use retrieval-augmented generation (RAG) grounded in Citi's own documents and data. Fine-tuning is deferred unless RAG-on-frontier-LLM proves insufficient — which is unlikely for these use cases. RAG has a substantially lighter MRM burden.
5. **Incremental deployment.** Pilots precede production. Each use case includes a scoped pilot phase that generates the model validation evidence required for MRM sign-off.

---

### Priority 1: AML/KYC Alert Triage & Investigation Augmentation

**Approach: Two-Layer Architecture (ML Pre-Filter + RAG/LLM Memo Generation)**

The design intentionally separates two distinct tasks: *risk scoring* (done by a traditional ML model, which is well-understood by MRM teams) and *investigation memo drafting* (done by an LLM via RAG, which is positioned as an analytical tool, not a decision model). This separation is deliberate — it allows each layer to be validated on its own terms, reducing total MRM burden.

- **Layer 1 — ML Alert Re-Scoring:** A gradient-boosted or equivalent model re-ranks incoming alerts from the existing transaction monitoring system (Actimize, Mantas, or equivalent) using entity risk features, network behavior, and transaction patterns. This likely extends existing capabilities within the TMS rather than building from scratch.
- **Layer 2 — RAG + LLM Investigation Memo:** For each alert requiring human review, a frontier LLM generates a structured investigation memo by retrieving and synthesizing: transaction history, customer risk profile, sanctions match results, prior SAR history, and relevant AML policy/typology excerpts. The LLM drafts the analyst's starting document — it does not score risk or make a disposition recommendation.
- **Analyst Review:** The memo surfaces in an analyst workstation UI. The analyst reviews, challenges, and dispositions the alert. Every analyst action, including overrides and override rationale, is logged.
- **Audit Trail:** All LLM inputs, outputs, retrieved context, and analyst actions are written to an immutable, append-only audit log. This log is the primary evidence artifact for MRM and regulatory review.

**Why not autonomous agent-style automation?** An AI agent that autonomously queries systems and files dispositions is explicitly out of scope. Regulators will not accept autonomous action in financial crime workflows without a multi-year validation and monitoring period. Augmentation is the right posture at this stage.

**Integration Points:**
- TMS (Actimize/Mantas): API integration for alert ingestion and disposition writeback
- KYC/customer profile store: read-only API access
- OFAC/sanctions watchlist: existing API, no changes required
- Case management system: API writeback for final analyst disposition
- Analyst UI: New lightweight web application, or integration into existing case management UI if API-accessible

**Build vs. Buy:**

| Component | Recommendation | Rationale |
|---|---|---|
| Transaction monitoring system | Keep existing | Already MRM-validated; change would reset the clock |
| ML alert re-scoring | Extend existing TMS capabilities or build on top | Avoids proprietary model re-validation |
| RAG/LLM orchestration | Build on commodity framework (e.g., LangChain, LlamaIndex) + in-cloud LLM API | No off-the-shelf AML-specific RAG product meets Citi's MRM and security requirements; commodity frameworks are mature |
| Vector store (policy/typology knowledge base) | Buy managed service (cloud-native, within Citi's perimeter) | Commodity infrastructure; no differentiation in building |
| LLM inference | In-cloud managed API (Vertex AI, Bedrock, or Azure AI) | Data stays in Citi's cloud account; enterprise SLAs; no third-party training on Citi data |
| Analyst workstation UI | Build (internal or with SI partner) | Workflow UX is a meaningful adoption driver; off-the-shelf AML UIs are too rigid |
| Audit logging | Build on existing enterprise logging infrastructure | Audit trail must meet Citi's internal standards |

**Deployment & Security:**
- All LLM inference runs within Citi's own cloud account; customer and transaction data never transits to third-party training pipelines
- SAR-related data is subject to strict access controls and handled in logically isolated storage (SAR confidentiality is a statutory requirement under 31 U.S.C. § 5318(g))
- Role-based access control on analyst UI; API credentials scoped to read-only for all data sources
- Human confirmation is physically required in the architecture before any disposition writes to the case management system — the LLM output cannot autonomously file a SAR
- MRM monitoring dashboard tracks override rates, performance drift, and false positive/negative trends on a continuous basis; automated alerts trigger if override rate exceeds threshold
- SR 11-7 alignment documentation, model inventory registration, and an ongoing performance monitoring plan are required before production rollout

---

### Priority 2: Regulatory Change Impact Assessment & Controls Mapping

**Approach: LLM-Powered Regulatory Intelligence Layer with Controls Integration**

This use case is well-suited to a near-term deployment because the primary inputs are text documents (regulatory publications, internal policies) — not sensitive customer data — and the output is analytical, not decisional. The model risk classification is significantly lower than for Priority 1.

- **Regulatory Ingestion:** An automated pipeline continuously ingests regulatory publications from relevant sources (Federal Register, OCC, Federal Reserve, international equivalents), classifying each by jurisdiction, product line, and topic.
- **First-Pass Impact Assessment:** When a new rule is published, an LLM — grounded via RAG on Citi's internal policy library and controls inventory — generates a structured first-pass impact assessment: which business lines are affected, which internal controls and policies map to the new requirement, what gaps may exist versus current state, and what remediation actions are likely indicated.
- **Controls Integration:** Output is structured (JSON + human-readable summary) and written to Citi's internal controls management system, linking regulatory requirements to specific controls in the inventory. This creates machine-readable traceability that regulators can audit.
- **Compliance Officer Review:** Compliance officers review, challenge, and finalize all assessments. The AI structures the workflow and reduces research burden; judgment and accountability remain human.

**Build vs. Buy:**
Existing regulatory change management platforms (commercial RegTech vendors) can provide the ingestion and classification layer, reducing build effort for that component. The RAG layer connecting regulatory output to Citi's internal controls inventory is custom — no commercial product will have Citi's specific controls taxonomy. The recommended approach is to buy the regulatory intelligence feed and build the internal controls integration layer.

**Deployment & Security:**
- No customer PII involved; regulatory documents are public; internal policy documents are sensitive but not subject to the same regulatory constraints as transaction data
- Data residency requirements apply to internal policy content; all processing within Citi's cloud perimeter
- Audit trail on all AI-generated assessments, including retrieved source citations, is required for regulatory defensibility
- MRM classification for this use case is likely lower (analytical tool, not decision model); confirm with Citi's MRM function in discovery

---

## 6. Risks, Considerations & Discovery Questions

### Key Risks

| Risk | Mitigation |
|---|---|
| **MRM approval timeline extends past estimates** | Engage MRM in design phase, not after build; use SR 11-7-compliant documentation templates from day one; frame AI as "analytical tool" not "decision model" wherever accurate |
| **Data quality insufficient for RAG grounding** | Conduct a data quality audit before build begins; pilot on the highest-quality data segment first; treat data remediation as a prerequisite workstream, not an afterthought |
| **LLM hallucination in memo or assessment narratives** | Require all factual claims to be citation-linked to retrieved source data; flag any claim without a source citation for analyst review; prohibit the LLM from generating numbers it did not retrieve |
| **Analyst / compliance officer resistance to AI-generated output** | Co-design UX with frontline users; pilot with volunteer cohorts; measure and publish time savings versus manual baseline to build internal credibility |
| **SAR confidentiality breach via audit log exposure** | Strict access controls on audit logs; legal review of log retention and access policy; logically isolate SAR-related data and logs |
| **Regulatory skepticism about AI in compliance workflows** | Proactively brief regulators; position AI clearly as augmentation, not decision-making; include regulator-facing documentation in MRM package |
| **Change management capacity saturation** | Citi's transformation program already consumes significant organizational bandwidth; AI pilots must be scoped tightly and not require large cross-functional mobilizations to launch |
| **Controls inventory fragmentation** | If Citi's internal controls inventory is fragmented across legacy systems (consistent with the data management issues underlying the consent order), the regulatory change use case integration effort increases materially |
| **Shadow AI proliferation** | If employees adopt ungoverned AI tools while the official program progresses, data security and model risk exposure increase; the governance framework must be established early |

### Discovery Questions

**Data Quality & Readiness**
1. How far along is the data remediation work required under the consent orders? Are training- or retrieval-ready datasets available in the AML and compliance functions, or is data still fragmented across legacy systems?
2. What is the current state of data lineage documentation for the transaction monitoring and KYC systems? Can the source of any data field be traced end-to-end?
3. How mature is Citi's internal controls inventory? Is it maintained in a structured, queryable system, or is it primarily document- and spreadsheet-based?

**AI Governance & Model Risk**
4. What is the typical MRM review and validation timeline for a new model in a regulated domain (e.g., financial crime compliance)? Are there expedited pathways for lower-risk analytical tools?
5. Is there a formal AI ethics and fairness review process? Does it apply to analytical tools as well as decision models?
6. What documentation format does Citi's MRM function require? Is there an existing SR 11-7-aligned template in use?

**Operational Pain Points**
7. In AML operations, what is the current alert volume, confirmed false positive rate, and average analyst time per alert review? What does the current analyst workflow look like step by step?
8. In regulatory affairs, how many material regulatory events are processed annually? What is the current turnaround time for a standard impact assessment? Where are the worst backlogs?
9. In the U.S. Personal Banking contact center, what are the current AHT, ACW, and first-contact resolution baselines? What are the top five driver categories for contacts?

**Technology & Architecture**
10. Given the Google Cloud strategic agreement, where does Citi stand on Vertex AI adoption for production workloads? Are there existing approved patterns for LLM deployment within the enterprise security perimeter?
11. What is the current API accessibility of the transaction monitoring system (Actimize/Mantas or equivalent)? Can alert data be read and disposition results written back via API?
12. How is the balance between centralized AI governance and business unit procurement autonomy managed? Who has authority to approve a new AI deployment in the compliance function?

**Strategic & Organizational**
13. What is the risk team's current explicit appetite for deploying AI in regulated processes (financial crime, credit, compliance)? Are there documented guardrails or prohibitions that would constrain the use cases described here?
14. Who is the executive sponsor for AI use cases in the compliance and U.S. Personal Banking functions? Is there an established AI governance council or steering committee?
15. With the transformation program already consuming significant organizational bandwidth, what is the realistic capacity for absorbing a new AI implementation initiative? What would need to deprioritize to make room?

---

## 7. Suggested Next Steps / Roadmap

### Phase 0: Discovery & Foundation (Weeks 1–6)
*Before committing to any build, validate the assumptions this brief is built on.*

- Conduct structured discovery sessions using the questions in Section 6 with stakeholders across AML operations, regulatory affairs, U.S. Personal Banking, technology (MRM function, cloud/data infrastructure), and the AI governance office
- Perform a targeted data quality assessment for the Priority 1 and 2 use cases: audit AML alert data accessibility and lineage; assess controls inventory structure
- Confirm the MRM approval pathway, timeline, and documentation requirements with Citi's model risk function — this is the single most important input to scoping the build
- Map Citi's existing Google Cloud/Vertex AI production patterns to determine the fastest compliant deployment path for LLM-based use cases
- Produce a refined business case with client-validated inputs replacing the benchmark assumptions in Section 4

**Gate:** Discovery outputs confirm data quality and MRM pathway assumptions. If either is materially worse than assumed, revise scope and sequencing before proceeding.

---

### Phase 1: Governed Pilots (Months 2–7)
*Launch two parallel pilots, scoped tightly to minimize change management overhead and generate MRM-quality evidence.*

**Pilot A — Regulatory Change Impact Assessment (Priority 2):**
- Scope: U.S. regulatory scope only (OCC, Federal Reserve, CFPB publications); selected business lines
- Build the RAG pipeline on Citi's policy library and U.S. controls inventory; integrate with one regulatory publication feed
- Deploy to a cohort of 5–10 regulatory analysts; measure turnaround time vs. manual baseline
- Rationale for starting here: No customer data; lowest MRM burden; fastest path to a visible win that can be demonstrated to regulators; generates the AI governance muscle Citi needs for Phase 1B

**Pilot B — AML Alert Triage Augmentation (Priority 1):**
- Scope: Single alert type (e.g., structuring alerts) in one geography; volunteer analyst cohort
- Build the RAG orchestration layer and analyst workstation UI; integrate with TMS and KYC profile store in read-only mode
- Engage MRM from day one with SR 11-7 documentation; run champion/challenger against analyst-only baseline
- Rationale for parallel track: The longer MRM validation timeline means starting now is necessary to achieve production readiness within the overall roadmap

**Gate:** Both pilots produce measurable efficiency improvement vs. baseline and pass MRM review stage gate.

---

### Phase 2: Production Rollout & Contact Center Launch (Months 6–12)
*Scale the pilots that passed the gate; launch the third priority.*

- **AML/KYC Production Rollout:** Expand from pilot cohort to full AML operations team; extend alert type coverage; add KYC document intelligence workflow; implement MRM monitoring dashboard and ongoing performance reporting
- **Regulatory Change Production Rollout:** Expand to international regulatory scope; integrate output into Citi's controls management system for machine-readable traceability; brief OCC/Fed on the capability as part of consent order progress reporting
- **Contact Center Agent Augmentation Pilot (Priority 3):** Launch agent assist tool with a volunteer cohort in U.S. Personal Banking; build knowledge base on product policies and procedures (treat this as a data quality workstream); measure AHT, ACW, and first-contact resolution vs. baseline

**Gate:** AML and regulatory change use cases demonstrate production stability and MRM compliance; contact center pilot produces measurable efficiency gains.

---

### Phase 3: Expand & Compound (Months 12–24)
*Use the governance infrastructure, data foundations, and organizational trust built in Phases 1–2 to unlock the remaining use cases.*

- **Contact Center Full Rollout:** Scale agent augmentation across U.S. Personal Banking contact centers; add complaint classification and CFPB-reportable flagging capability
- **CitiDirect Document Intelligence (Priority 4):** Layer AI document extraction onto the CitiDirect modernization program already in flight; leverage the clean data foundation built in earlier phases
- **Credit Memo Augmentation (Priority 5) & Internal Audit (Priority 6):** Launch in sequence, applying the MRM documentation and deployment patterns established in Phases 1–2
- **Enterprise AI Governance Maturation:** Formalize the AI governance council, model inventory, and ongoing monitoring processes built during the pilot phases into a standing enterprise capability; establish reusable RAG infrastructure and deployment patterns that reduce time-to-value for future use cases

---

*This brief is a working document. All value estimates are driver-based with labeled assumptions and must be stress-tested against client-validated data in Phase 0 discovery. Model versions, cloud pricing, and vendor contracts should be confirmed at implementation time.*