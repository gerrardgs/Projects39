---
name: physical-manufacturing-and-production-ops
description: "Manages physical product manufacturing (EVT/DVT/PVT to mass production), DFM/DFA, costed BOMs, supplier qualification, Golden Sample and AQL quality control, packaging/fulfillment ops, and live event or broadcast show production (Run of Show, AV redundancy, venue safety). Use for manufacturing, supply chain, physical goods, and live event production."
---

# Physical Manufacturing, Supply Chain, and Live Event Production

Applies industrial engineering, factory quality assurance, and live-production stagecraft so physical goods and real-world events ship on budget, on schedule, and without safety or quality disasters. Pair with rules [`04-security-privacy-and-safety`](../../rules/04-security-privacy-and-safety.md) and [`14-production-pipelines-and-delivery`](../../rules/14-production-pipelines-and-delivery.md).

## 1. Physical Product Ramp: Prototype -> `EVT` -> `DVT` -> `PVT` -> Mass Production (`MP`)

Never jump directly from a working desk prototype to a 5,000-unit factory purchase order:

| Stage | Primary Question | Required Exit Gate |
| :--- | :--- | :--- |
| **EVT (Engineering Validation)** | Does the core physics/circuit/mechanism meet functional specs? | Bench budgets verified (power, thermal, load), worst-case schematic/CAD bugs identified |
| **DVT (Design Validation)** | Does production-tooled hardware survive environmental, drop, regulatory, and cosmetic limits? | Tooling/enclosure fit verified, EMC/safety pre-compliance (`FCC/CE/UL/RoHS` scope mapped), freeze design & BOM |
| **PVT (Production Validation)** | Can the real factory line assemble, test, and pack units repeatedly at target cycle time and yield? | Assembly SOP traveler + end-of-line test jig validated on pilot run (`50–200` units), signed **Golden Sample** locked |
| **MP (Mass Production)** | Is ongoing yield, incoming QC, and field defect rate holding steady? | Pre-shipment **AQL inspection** passed before final balance wire/shipment release |

## 2. Costed BOM, DFM/DFA & Supplier Guardrails

- **DFM / DFA Simplification**: Minimize unique screw/fastener types, make connectors keyed/poka-yoke (impossible to plug backward), design self-locating snap/boss features, and keep manual solder/glue steps minimal.
- **Landed Unit Cost Model**: `EXW Factory Cost (BOM + Assembly + Yield Scrap + Test + Packaging) + Freight/Insurance + Customs Duty/Tariffs + 3PL Fulfillment + Warranty Return Reserve`. Verify gross margin survives landed cost, not bare component cost!
- **Lot inspection.** Define critical, major and minor defects and the disposition of any safety issue. Document lot size, inspection level, applicable [sampling plan](https://www.iso.org/standard/2859-1), sample size, AQL and acceptance and rejection counts. An acceptance count of zero rejects a sample containing a defect in that class. Sampling still leaves a risk of missed defects. Use required engineering safeguards and safety verification separately.

## 3. Live Event, Stage, Retail & Broadcast Production Runbook

When producing conferences, concerts, product launches, film shoots, pop-up stores, or live streams:
1. **Master Run of Show (`RoS`)**: Minute-by-minute table (`Local Time | T-Minus | Duration | Segment | Stage/Talent Action | Audio Cue | Video/Lighting Cue | Single Cue Caller`).
2. **Single-Point-of-Failure Elimination**: Identify backup paths for **Power** (UPS/generator circuit separation), **Audio** (wired handheld backup mic next to wireless), **Presentation/Playback** (primary + hot-spare machine + offline local fonts/videos—never rely on venue Wi-Fi for live playback!), and **Internet** (bonded cellular failover alongside venue Ethernet).
3. **Load-In, Crowd & Safety Check**: Verify cable ramps/gaffer tape on walkways, rigging load ratings, fire exits unobstructed, weather/heat contingency trigger thresholds, emergency medical contact, and clear strike/load-out inventory checklist.

- **Practitioner Traps & Fixes (`Cases 17, 37 & 40`)**: Bare BOM quotes miss landed scrap, duty, freight, and warranty costs, verbal shop changes bleed margin, and venue Wi-Fi collapses under crowd load—lock landed cost + signed Golden Sample `AQL`, written Change Orders, and 100% offline live-show playback (`#61` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md)).

## 4. Verification Checklist

- [ ] Landed unit economics include yield scrap, packaging, freight, duties, and warranty reserve
- [ ] `EVT -> DVT -> PVT` exit criteria, Golden Sample specs, and Critical/Major/Minor AQL defect tables defined
- [ ] Live production schedules include load-in/tech-rehearsal buffers, offline media backups, and life-safety checks
