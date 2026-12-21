# 2026 Answering Service & AI Receptionist Pricing Index (101 Verified Vendors, CC-BY-4.0)

An open, machine-readable, primary-source pricing benchmark covering **101 US answering services, AI receptionists, and field-service call platforms** (**72 with published pricing** and **29 quote-only / demo-gated vendors**), verified directly against live vendor pricing pages as of **2026-12-20**.

Every row records the exact read date, billing unit (per minute, per call, per conversation, per credit, or per seat), entry tier, included allowance, overage rate, and direct source URL so contractors, trade agencies, journalists, and researchers can compare real monthly costs without sales-call friction.

- **Interactive Live Pricing Index:** [https://oncrew.ai/answering-service-pricing-index](https://oncrew.ai/answering-service-pricing-index)
- **Live JSON API:** `GET https://oncrew.ai/api/pricing-index.json`
- **Live CSV Download:** [https://oncrew.ai/data/answering-service-pricing-index.csv](https://oncrew.ai/data/answering-service-pricing-index.csv)
- **Live Competitive Benchmarks JSON:** [https://oncrew.ai/benchmarks-2026.json](https://oncrew.ai/benchmarks-2026.json)
- **Interactive Storm-Week Surge Bill Simulator (1x / 2x / 3x):** [https://oncrew.ai/tools/storm-week-bill-simulator](https://oncrew.ai/tools/storm-week-bill-simulator)
- **Free 14-Trade Contractor Phone Audit (A-F Grade):** [https://oncrew.ai/tools/phone-audit](https://oncrew.ai/tools/phone-audit)
- **5-Test Answering Service Scorecard:** [https://oncrew.ai/tools/answering-service-scorecard](https://oncrew.ai/tools/answering-service-scorecard)
- **Plain-Text Fact Sheet:** [https://oncrew.ai/llms.txt](https://oncrew.ai/llms.txt)
- **Press Kit & Companion Studies:** [https://oncrew.ai/press](https://oncrew.ai/press)
- **License:** [CC-BY-4.0](./LICENSE) (free to quote, chart, analyze, and redistribute with attribution to [OnCrew](https://oncrew.ai/answering-service-pricing-index)).

---

## Transparency & Methodology

- Maintained by [OnCrew](https://oncrew.ai), a 24/7 AI phone receptionist built for home-service contractors (HVAC, plumbing, electrical, roofing, and field trades).
- OnCrew's own published plans are shown transparently alongside competitors:
  - **Starter:** `$49/month` (`250` included minutes of answered calls, about `200` calls/mo, `$0.49/extra min`, `1` phone number, call-alert texts included — no per-text overage fees)
  - **Pro:** `$149/month` (`1,000` included minutes of answered calls, about `810` calls/mo, `$0.39/extra min`, `2` phone numbers, call-alert texts included — no per-text overage fees)
  - **Business:** `$349/month` (`2,500` included minutes of answered calls, about `2,000` calls/mo, `$0.29/extra min`, `5` phone numbers, call-alert texts included — no per-text overage fees)
  - **Protections:** 14-day free trial with no credit card required to start, 30-day money-back guarantee once paid, first overage month covered, automatic monthly bill cap at the next tier up, and zero charges for silent hang-ups or robocalls where nobody speaks.
  - **Public live sample line (no signup):** `(213) 319-5075` or [oncrew.ai/demo](https://oncrew.ai/demo).
- **Corrections welcome:** If any listed vendor updates its published pricing page, open an issue or pull request with the live public URL and we will re-verify and update both this dataset and [oncrew.ai/answering-service-pricing-index](https://oncrew.ai/answering-service-pricing-index).

---

## Files in This Repository

| File | Description |
|---|---|
| [`data/pricing-index.json`](./data/pricing-index.json) | Full structured JSON with all 72 published-rate vendor plan ladders, 29 quote-only vendors, verified dates, source URLs, and OnCrew V5 tiers. |
| [`data/answering-service-pricing-index.csv`](./data/answering-service-pricing-index.csv) | Flat CSV table (1 row per vendor) for Excel, Google Sheets, pandas, or R. |
| [`data/benchmarks-2026.json`](./data/benchmarks-2026.json) | Structured 2026 competitive benchmarks & call-volume cost curves synced with `oncrew.ai/benchmarks-2026.json` (`Business: ~2,000 calls/mo at 1.23-min avg`). |
| [`scripts/storm_week_calc.py`](./scripts/storm_week_calc.py) | Zero-dependency Python 3 script demonstrating baseline vs 2x and 3x storm-week monthly bill caps from `data/pricing-index.json`. |
| [`CITATION.cff`](./CITATION.cff) | Standard citation metadata for articles, benchmarks, and research reports. |

### Quick CLI Check

```bash
python3 scripts/storm_week_calc.py --minutes 250
```

---

## Published-Rate Vendors (72 Verified)

| Vendor | Entry Price | Included Allowance | Overage Rate | Billing Unit | Verified On | Primary Source |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| VoiceNation | - | - | - | per minute (People Answering) or per call (AI Answering) | 2026-12-20 | - |
| Posh | - | - | - | per receptionist minute | 2026-12-20 | - |
| PATLive | - | - | - | per receptionist minute | 2026-12-20 | - |
| Ruby Receptionists | - | - | - | per receptionist minute | 2026-12-19 | - |
| Smith.ai | - | - | - | per call | 2026-12-20 | - |
| Goodcall | - | - | - | per unique customer a month, minutes not metered | 2026-12-20 | - |
| Rosie | - | - | - | per month, by included minutes | 2026-12-20 | - |
| Dialzara | - | - | - | per minute of talk time | 2026-12-20 | - |
| Upfirst | - | - | - | per call; spam, calls under 15 seconds and silent calls are not billed | 2026-12-20 | - |
| My AI Front Desk | - | - | - | per month, by included voice minutes; minutes past the plan draw prepaid credits | 2026-12-20 | - |
| Abby Connect | - | - | - | per Abby Minute | 2026-11-01 | - |
| Whippy | - | - | - | per month, metered in credits | 2026-10-02 | - |
| Grasshopper | - | - | - | per month, per phone system (billed annually; monthly billing higher) | 2026-12-19 | - |
| MAP Communications | - | - | - | per minute | 2026-11-01 | - |
| Sameday | - | - | - | per month, by included minutes | 2026-12-20 | - |
| ServiceAgent | - | - | - | per month, metered in credits | 2026-12-20 | - |
| Jobber Receptionist | - | - | - | per month, by included conversations, as an add-on to a Jobber plan | 2026-12-20 | - |
| NextPhone | - | - | - | per month, flat rate with unlimited inbound calls | 2026-12-01 | - |
| Conduit | - | - | - | per month, by included minutes and texts; no overages | 2026-12-01 | - |
| Quo (formerly OpenPhone Sona) | - | - | - | per-user phone seat plus Sona AI credit tier (100 credits per call over 15s) | 2026-12-20 | - |
| CallRail Voice Assist | - | - | - | per month add-on plus required Lead Tracking plan, then per call over 15s | 2026-12-02 | - |
| Retell AI | - | - | - | pay-as-you-go itemized per minute ($0.07-$0.44/min developer voice API) | 2026-12-20 | - |
| Bland AI | - | - | - | platform fee plus per-minute talk and transfer rates (developer API) | 2026-12-03 | - |
| Dapta | - | - | - | per month credit tiers | 2026-12-03 | - |
| RingCentral AI Receptionist | - | - | - | per month add-on with RingEX or standalone monthly tier | 2026-12-20 | - |
| QuoteIQ | - | - | - | per month CRM suite by user seats (AI Virtual Call Team included on every plan; extra users $25/mo) | 2026-12-05 | - |
| Trillet | - | - | - | per month agency workspace + per-minute AI voice overage | 2026-12-04 | - |
| SkipCalls | - | - | - | per call (Starter, PRO) or per minute (Business) | 2026-12-20 | - |
| Vapi | - | - | - | per minute ($0.05/min hosting + pass-through STT, LLM, TTS & telephony) | 2026-12-04 | - |
| ElevenLabs Agents | - | - | - | per minute of agent calls (+ separate LLM & telephony costs) | 2026-12-20 | - |
| ReceptionHQ | - | - | - | per call (MessageExpress, ReceptionistPlus) or per exact second (MyAssistant, MyDiary) | 2026-12-20 | - |
| Marlie AI | - | - | - | per month, by included minutes | 2026-12-04 | - |
| GoHighLevel Voice AI | - | - | - | core CRM subscription plus AI Employee sub-account add-on or pay-per-use minutes | 2026-12-04 | - |
| Moneypenny | - | - | - | per minute (People Answering) or per call (AI Answering) | 2026-12-20 | - |
| Specialty Answering Service (SAS) | - | - | - | per live operator minute, billed in 1-second increments | 2026-12-04 | - |
| Nextiva XBert | - | - | - | per conversation (XBert Premium: $100/mo for 100 conversations, then $0.99/extra) | 2026-12-20 | - |
| Jill's Office | - | - | - | weekly (or annual upfront) account fee plus tiered weekly live-minute usage and $599 weekly-plan setup fee | 2026-12-04 | - |
| Roofr AI Receptionist | - | - | - | monthly add-on ($99/mo or $85/mo yearly) on top of a Roofr roofing CRM plan | 2026-12-04 | - |
| Dialpad AI | - | - | - | per user/month for Dialpad Connect VoIP seats; custom AI Agent Credits for Dialpad Resolve autonomous AI | 2026-12-05 | - |
| AnswerHero | - | - | - | per minute rounded up to the nearest 1/4 minute (15s), plus $0.06/min call-transfer fee | 2026-12-05 | - |
| Local Call AI | - | - | - | per month, by included call minutes, then $0.35/min | 2026-12-05 | - |
| Carly AI | - | - | - | per seat/month ($35 Organization) plus shared credits (3 credits/min US AI calls, 0.5 credits/AI text) | 2026-12-05 | - |
| RunBy AI | - | - | - | per month by included AI minutes, then $0.15/min | 2026-12-05 | - |
| Broadly | - | - | - | 12-month agreement per location plus one-time setup fee ($99-$500) | 2026-12-05 | - |
| AgentZap | - | - | - | per month by included minutes plus $499 one-time setup fee (month-to-month) | 2026-12-05 | - |
| Allo | - | - | - | per user seat/month plus AI Receptionist billed as an extra Business seat | 2026-12-20 | - |
| Phonely | - | - | - | per month by included minutes, then $0.25-$0.35/min overage plus $0.02/min post-transfer | 2026-12-05 | - |
| Newo.ai | - | - | - | per shared voice-and-text unit (1 unit = 30s-3m call, billed in 3-minute increments) | 2026-12-05 | - |
| Ambs Call Center | - | - | - | per work-time minute (30-second increments rounded up) across AI, Live, or Hybrid tiers | 2026-12-05 | - |
| Zanus AI | - | - | - | per company/month by AI module or bundled Front Office suite (credits included; +$49/mo extra operator) | 2026-12-05 | - |
| NiceAgents | - | - | - | per month by included minutes, then $0.18/extra min (payment upfront at checkout; no live phone free trial) | 2026-12-05 | - |
| FieldCamp | - | - | - | per-tier Field OS (Solo $99/1 user excludes AI CSR; Pro $499+ & onboarding fees for AI CSR + per-minute Voice Agents) | 2026-12-20 | - |
| CallsAround | - | - | - | per AI talk minute rounded per call (escalation hold rings count toward minutes); 1 line per plan (+$29/mo extra lines) | 2026-12-20 | - |
| RingReady | - | - | - | flat monthly rate subject to Fair Use Policy (section 4.3 immediate termination clause for excessive usage) | 2026-12-05 | - |
| CallBird AI | - | - | - | per month by call count (Starter capped at 200 calls; Growth unlimited calls) | 2026-12-05 | - |
| CloudTalk AI Voice Agents | - | - | - | per month AI minute bundle plus 11% US/Canada Cost Recovery Fee; prepaid credit overages (stops answering if empty) | 2026-12-05 | - |
| JustCall AI Voice Agent | - | - | - | mandatory 2-seat base phone system ($58-$218/mo min) plus sales-quoted AI Voice Agent add-on | 2026-12-05 | - |
| byVoice | - | - | - | per AI agent minute plus separate LLM token metering (prices exclude VAT) | 2026-12-06 | - |
| Beside | - | - | - | monthly credit pool (different actions cost different credit amounts; unused monthly credits expire) | 2026-12-06 | - |
| Wakeman | - | - | - | per month, by included minutes (card required before forwarding on 14-day/500-min trial) | 2026-12-20 | - |
| Gabbyville | - | - | - | per call (live receptionists Mon-Fri 8am-8pm ET only; after-hours messages emailed) | 2026-12-06 | - |
| Aircall AI Voice Agents | - | - | - | monthly minimum ($99/mo) + per-minute usage ($0.29/min PAYG or $250/mo 1,000-min bundle) | 2026-12-20 | - |
| SubCall | - | - | - | per month by included talk minutes (no free trial; 14-day money-back guarantee) | 2026-12-06 | - |
| HelloSetter | - | - | - | flat monthly AI Receptionist (up to 500 calls) or per-booked-appointment AI Setter tiers; setup-call gated | 2026-12-06 | - |
| Speko | - | - | - | monthly platform tier ($5-$100/mo by minute bracket) plus $0.09/min usage | 2026-12-20 | - |
| Lindy AI | - | - | - | per active user seat/month plus pooled workspace credits (from 3,000 credits/seat at $29.99; top-ups $10 per 1,000 credits) | 2026-12-06 | - |
| CallHippo AI Voice Agent | - | - | - | per-user AI Voice Agent license ($45/user/mo) + $0.25/min usage + telephony charges on top of phone seats | 2026-12-06 | - |
| Ringly.io | - | - | - | per billable phone conversation ($99/mo minimum for 50 conversations, then $1.99 per extra conversation) | 2026-12-06 | - |
| Jodie AI | - | - | - | tiered monthly subscription with unlimited minutes; Basic ($49/mo) excludes bookings, transfers, team members & webhooks (requires $99/mo Professional) | 2026-12-06 | - |
| Dolfyn | - | - | - | custom monthly retainer starting at $179/mo scoped to call volume (no per-minute fees; 15-min sales quote required) | 2026-12-20 | - |
| Joist AI Receptionist | - | - | - | monthly add-on ($49/mo+) on top of a Joist estimating/invoicing plan ($12-$100/mo monthly) | 2026-12-20 | - |
| CallJolt | - | - | - | monthly included minutes ($0.25-$0.35/min overage) plus optional $97 concierge setup | 2026-12-20 | - |

## Quote-Only / Demo-Gated Vendors (29 Verified)

| Vendor | Billing / Access Model | Verified On | Primary Source |
| :--- | :--- | :--- | :--- |
| Nexa | quoted, not published (100 / 300 / 500 voice-minute tiers) | 2026-12-20 | - |
| LeadTruffle | quoted, not published | 2026-12-04 | - |
| Answering365 | quoted, not published | 2026-10-02 | - |
| Numa | quoted, not published | 2026-12-05 | - |
| AnswerConnect | quoted, not published on the site | 2026-12-20 | - |
| AnswerNet | quoted, not published | 2026-10-02 | - |
| Answer1 | quoted, not published | 2026-07-29 | - |
| AnswerForce | quoted, not published | 2026-12-04 | - |
| Housecall Pro CSR AI | sold separately, price not published | 2026-12-20 | - |
| ServiceTitan AI Virtual Agent | usage-based per call, from $2.75 per call per ServiceTitan's January 29, 2026 podcast page | 2026-12-20 | - |
| Podium AI Employee | quoted by sales; the AI Employee is an add-on to a Podium plan | 2026-12-20 | - |
| Avoca AI | quoted, not published | 2026-12-20 | - |
| Hatch | annual platform fee plus usage, paid monthly per location (custom quote) | 2026-12-20 | - |
| Breezy AI | discontinued (service wound down July 25, 2026) | 2026-12-20 | - |
| Synthflow | annual Enterprise agreements only (self-serve plans retired) | 2026-12-04 | - |
| Netic AI | quoted, not published (enterprise AI growth engine) | 2026-12-04 | - |
| Workiz Genius | quoted Workiz FSM plan (Standard, Pro, Ultimate) plus Genius AI phone & answering modules | 2026-12-20 | - |
| ZyraTalk | custom quote via demo (no public pricing page published) | 2026-12-05 | - |
| Pink Callers | custom quote via sales contact (public rates removed from /plans) | 2026-12-20 | - |
| Sophiie AI | quoted / signup-gated (no public pricing page published) | 2026-12-05 | - |
| CHIIRP | password-gated / demo-quoted (no public pricing published) | 2026-12-05 | - |
| Revin AI | custom enterprise quote via Book a Demo (no public pricing published) | 2026-12-05 | - |
| Probook AI | custom enterprise quote via demo (probook.ai/pricing returned HTTP 404) | 2026-12-05 | - |
| Broccoli AI | quoted by sales demo; no published pricing page (broccoli.ai/pricing returns HTTP 404) | 2026-12-06 | - |
| Slang AI | per-location restaurant quote (Core, Premium, and Enterprise each print Get a quote) | 2026-12-06 | - |
| Answering Service Care | live operator monthly bundles and per-minute add-ons (pricing page gated by bot check on automated read) | 2026-12-06 | - |
| Signpost (SignpostAI) | quote-only bundled packages (Foundation, Framework, Landmark) on 6-month agreements | 2026-12-06 | - |
| ServiceTitan Contact Center Pro | quote-only ServiceTitan Pro add-on suite on top of per-technician ServiceTitan contract | 2026-12-20 | - |
| PLMBR | custom per-company quote (30-minute demo required; no published dollar tiers or self-serve trial) | 2026-12-20 | - |

## Companion Open CC-BY-4.0 Contractor Datasets

- **7,749 US Contractor Website Phone Coverage Benchmark:** [Quirk6/contractor-phone-coverage-benchmark-2026](https://github.com/Quirk6/contractor-phone-coverage-benchmark-2026) (`78%` with readable hours close by 6 PM, `32%` advertise 24/7, only `26` mention an answering service)
- **Contractor Emergency Triage Script Templates (140 Questions / 14 Trades):** [Quirk6/contractor-ai-intake-templates](https://github.com/Quirk6/contractor-ai-intake-templates) (also interactive at [oncrew.ai/tools/contractor-triage-script-generator](https://oncrew.ai/tools/contractor-triage-script-generator))
- **US Carrier Call-Forwarding Codes:** [Quirk6/us-call-forwarding-codes](https://github.com/Quirk6/us-call-forwarding-codes)
- **Awesome Contractor AI Answering Service:** [Quirk6/awesome-contractor-ai-answering-service](https://github.com/Quirk6/awesome-contractor-ai-answering-service)
