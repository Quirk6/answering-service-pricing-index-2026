# 2026 Answering Service & AI Receptionist Pricing Index (97 Verified Vendors, CC-BY-4.0)

An open, machine-readable, primary-source pricing benchmark covering **97 US answering services, AI receptionists, and field-service call platforms** (**70 with published pricing** and **27 quote-only / demo-gated vendors**), verified directly against live vendor pricing pages as of **2026-12-06**.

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
| [`data/pricing-index.json`](./data/pricing-index.json) | Full structured JSON with all 70 published-rate vendor plan ladders, 27 quote-only vendors, verified dates, source URLs, and OnCrew V5 tiers. |
| [`data/answering-service-pricing-index.csv`](./data/answering-service-pricing-index.csv) | Flat CSV table (1 row per vendor) for Excel, Google Sheets, pandas, or R. |
| [`data/benchmarks-2026.json`](./data/benchmarks-2026.json) | Structured 2026 competitive benchmarks & call-volume cost curves synced with `oncrew.ai/benchmarks-2026.json` (`Business: ~2,000 calls/mo at 1.23-min avg`). |
| [`scripts/storm_week_calc.py`](./scripts/storm_week_calc.py) | Zero-dependency Python 3 script demonstrating baseline vs 2x and 3x storm-week monthly bill caps from `data/pricing-index.json`. |
| [`CITATION.cff`](./CITATION.cff) | Standard citation metadata for articles, benchmarks, and research reports. |

### Quick CLI Check

```bash
python3 scripts/storm_week_calc.py --minutes 250
```

---

## Published-Rate Vendors (70 Verified)

| Vendor | Entry Price | Included Allowance | Overage Rate | Billing Unit | Verified On | Primary Source |
|---|---|---|---|---|---|---|
| Abby Connect | $164/mo | 50 Abby Minutes | - | per Abby Minute | 2026-11-01 | [abby.com/pricing](https://www.abby.com/pricing/) |
| AgentZap | $109/mo | 150 minutes + $499 one-time training & setup fee ($299 annual) | $0.85/min | per month by included minutes plus $499 one-time setup fee (month-to-month) | 2026-12-05 | [agentzap.ai/pricing](https://agentzap.ai/pricing) |
| Aircall AI Voice Agents | $99/mo minimum | $99/mo minimum spend | $0.29/min pay as you go | monthly minimum ($99/mo) + per-minute usage ($0.29/min PAYG or $250/mo 1,000-min bundle) | 2026-12-06 | [aircall.io/pricing](https://aircall.io/pricing/) |
| Allo | $45/seat/mo | 1 business number/seat, unlimited national calls, AI summaries & transcripts ($32/mo annual) | AI Receptionist add-on +$45/mo monthly ($32/mo annual) | per user seat/month plus AI Receptionist billed as an extra Business seat | 2026-12-05 | [withallo.com/pricing](https://www.withallo.com/pricing) |
| Ambs Call Center | $19/mo | 0 included minutes (pay-per-minute AI) | $0.79/min | per work-time minute (30-second increments rounded up) across AI, Live, or Hybrid tiers | 2026-12-05 | [ambscallcenter.com/answering-service-pricing](https://www.ambscallcenter.com/answering-service-pricing) |
| AnswerHero | $39/mo | 10 live bilingual minutes | $1.99 per add. minute | per minute rounded up to the nearest 1/4 minute (15s), plus $0.06/min call-transfer fee | 2026-12-05 | [answerhero.com/pricing-plans](https://answerhero.com/pricing-plans/) |
| Beside | $99/mo | 5,000 credits/month (unused monthly credits do not roll over) | $25 per 1,000 extra credits ($125 / 5,000; $250 / 10,000) | monthly credit pool (different actions cost different credit amounts; unused monthly credits expire) | 2026-12-06 | [beside.com/pricing](https://www.beside.com/pricing) |
| Bland AI | $0/mo platform fee | 100 calls/day, 10 concurrent calls, 2 free credits | $0.14/min talk ($0.05/min transfer) | platform fee plus per-minute talk and transfer rates (developer API) | 2026-12-03 | [bland.ai/pricing](https://www.bland.ai/pricing) |
| Broadly | $0/mo | Online visibility audit & Business App (no AI voice receptionist) | - | 12-month agreement per location plus one-time setup fee ($99-$500) | 2026-12-05 | [broadly.com/pricing-ai-workforce](https://broadly.com/pricing-ai-workforce) |
| byVoice | $29/mo | 150 AI minutes, 360K LLM tokens, 10 simultaneous calls (excl. VAT) | $0.18/min + $1.17/1M in & $1.55/1M out LLM tokens | per AI agent minute plus separate LLM token metering (prices exclude VAT) | 2026-12-06 | [byvoice.io/pricing](https://www.byvoice.io/pricing) |
| CallBird AI | $99/mo | Up to 200 calls/month, KB, custom voice, routing, live transfer + fallback, spam filter & mobile app | Not published | per month by call count (Starter capped at 200 calls; Growth unlimited calls) | 2026-12-05 | [callbirdai.com (homepage; /pricing returns 404)](https://callbirdai.com/) |
| CallHippo AI Voice Agent | $45/user/mo + $0.25/min | 100 free minutes, up to 5 concurrent calls per agent | $0.25/min + applicable telephony charges | per-user AI Voice Agent license ($45/user/mo) + $0.25/min usage + telephony charges on top of phone seats | 2026-12-06 | [callhippo.com/pricing](https://callhippo.com/pricing/) |
| CallRail Voice Assist | $95/mo + $55/mo Lead Tracking | 50 Voice Assist calls over 15s (plus 5 numbers and 250 tracking minutes) | $1.00/call (plus $0.06/min local) | per month add-on plus required Lead Tracking plan, then per call over 15s | 2026-12-02 | [callrail.com/pricing and callrail.com/voice-assist](https://www.callrail.com/pricing) |
| CallsAround | $79/mo | 300 AI minutes + 50 SMS, 1 line (excludes dispatch chain & warm transfer) | $0.29/min flat | per AI talk minute rounded per call (escalation hold rings count toward minutes); 1 line per plan | 2026-12-05 | [callsaround.com/pricing and callsaround.com/compare/oncrew-alternative](https://callsaround.com/pricing) |
| Carly AI | $35/seat/mo | 200 pooled credits (~66 US AI call min) + 1 business number/seat | +$30/mo for +200 credits (voicemail when credits run out) | per seat/month ($35 Organization) plus shared credits (3 credits/min US AI calls, 0.5 credits/AI text) | 2026-12-05 | [usecarly.com/pricing/ and carlyassistant.com/rates](https://www.usecarly.com/pricing/) |
| CloudTalk AI Voice Agents | $99/mo | 200 minutes/mo (first 50 min free; +11% US/Canada cost recovery fee) | Prepaid credit overage (stops answering if empty) | per month AI minute bundle plus 11% US/Canada Cost Recovery Fee; prepaid credit overages (stops answering if empty) | 2026-12-05 | [cloudtalk.io/pricing and cloudtalk.io/ai-voice-agents](https://www.cloudtalk.io/pricing/) |
| Conduit | $79/mo | 150 minutes, 300 texts | No overages; switches to message-taking (optional packs from $29 for 100 min) | per month, by included minutes and texts; no overages | 2026-12-01 | [conduitapp.ai/pricing](https://conduitapp.ai/pricing) |
| Dapta | $99/mo | 100,000 credits/mo, 5 users, 5 workspaces | Credit top-up or upgrade | per month credit tiers | 2026-12-03 | [dapta.ai/pricing/](https://dapta.ai/pricing/) |
| Dialpad AI | $27/user/mo ($15/user/mo annual) | Unlimited US/Canada calling, AI transcripts & call summaries (per user) | Autonomous voice AI (Resolve) priced separately via custom AI Agent Credits | per user/month for Dialpad Connect VoIP seats; custom AI Agent Credits for Dialpad Resolve autonomous AI | 2026-12-05 | [dialpad.com/pricing](https://www.dialpad.com/pricing/) |
| Dialzara | $29/mo | 60 minutes | $0.48 per minute | per minute of talk time | 2026-11-15 | [dialzara.com/pricing](https://dialzara.com/pricing) |
| ElevenLabs Agents | $0/mo | 15 call minutes, 4 concurrent calls | - | per minute of agent calls (+ separate LLM & telephony costs) | 2026-12-04 | [elevenlabs.io/pricing/agents](https://elevenlabs.io/pricing/agents) |
| FieldCamp | $249/mo | 3 included active users ($83/user/mo), AI Dispatcher, work orders, quotes & scheduling | Scales by active user seats; Voice Agents call-centre module via demo | per active user seat/month for all-in-one Field OS (3 included seats from $249/mo; Voice Agents via demo) | 2026-12-05 | [fieldcamp.ai/pricing](https://fieldcamp.ai/pricing/) |
| Gabbyville | $399/mo | 50 calls/mo | $7/extra call | per call (live receptionists Mon-Fri 8am-8pm ET only; after-hours messages emailed) | 2026-12-06 | [gabbyville.com/pricing](https://www.gabbyville.com/pricing/) |
| GoHighLevel Voice AI | $147/mo | Core CRM ($97/mo) + AI Employee Growth ($50/mo per sub-account) | Pay-per-use minutes + carrier telephony fees | core CRM subscription plus AI Employee sub-account add-on or pay-per-use minutes | 2026-12-04 | [gohighlevel.com/pricing](https://www.gohighlevel.com/pricing) |
| Goodcall | $79/mo | 100 unique customers | $0.79 per customer over 100 | per unique customer a month, minutes not metered | 2026-11-15 | [goodcall.com/pricing](https://www.goodcall.com/pricing) |
| Grasshopper | From $14/mo | Business phone numbers and extensions | - | per month, per phone system | 2026-10-02 | [grasshopper.com/pricing](https://grasshopper.com/pricing/) |
| HelloSetter | $297/mo | Up to 500 calls/mo, 1 local number, 1 calendar, done-for-you setup | Does not cut off; suggests next tier | flat monthly AI Receptionist (up to 500 calls) or per-booked-appointment AI Setter tiers; setup-call gated | 2026-12-06 | [hellosetter.com/pricing](https://www.hellosetter.com/pricing) |
| Jill's Office | From $39/wk (~$169/mo) + usage | $39/wk account fee + $599 one-time setup (0 live min included) | $2.00/min (1-49m/wk) down to $1.30/min (450+m/wk); AI Assist overflow $0.75/min | weekly (or annual upfront) account fee plus tiered weekly live-minute usage and $599 weekly-plan setup fee | 2026-12-04 | [jillsoffice.com/pricing](https://jillsoffice.com/pricing/) |
| Jobber Receptionist | $99/mo | 100 conversations per billing cycle, on top of a Jobber plan | $0.79 per additional conversation | per month, by included conversations, as an add-on to a Jobber plan | 2026-12-01 | [help.getjobber.com, Receptionist article](https://help.getjobber.com/en/articles/receptionistpowered-by-jobber-ai/) |
| Jodie AI | $49/mo | Unlimited minutes, AI phone answering, email notifications, smart questions, AI training (no bookings, transfers, team members, webhooks, or integrations) | Upgrade to $99/mo Professional for transfers, bookings & integrations | tiered monthly subscription with unlimited minutes; Basic ($49/mo) excludes bookings, transfers, team members & webhooks (requires $99/mo Professional) | 2026-12-06 | [heyjodie.com/en-us/pricing](https://heyjodie.com/en-us/pricing/) |
| JustCall AI Voice Agent | $58-$78/mo base (2 seats) | 2 required VoIP user seats ($29/user annual, $39/user monthly) before AI add-on | AI Voice Agent billed separately as add-on | mandatory 2-seat base phone system ($58-$218/mo min) plus sales-quoted AI Voice Agent add-on | 2026-12-05 | [justcall.io/pricing](https://justcall.io/pricing/) |
| Lindy AI | $0 trial / $29.99/user/mo | $50 in free credits (valid 7 days); paid: 3,000 pooled credits per active user; Slack, inbox, calls & 3,000+ integrations | Credits expire after 7 days | per active user seat/month plus pooled workspace credits (from 3,000 credits/seat at $29.99; top-ups $10 per 1,000 credits) | 2026-12-06 | [lindy.ai/pricing](https://www.lindy.ai/pricing) |
| Local Call AI | $297/mo | 250 call minutes (calendar booking, bilingual EN/ES, email alerts; no CRM sync, SMS alerts, or live transfer) | $0.35/min | per month, by included call minutes, then $0.35/min | 2026-12-05 | [getlocalcall.com/pricing](https://getlocalcall.com/pricing) |
| MAP Communications | $49/mo | 0 minutes | $1.37 per additional minute | per minute | 2026-11-01 | [mapcommunications.com/pricing](https://www.mapcommunications.com/pricing/) |
| Marlie AI | $49/mo | 250 minutes (no transfer, no booking, 1 action/call, 2 alert channels) | $0.35/min | per month, by included minutes | 2026-12-04 | [marlie.ai/pricing](https://www.marlie.ai/pricing) |
| Moneypenny | $99/mo | 50 calls, 24/7, human escalation | $2.39 per extra call | per minute (People Answering) or per call (AI Answering) | 2026-12-04 | [moneypenny.com/us/pricing](https://www.moneypenny.com/us/pricing) |
| My AI Front Desk | $99/mo, or $79/mo billed annually | 200 voice minutes | $0.25 a minute, drawn from overage credits | per month, by included voice minutes; minutes past the plan draw prepaid credits | 2026-11-15 | [myaifrontdesk.com/pricing](https://www.myaifrontdesk.com/pricing) |
| Newo.ai | $0/mo base | 50 free units once per new account (no card to start; outbound calling off by default) | $1.75 per additional unit | per shared voice-and-text unit (1 unit = 30s-3m call, billed in 3-minute increments) | 2026-12-05 | [newo.ai/pricing](https://newo.ai/pricing) |
| Nextiva XBert | $99/mo | 100 interactions/month, 24/7/365, appointment booking | $1.50 per additional conversation | per interaction (calls, texts, or chats) | 2026-12-04 | [nextiva.com/products/ai-answering-service](https://www.nextiva.com/products/ai-answering-service) |
| NextPhone | $199/mo | Unlimited inbound calls, self-setup | None | per month, flat rate with unlimited inbound calls | 2026-12-01 | [getnextphone.com/pricing](https://www.getnextphone.com/pricing) |
| NiceAgents | $99/mo | 300 minutes/mo, 1 phone number, 1 calendar, 2 simultaneous calls | $0.18/extra min ($0.03/extra SMS) | per month by included minutes, then $0.18/extra min (payment upfront at checkout; no live phone free trial) | 2026-12-05 | [niceagents.com/pricing](https://niceagents.com/pricing) |
| OpenPhone Sona (Quo) | $0/mo + $19/user/mo Starter | 1,000 credits (10 calls or 20 texts) | $1.00/call ($0.50/text) | per-user phone seat plus automation credit tier (100 credits per call over 15s) | 2026-12-02 | [quo.com/sona and quo.com/pricing](https://www.quo.com/sona) |
| PATLive | $49/mo | 0 minutes | $2.99 per minute | per receptionist minute | 2026-12-06 | [patlive.com/pricing](https://www.patlive.com/pricing/) |
| Phonely | $50/mo | 200-250 minutes/mo (card: 200 min ~100 calls; feature table: 250 min), 3 numbers ($33/mo annual) | $0.25-$0.35/min + $0.02/min post-transfer | per month by included minutes, then $0.25-$0.35/min overage plus $0.02/min post-transfer | 2026-12-05 | [phonely.ai/pricing](https://www.phonely.ai/pricing) |
| Pink Callers | $32.50/hr (~$1,300/wk) | 40 paid hrs/wk (8am-5pm), up to 200 inbound or 625 outbound calls/tasks/wk | pAIge lunch/overflow $1.99/min | hourly weekly CSR desk (40 paid hrs/wk) + $1.99/min pAIge AI overflow + separate weekly after-hours rate | 2026-12-05 | [pinkcallers.com/plans](https://www.pinkcallers.com/plans) |
| Posh | $65.00/mo | 0 minutes | $2.30 per minute | per receptionist minute | 2026-10-02 | [posh.com/pricing](https://posh.com/pricing/) |
| QuoteIQ | $29.99/mo | 1 user, CRM + AI Virtual Call Team | $25/extra user/mo | per month CRM suite by user seats (AI Virtual Call Team included on every plan; extra users $25/mo) | 2026-12-05 | [myquoteiq.com/pricing/](https://myquoteiq.com/pricing/) |
| ReceptionHQ | From $25/mo | 0 calls included, message-taking only | $1.99/call | per call (MessageExpress, ReceptionistPlus) or per exact second (MyAssistant, MyDiary) | 2026-12-04 | [receptionhq.com/pricing](https://www.receptionhq.com/pricing/) |
| Retell AI | $0/mo base | $10 free starter credits, 20 concurrent calls | $0.07-$0.31+/min itemized (voice + LLM + telephony) | pay-as-you-go itemized per minute (developer voice API) | 2026-12-03 | [retellai.com/pricing](https://www.retellai.com/pricing) |
| RingCentral AI Receptionist | From $39/mo + RingEX ($20-$30/user/mo) | AI Receptionist added to RingEX phone system | Usage tiers per RingCentral sales | per month add-on with RingEX or standalone monthly tier | 2026-12-03 | [ringcentral.com/products/ai-receptionist and ringcentral.com/pricing/business-phone](https://www.ringcentral.com/products/ai-receptionist) |
| Ringly.io | $99/mo minimum | 50 billable phone conversations/mo; spam, hang-ups, wrong numbers & human-only requests free | $1.99 per extra billable conversation | per billable phone conversation ($99/mo minimum for 50 conversations, then $1.99 per extra conversation) | 2026-12-06 | [ringly.io/pricing](https://www.ringly.io/pricing) |
| RingReady | $59/mo | Unlimited calls & minutes (Fair Use Policy), SMS booking link, 30+ languages, live transfer, webhooks | Fair Use Policy (no stated cap; immediate termination clause) | flat monthly rate subject to Fair Use Policy (section 4.3 immediate termination clause for excessive usage) | 2026-12-05 | [ringsready.com/pricing and ringsready.com/terms-of-service](https://ringsready.com/pricing) |
| Roofr AI Receptionist | $99/mo ($85/mo yearly) | 24/7 roofing call answering, visit booking & quotes (requires Roofr account) | - | monthly add-on ($99/mo or $85/mo yearly) on top of a Roofr roofing CRM plan | 2026-12-04 | [roofr.com/pricing](https://roofr.com/pricing) |
| Rosie | $49/mo | 250 minutes | Past 250 minutes you move up to Scale ($149/mo) | per month, by included minutes | 2026-12-01 | [heyrosie.com/pricing](https://heyrosie.com/pricing) |
| Ruby Receptionists | $250/mo | 50 minutes | - | per receptionist minute | 2026-12-06 | [ruby.com/plans-and-pricing](https://www.ruby.com/plans-and-pricing/) |
| RunBy AI | $299/mo | 500 AI minutes, 1 phone number, EN + ES, booking & missed-call recovery | $0.15/min | per month by included AI minutes, then $0.15/min | 2026-12-05 | [runbyai.co/pricing](https://runbyai.co/pricing) |
| Sameday | From $449/mo | Starts with 500 minutes (up to 3 locations) | - | per month, by included minutes | 2026-12-04 | [sameday.ai/pricing](https://sameday.ai/pricing) |
| ServiceAgent | $0/mo | 1 user, unified CRM | - | per month, metered in credits | 2026-12-04 | [serviceagent.ai/pricing](https://www.serviceagent.ai/pricing) |
| SkipCalls | $29.99/mo | 200 calls/mo (spam excluded), 1 receptionist, 1 number | - | per call (Starter, PRO) or per minute (Business) | 2026-12-04 | [skipcalls.com/pricing](https://skipcalls.com/pricing) |
| Smith.ai | $300/mo | 30 calls | $11.50 per call over 30 | per call | 2026-12-04 | [smith.ai/pricing/receptionists](https://smith.ai/pricing) |
| Specialty Answering Service (SAS) | $44/mo | 0 minutes included (pay-as-you-go) | $1.54 per minute | per live operator minute, billed in 1-second increments | 2026-12-04 | [specialtyansweringservice.net/pricing](https://www.specialtyansweringservice.net/pricing/) |
| Speko | $0/mo base + $0.09/min | Bundled STT + LLM + TTS, $5 signup credit (~45 free min) | $0.09/min metered; no SLA during preview | per-minute developer voice API ($0.09/min bundled STT+LLM+TTS, or +5% router fee; Public Preview with no SLA) | 2026-12-06 | [speko.com/pricing](https://speko.com/pricing) |
| SubCall | $349/mo | 500 minutes/mo (calls under 30s and spam free) | $20 per 60 extra minutes (extra blocks carry over) | per month by included talk minutes (no free trial; 14-day money-back guarantee) | 2026-12-06 | [subcall.io/pricing](https://subcall.io/pricing) |
| Trillet | $99/mo | 1,000 minutes/mo, up to 3 clients, 3 numbers, 2,000 workflow runs | $0.12/min AI (+1.5¢/min on Trillet numbers; $0.05/min transferred) | per month agency workspace + per-minute AI voice overage | 2026-12-04 | [trillet.ai/pricing](https://trillet.ai/pricing) |
| Upfirst | $24.95/mo | 30 calls | $1.50 per additional call | per call; spam, calls under 15 seconds and silent calls are not billed | 2026-12-01 | [upfirst.ai/pricing](https://upfirst.ai/pricing) |
| Vapi | $0/mo base | $5 free credits, 4 concurrent calls | $0.05/min Vapi hosting + third-party STT, LLM, TTS & telephony | per minute ($0.05/min hosting + pass-through STT, LLM, TTS & telephony) | 2026-12-04 | [vapi.ai/pricing](https://vapi.ai/pricing) |
| VoiceNation | $165/mo | 50 minutes | $2.85 per extra minute | per minute (People Answering) or per call (AI Answering) | 2026-11-01 | [moneypenny.com/us/pricing](https://www.voicenation.com/pricing/) |
| Wakeman | $49/mo ($490/yr) | 100 minutes/mo (~37 calls) | $0.45/min extra | per month, by included minutes (card required upfront for 14-day/500-minute trial) | 2026-12-06 | [wakeman.ai/pricing](https://wakeman.ai/pricing) |
| Whippy | $200/mo | 2,000 credits/mo | - | per month, metered in credits | 2026-10-02 | [whippy.ai/pricing](https://www.whippy.ai/pricing) |
| Zanus AI | $99/mo | ~100 minutes/mo (4,000 credits), 40 languages, 1 operator | +$49/mo extra operator; Booking +$49, Chat +$69 | per company/month by AI module or bundled Front Office suite (credits included; +$49/mo extra operator) | 2026-12-05 | [zanus.ai/pricing and zanus.ai/api/pricing](https://zanus.ai/pricing) |

---

## Quote-Only / Demo-Gated Vendors (27 Verified)

| Vendor | Billing / Access Model | Verified On | Primary Source |
|---|---|---|---|
| Answer1 | quoted, not published | 2026-07-29 | [answer1.com/pricing](https://www.answer1.com/pricing/) |
| AnswerConnect | quoted, not published on the site | 2026-12-06 | [answerconnect.com/pricing](https://www.answerconnect.com/pricing) |
| AnswerForce | quoted, not published | 2026-12-04 | [answerforce.com](https://www.answerforce.com/pricing) |
| Answering Service Care | live operator monthly bundles and per-minute add-ons (pricing page gated by bot check on automated read) | 2026-12-06 | [answeringservicecare.com/pricing](https://www.answeringservicecare.com/pricing/) |
| Answering365 | quoted, not published | 2026-10-02 | [answering365.com/pricing](https://www.answering365.com/pricing/) |
| AnswerNet | quoted, not published | 2026-10-02 | [answernet.com/pricing](https://www.answernet.com/pricing/) |
| Avoca AI | quoted, not published | 2026-12-04 | [avoca.ai](https://www.avoca.ai/) |
| Breezy AI | discontinued (service wound down July 25, 2026) | 2026-12-04 | [getbreezy.app](https://getbreezy.app/) |
| Broccoli AI | quoted by sales demo; no published pricing page (broccoli.ai/pricing returns HTTP 404) | 2026-12-06 | [broccoli.ai and broccoli.ai/pricing](https://www.broccoli.ai/) |
| CHIIRP | password-gated / demo-quoted (no public pricing published) | 2026-12-05 | [chiirp.com/pricing](https://chiirp.com/pricing) |
| Hatch | annual platform fee plus usage, paid monthly per location (custom quote) | 2026-12-04 | [usehatchapp.com/pricing and usehatchapp.com](https://www.usehatchapp.com/pricing) |
| Housecall Pro CSR AI | sold separately, price not published | 2026-12-04 | [housecallpro.com/features/ai-team/csr-ai](https://www.housecallpro.com/features/ai-team/csr-ai/) |
| LeadTruffle | quoted, not published | 2026-12-04 | [leadtruffle.co/pricing](https://www.leadtruffle.co/pricing) |
| Netic AI | quoted, not published (enterprise AI growth engine) | 2026-12-04 | [netic.ai](https://www.netic.ai/) |
| Nexa | quoted, not published (100 / 300 / 500 voice-minute tiers) | 2026-12-04 | [nexa.com/plans](https://www.nexa.com/pricing) |
| Numa | quoted, not published | 2026-12-05 | [numa.com/pricing](https://www.numa.com/pricing) |
| Podium AI Employee | quoted by sales; the AI Employee is an add-on to a Podium plan | 2026-10-31 | [podium.com/pricing](https://www.podium.com/pricing) |
| Probook AI | custom enterprise quote via demo (probook.ai/pricing returned HTTP 404) | 2026-12-05 | [probook.ai](https://www.probook.ai/) |
| Revin AI | custom enterprise quote via Book a Demo (no public pricing published) | 2026-12-05 | [revin.ai and revin.ai/pricing](https://revin.ai/) |
| ServiceTitan AI Virtual Agent | usage-based per call, from $2.75 per call per ServiceTitan's January 29, 2026 podcast page | 2026-12-04 | [servicetitan.com/features/pro/virtual-agent](https://www.servicetitan.com/features/pro/virtual-agent) |
| ServiceTitan Contact Center Pro | quote-only ServiceTitan Pro add-on suite on top of per-technician ServiceTitan contract | 2026-12-06 | [servicetitan.com/features/pro/contact-center](https://www.servicetitan.com/features/pro/contact-center) |
| Signpost (SignpostAI) | quote-only bundled packages (Foundation, Framework, Landmark) on 6-month agreements | 2026-12-06 | [signpost.com/pricing](https://www.signpost.com/pricing) |
| Slang AI | per-location restaurant quote (Core, Premium, and Enterprise each print Get a quote) | 2026-12-06 | [slang.ai/pricing](https://www.slang.ai/pricing) |
| Sophiie AI | quoted / signup-gated (no public pricing page published) | 2026-12-05 | [sophiie.ai](https://www.sophiie.ai/) |
| Synthflow | annual Enterprise agreements only (self-serve plans retired) | 2026-12-04 | [synthflow.ai/pricing](https://synthflow.ai/pricing) |
| Workiz Genius | quoted Workiz FSM plan (Standard, Pro, Ultimate) plus Genius AI phone & answering modules | 2026-12-04 | [workiz.com/pricing-plans](https://www.workiz.com/pricing-plans/) |
| ZyraTalk | custom quote via demo (no public pricing page published) | 2026-12-05 | [zyratalk.com/get-started](https://www.zyratalk.com/get-started/) |

---

## Companion Open CC-BY-4.0 Contractor Datasets

- **7,749 US Contractor Website Phone Coverage Benchmark:** [Quirk6/contractor-phone-coverage-benchmark-2026](https://github.com/Quirk6/contractor-phone-coverage-benchmark-2026) (`78%` with readable hours close by 6 PM, `32%` advertise 24/7, only `26` mention an answering service)
- **Contractor Emergency Triage Script Templates (140 Questions / 14 Trades):** [Quirk6/contractor-ai-intake-templates](https://github.com/Quirk6/contractor-ai-intake-templates) (also interactive at [oncrew.ai/tools/contractor-triage-script-generator](https://oncrew.ai/tools/contractor-triage-script-generator))
- **US Carrier Call-Forwarding Codes:** [Quirk6/us-call-forwarding-codes](https://github.com/Quirk6/us-call-forwarding-codes)
- **Awesome Contractor AI Answering Service:** [Quirk6/awesome-contractor-ai-answering-service](https://github.com/Quirk6/awesome-contractor-ai-answering-service)
