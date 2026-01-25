# HaloTrack: Zero-Wearable OR Hand Hygiene Monitor  
**Origin Weekend IMPACT – Prompt B**

---

## Slide 1: Problem & Customer

### Prompt：
**How can we monitor Operating Room (OR) hand hygiene adherence in an automated and accurate fashion?**

### Problem Statement  
- ~2 million patients acquire healthcare-associated infections annually
- Hand hygiene is a **regulatory quality metric** in surgical services
- Current monitoring is **labor-intensive, biased, and incomplete**

### Who experiences this problem?
- Hospitals & ambulatory surgery centers (regulatory accountability)
- Infection Control teams (data collection & reporting burden)
- Surgeons & OR staff (outcomes tied to SSI rates)

### Why is it painful / important?
- Poor compliance → SSIs → patient harm + cost + liability
- Hospitals must **report compliance data** to regulators
- No reliable way to measure compliance **per surgical case**

### Target Customer Segments
- Medium-to-large hospitals with multiple operating rooms  
- Healthcare systems responsible for regulatory reporting and infection control

---

## Slide 2: Customer Insights

### Research & Inputs
- Prompt B domain brief (OR workflow, constraints, regulations) 
- Review of existing systems: BioVigil, SwipeSense, Ecolab, Medline
- Analysis of hand hygiene audit workflows

### Key Learnings
- OR staff **enter/exit many times per case** → hard to track  
- Observers miss events & influence behavior (Hawthorne Effect) 
- Badges and wearables are **costly, intrusive, and often noncompliant**  
- Hospitals need:
  - Provider-type identification  
  - Case-level compliance data  
  - Low-cost, HIPAA-compliant solutions

### Market & Competitors
- Market: Hospitals and ambulatory surgery centers with regulated OR environments  
- Competitors include:
  - Manual observation (gold standard but broken)
  - Badge/sensor systems (costly & intrusive)
- Gap: automated, accurate, low-friction OR-specific solution

---

## Slide 3: Solution Concept / MVP

### Solution: **HaloTrack** 
A **zero-wearable, computer-vision-based** hand hygiene monitoring system designed specifically for OR environments.

### How the Solution Addresses the Problem
- Uses **mandatory disposable surgical caps** as temporary identity markers
- Printed geometric patterns replace electronic badges
- Overhead cameras track entry → scrubbing → OR entry

### MVP Workflow
1. Staff binds their ID to a patterned surgical cap at the start of a shift  
2. Overhead cameras detect cap patterns as staff move  
3. AI validates the required sequence: Entry → Scrubbing → OR Entry  
4. Computer vision verifies actual scrubbing motion and duration  
5. Real-time alerts flag noncompliance events

### Prototype / Demo Type
- The backend manage platform(streamlit)
---

## Slide 4: Value Proposition & Differentiation

### Why This Solution Matters
- Improves hand hygiene compliance **without changing clinical behavior**  
- Enables **case-level accountability** for infection prevention  
- Reduces manual audit workload and reporting costs

### Differentiation from Alternatives

| Dimension | Existing Solutions | HaloTrack |
|--------|-------------------|-----------|
| Wearables | Required | None |
| Privacy | Medium risk | No facial data |
| Accuracy | Presence-based | Behavior-based |
| OR workflow fit | Poor | Designed for OR reality |
| Case-level tracking | Limited or manual | Native |

### Core Value Proposition
HaloTrack aligns with **clinical reality + regulatory needs** without adding friction or cost

---

## Slide 5: Business Model Hypothesis

### Who Pays?
- Hospitals / healthcare systems  
- Infection Control & Quality departments

### Why Do They Pay?
- Reduce SSI-related costs
- Meet regulatory reporting requirements
- Replace labor-intensive audits
- Avoid staff resistance to wearables

### How Much Might They Pay?
- Subscription pricing per Operating Room  
- Monthly or annual contracts based on scale

### Possible Business Models
- **B2B SaaS subscription** (core platform & analytics)
- Licensing pattern designs to surgical cap suppliers
- Enterprise add-ons (EMR integration, reporting)

---

## Slide 6: Next Steps

### What Would We Test with More Time?
- Pattern recognition accuracy under OR lighting
- False positive and false negative rates  
- Staff adoption and behavioral response  
- Real-time feedback impact on compliance

### Key Assumptions & Uncertainties
- Hospitals accept cap-based identity binding  
- Existing camera infrastructure is sufficient  
- Compliance improvement correlates with SSI reduction

### Immediate Next Step
- Pilot in a real OR setting
- Compare HaloTrack data vs manual observation