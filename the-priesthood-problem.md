# The Priesthood Problem: A Challenger's Diagnosis and Social Contract

*What the evidence says about AI power, wages and safety — and what I would do as an open-weight rival to Anthropic and OpenAI.*

> **Last reviewed:** 20 Dec 2026
> **Status:** Combined position note: Part I is the evidence-based diagnosis; Part II is my own position and proposal as a challenger; it also integrates the Copilot reply supplied by the author. I write from the chair of a founder of an open-weight, open-source AI company. The company and commitments described here are my proposal, not promises made by an existing company. Empirical claims are linked; proposals are labelled.

I am not neutral in this fight.

If I ran an open-weight challenger to Anthropic and OpenAI, my first goal would be simple: make capable models cheap, inspectable, locally deployable and hard to lock up. I would publish weights and recipes where I safely could, sell support and compliance rather than ration intelligence, and treat every closed-model scarcity as an opening.

That is the easy part of my position. The harder part is this: **the same cheap model that helps a clinic serve more patients helps a call centre dismiss its staff.** The same open weights that break a closed lab's pricing power also lower the cost of replacing a junior analyst. A worker can download my model for free and still have no claim on what it produces.

Both halves of that truth need to be in the same essay. The first half says closed labs exercise too much private power over capability. The second says an open challenger can weaken their gate and still leave workers with no share of the gains. I cannot answer the first with a licence and pretend the second is someone else's problem.

So this is the diagnosis and the counter-offer together. First: what is actually established about gatekeeping, value, wages and safety — including where the alarming story is wrong. Then: what I would put in writing as a beneficiary of the rearrangement.

## Contents

**Part I — What the evidence shows**

1. [The gate is real; the wizard is not](#1-the-gate-is-real-the-wizard-is-not)
2. [AI creates value; wages are a distribution](#2-ai-creates-value-wages-are-a-distribution)
3. [Labour's problem is a ladder, not a cliff](#3-labours-problem-is-a-ladder-not-a-cliff)
4. [Capture is plausible; the labs are not one choir](#4-capture-is-plausible-the-labs-are-not-one-choir)
5. [Cryptography: real danger, real secrecy, real power](#5-cryptography-real-danger-real-secrecy-real-power)
6. [The antivirus analogy is wrong](#6-the-antivirus-analogy-is-wrong)

**Part II — What I would do as a challenger**

- [The other memo: what Copilot adds](#the-other-memo-what-copilot-adds)
7. [Openness is not innocence](#7-openness-is-not-innocence)
8. [Six popular shortcuts I would reject](#8-six-popular-shortcuts-i-would-reject)
9. [The Open Transition Compact](#9-the-open-transition-compact)
10. [How the money works — and how it does not](#10-how-the-money-works--and-how-it-does-not)
11. [The law I would ask for — against myself](#11-the-law-i-would-ask-for--against-myself)
12. [How I would measure success and failure](#12-how-i-would-measure-success-and-failure)
13. [Eight things I would say in public](#13-eight-things-i-would-say-in-public)
14. [Limitations and what would change my mind](#14-limitations-and-what-would-change-my-mind)
15. [Related reading and sources](#15-related-reading-and-sources)

---

# Part I — What the evidence shows

## 1. The gate is real; the wizard is not

### What is being withheld — and why

People do hide their AI advantage. The evidence is narrower than “the people with the latest models are hoarding the future”, but it is real.

A peer-reviewed CHIWORK 2026 study interviewed 19 knowledge workers and found some deliberately erasing traces of AI use, even denying it, to protect the image of being an expert. One participant who quietly solved a colleague's bug with AI said: “She thought I was a genius. … I think that's putting me ahead.” The motives in that study were social status and relative advantage. [HBR's 2026 survey of 604 daily AI users](https://store.hbr.org/product/why-employees-arent-transparent-about-their-ai-usage/H097PH) adds organisational distrust: 47% of workers in the lowest trust quartile hid AI knowledge, compared with 14% in the top quartile. A commercial survey of 13,276 regular users by Use.AI found **38% had kept a prompt, workflow or technique to themselves to protect an advantage**, and 62% thought being much better at AI gave a meaningful edge. That is a vendor survey, not proof of a class strategy; the peer-reviewed and organisational evidence points in the same direction.

The fears are not mainly “AI will replace humanity.” They are: *I will look less capable; I will be given more work; I am training my replacement; someone else will get the credit.* The problem begins as a rational response to a labour market that rewards relative superiority and treats workers as replaceable.

At the institutional level the secrecy is much clearer. Stanford's [AI Index 2026](https://hai.stanford.edu/ai-index/2026-ai-index-report/research-and-development) reports that the most capable models are now the least transparent: of 102 notable 2025 models, 81 did not publish training code. The Financial Times, citing seven current and former DeepMind researchers, reported in 2025 that some papers exposing commercially useful innovation were being held back. OpenAI listed **competitive advantage** among its reasons for not showing raw chains of thought in o1. A 4 December 2026 Nature report on NeurIPS found that OpenAI and Anthropic researchers authored only about **0.3%** of roughly 8,000 accepted papers, as frontier labs increasingly withhold their most important work.

The starkest evidence is that public models are not necessarily the best. On 24 November 2026, [Axios reported](https://www.axios.com/2026/11/24/anthropic-openai-unreleased-ai-safety-risks), citing more than two dozen sources, that Anthropic and OpenAI held internal models far more capable than their public releases, that many employees doubted some could be released safely, and that insiders debated keeping future frontier models internal-only. Anthropic's response was telling: “Keeping a model internal doesn't make it safe … we may slow down or hold back even when it costs us.” These are anonymous-source reporting and company statements, not audited facts. They fit what the labs have actually done: an internal research version of Claude produced the four lattice-cryptography papers released on 30 November, while the most sensitive December findings were withheld.

### It is a gradient, not one doorway

The literal “priesthood” story — a small caste standing between all humanity and the only oracle — is false. The public can use very capable assistants for free or a monthly fee, open weights are close to the frontier on many tasks, and open models handle a substantial share of usage. What is true is more specific:

- **Output is concentrated.** Menlo Ventures estimates enterprise AI deployment spending reached **$177B** by September 2026. Three labs took 69% of deployment dollars; Anthropic and OpenAI took **86% of enterprise LLM API spend**. Open models were about 19% of token usage but only 4% of spend. This is a venture-capital report, not audited data, but it agrees with other indicators.
- **The frontier is pulling away again.** AI Index 2026 finds the leading closed model 3.3% ahead of the best open model in March 2026; the gap had widened from 0.5% in August 2024. Open weights diffuse capability; they do not equalise it.
- **The price gradient points both ways.** The [MIT *Price of Progress*](https://arxiv.org/abs/2511.23455) preprint estimates that achieving a fixed benchmark performance became roughly **5–10× cheaper per year**, while achieving the *best available* performance became roughly **3–18× more expensive per year**. Commodity intelligence is spreading. Frontier intelligence is becoming a luxury and an organisational capability.
- **Sensitive capability is explicitly tiered.** A September 2026 [Cloud Security Alliance note](https://labs.cloudsecurityalliance.org/research/csa-research-note-vetted-cyber-ai-access-concentration-risk/) documents vetted cyber-access programmes at Google, Anthropic and OpenAI, and argues their eligibility favours governments, critical-infrastructure operators and large enterprises with existing security teams.
- **Research-grade systems are behind private doors.** The Axios reporting, the internal model that produced Anthropic's lattice papers, and the withheld methods of the December cryptography findings all point the same way: the most capable systems, the fastest access and some of the most consequential knowledge are allocated privately, by subscription, geography, organisation or vetting.

Geography, subscription tier, enterprise identity and purpose decide who gets which model, at which speed, with which quota. **The new divide is not “humans versus AI” or “those who can ask the oracle versus those who cannot.” It is between commodity access and frontier access — and between those who set the rules of admission and those who apply.**

### What the evidence does not show

It does not show a single coordinated “wizard caste” seeking total power. It does not show that frontier scientists as a class withhold discoveries because they fear being replaced; one Anthropic interview study even found scientists generally did *not* fear job displacement. It shows organisations protecting commercial advantage and sensitive capabilities, and some workers protecting status and an edge. That is enough to constitute a power problem. It does not require a conspiracy.

## 2. AI creates value; wages are a distribution

“AI replaces people without creating economic value” is the most important factual error in the original brief.

Value is not the same as wages. If a firm produces the same or better service with fewer hours, the released time and cheaper output are real gains. They can raise profit, cut prices, allow new products or fund wages elsewhere. The record is not hypothetical:

- A [QJE study](https://doi.org/10.1093/qje/qjae044) of 5,172 customer-service agents found the AI assistant raised issues resolved per hour by **15% on average and 34% for the least-experienced workers**, with almost no gain for the most skilled.
- Three randomised field experiments at Microsoft, Accenture and another large firm found developers using generative AI completed **26.08% more tasks** on average ([Management Science, 2026](https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535)).
- Anthropic's December 2026 Economic Index reports that high-AI-exposure industries accumulated roughly **20% output-per-hour growth since late 2022, versus 3% in low-exposure industries** — a correlation, not an isolated AI effect. Its cautious estimate of AI's contribution is 0.3–1 percentage point of annual US labour-productivity growth.

The evidence does not support “productivity has already jumped enormously everywhere.” Results vary by task and context. [METR's 2025 field study](https://metr.org/blog/2026-02-24-uplift-update/) found experienced open-source developers took **19% longer** on familiar tasks with AI despite believing they were faster; its later re-analysis produced uncertain, inconsistent speedups. The ILO's April 2026 [*Aggregation Paradox*](https://www.ilo.org/sites/default/files/2026-05/Research%20Brief_The%20Aggregation%20Paradox%20of%20AI%20Why%20do%20micro-economic%20productivity%20gains%20from%20AI%20disappear%20at%20scale.pdf) notes that micro-level gains can concentrate in large, digitally advanced firms and become hard to detect in aggregate. The OECD's December 2026 outlook gives plausible medium-term gains measured in fractions of a percentage point of productivity growth, not an overnight miracle.

So the honest correction is: **AI is already creating measurable use value in specific tasks and firms; it has not yet been shown to produce an economy-wide productivity miracle. Both facts matter.**

Now the harder part. **Value creation and income distribution are not the same event.** In the same December 2026 BLS release, US nonfarm-business labour productivity rose at a **4.9% annualised rate** in Q3, hours were flat, unit labour costs fell 2.0%, and the labour share was **52.7% — the lowest in the series going back to 1947** ([BLS](https://www.bls.gov/news.release/archives/prod2_12082026.htm)). One quarter is not a trend; BLS does not attribute it to AI; the labour-share decline began long before ChatGPT. But output per hour can rise while labour's income claim falls. The surplus is real, and someone else owns it.

The people who capture AI's gains need not be the people whose work it augments or replaces. Owners of scarce chips, cloud capacity, data, distribution and intellectual property can capture rents while workers compete with a cheaper substitute. That is why “AI creates value” and “workers are getting a smaller share” can both be true. The first does not refute the second.

## 3. Labour's problem is a ladder, not a cliff

The mass-unemployment story is not in the aggregate data yet.

Stanford Digital Economy Lab's [*Canaries in the Coal Mine*](https://digitaleconomy.stanford.edu/news/canariesaug26/) (revised August 2026), using ADP payroll data through June 2026, finds **no widespread economy-wide displacement**. But employment of 22–25-year-olds in highly AI-exposed occupations is about **19% below** where it would be if it had tracked less-exposed peers — up from 15% a year earlier. The gap operates mainly through **reduced hiring**, not increased firing. Experienced workers show no comparable gap and base pay has not yet diverged. The authors stress the pattern is descriptive, not causal; it shrinks when education is controlled and is not consistent across every dataset.

The OECD's December 2026 survey of more than 8,000 employers and 22,000 workers across 13 countries finds **little evidence of AI-caused aggregate employment decline**. Only about 1% of AI-adopting employers attributed layoffs mainly to AI. Where AI played a role, reductions fell disproportionately on entry-level and lower-skilled workers, and hiring freezes were more common than dismissals. The [OECD Employment Outlook 2026](https://www.oecd.org/en/publications/oecd-employment-outlook-2026_7e710f54-en.html) even found no clear, disproportionate fall in junior hiring in LLM-exposed occupations in its vacancy data. The evidence is genuinely mixed.

The composition is shifting more than the headline:

- **Software:** BLS projects software-developer employment to grow **10.2% between 2025 and 2035**, and Indeed's hiring data show developer postings up almost 15% from Claude Code's early-2025 launch to mid-2026 while overall postings fell. Yet early-career roles contracted disproportionately and most growth went to senior or AI-adjacent roles. The occupation expands; the bottom of its ladder narrows.
- **Customer service:** a real task substitution is underway. Revelio Labs estimated global call-centre employment was **5.3% below its December 2023 peak** by late 2026, with eight consecutive quarters of annual decline after decades of growth. Most leavers did not move to better jobs.
- **Creative work:** freelance platforms show genuine contraction in automatable work. One Management Science study found writing and software/engineering postings on a large freelance platform fell about **21%** relative to manual-intensive jobs after ChatGPT; image-creative postings fell about **17%** after image generators. That is evidence about exposed online freelancers, not all artists.
- **AI skills:** [IMF research](https://www.imf.org/en/publications/staff-discussion-notes/issues/2026/01/09/bridging-skill-gaps-for-the-future-new-jobs-creation-in-the-ai-age-572136) finds wage premiums for vacancies demanding AI-developer skills and concentrates gains among educated, high-skill workers. The adjustment is not only “labour versus capital”; it is a revaluation *within* labour.

### Robots are already replacing routine physical work — the open question is the timeline

My earlier version said the “blue-collar claim” was backwards for today's LLMs. That was too clever, and it could mislead readers into thinking physical work is safe. The narrow statement is true: an LLM's direct reach is mainly codified cognitive tasks — software, analysis, writing, customer service. But **“blue-collar work is safe” is false**, and it has been false for decades.

Industrial robots are not a forecast. The International Federation of Robotics' [World Robotics 2026](https://ifr.org/ifr-press-releases/news/five-million-robots-now-operate-in-factories-globally) reports that factories worldwide installed **603,307 industrial robots in 2025**, up 11%, and the operational stock reached **5.079 million units**, up 9% and more than double the level seven years earlier. China installed 354,000 (+20%), fully 59% of the global total; the US 38,400 (+12%). Electronics (142,235 units), automotive (138,429) and metal/machinery (108,571, +22%) led demand. The IFR expects installations to rise to 806,000 a year by 2029 and explicitly says AI, vision and easier programming are widening the range of economically viable work. Its latest [robot-density data](https://ifr.org/ifr-press-releases/news/robot-density-highest-in-south-korea-singapore-and-germany) put Korea at **1,066 operational industrial robots per 10,000 manufacturing employees**, Singapore at 873, Germany at 469, the US at 323, China at 193 and the world average at 152.

These machines weld, paint, lift, load and unload machines, and assemble in structured, high-volume settings. They displace routine physical tasks and raise output per worker; they are installed, not demonstrated. AI-driven machine vision and cheaper integration are pushing them into more applications. So the user's first objection is right: **the physical-automation curve is old, large and still rising. Blue-collar workers are not immune.**

“Automation equals a one-for-one employment collapse” is too simple. Korea's manufacturing employment fell by 73,000 in 2025, but the same year its automotive exports to the US fell 13.2% amid tariffs; German manufacturing fell by 153,000 with energy costs, weak exports and automotive restructuring; US manufacturing employment was roughly flat even as robot installations grew 12%; Chinese above-scale manufacturing employment fell 1.6% while installations grew 20%. Robots are one cause among trade, cycle and outsourcing; some Korean firm-level evidence suggests robot adoption can depress employment and wages more than complementary AI adoption. The task-level substitution is real. Its net effect depends on output, new tasks and institutions.

### Humanoids: genuine progress, not yet mass replacement

General-purpose humanoids are a different, younger curve. The IFR's [World Robotics 2026 service-robot report](https://ifr.org/ifr-press-releases/news/global-sales-of-professional-service-robots-surge-24-percent) says about **7,000 full-size humanoids (over 140 cm) were sold globally in 2025**. Most current applications remain specialised and often require teleoperation; safety standards, high training and maintenance costs, reliability, and the lack of a strong industrial business case still limit adoption. Broader definitions that include smaller humanoids put 2025 sales at roughly 13,000–18,000 — still only 1–3% of the 603,000 conventional industrial robots installed that year. Capability is not unit economics: Anthropic's September 2026 [robotics analysis](https://www.anthropic.com/research/what-work-can-robots-do) estimates robots can cover 74% of physical task categories in some environment yet are cost-competitive for only **0.3% of work hours**; its base case assumes robot prices fall about 3% a year. That estimate is contestable and could be overtaken by a capability jump. It is not a reason for complacency.

Tesla is the most visible example of both the seriousness and the gap. It really did end Model S/X production at Fremont and convert the line to Optimus V3; the line entered **early production in the third quarter of 2026**. But on the January 2026 earnings call, Musk admitted no Optimus was doing materially useful work in Tesla's factories. On the October 2026 call he said hands, durability and the robot's AI still needed work, volume would reach 20,000 a week “in a year or maybe longer”, and outside deliveries would begin around **late 2027**. The December shareholder meeting repeated 2027 as the large-scale production horizon. Reports that more than 10,000 were built by November, at about 1,000 a week, came from anonymous expert calls, not Tesla; even if accurate, those units are internal Alpha validation and data-collection devices, not external sales replacing paid workers. Other pilots are real but tiny: Figure's BMW work has been a handful of test units in a single bay; Agility's Digit has moved more than 100,000 totes at GXO but in a narrow, isolated task; Atlas completed one-week proof-of-concept work with a 9.5% human-intervention rate. These are proof, not a labour-market shock.

### So how seriously should we take “one to two years”?

Very seriously as a **risk scenario**, but not as an established forecast. A cheap, reliable hand plus a general-purpose policy model could diffuse quickly through warehouses, logistics and routine assembly. Forecasters have been wrong in both directions: industrial robots arrived far faster than white-collar observers noticed, while Tesla's humanoid timetable has slipped repeatedly. Installed stock and plant turnover take years, but a technology crossing a reliability-and-cost threshold can change hiring plans well before the installed base changes; firms can stop hiring or cancel a shift in a quarter. Workers should not be told “you are safe”; preparing only after unemployment appears would be too late.

What the evidence does not show is that economy-wide physical-work displacement will be over in one or two years. Humanoids remain prototypes or pilots by the IFR's account, global volumes are tiny, Tesla's own external-delivery target is late 2027, and task economics are still unfavourable. The correct policy is to prepare now for a fast scenario **and** measure whether the leading indicators turn: sustained multi-thousand-unit weekly output sold to external customers, disclosed uptime and human-intervention rates, multi-site deployments, unsubsidised cost below fully loaded labour cost, and falling hours or pay in exposed logistics and assembly jobs. That is why Part II is insurance, not a bet that the transition will be slow.

### The military trend is real — and not proof of total replacement

The same mistake would be to dismiss military robotics as a show. The [16th Airshow China](https://news.cgtn.com/news/2026-12-09/Airshow-China-highlights-advances-in-China-s-military-modernization-1SJatLEOYw0/index.html) (Zhuhai, 7–13 December 2026; “珠海机展” is not the official name) had unmanned systems as a major theme across air, land and sea, plus a dedicated unmanned area with roughly 60 unmanned aircraft. Displays included the CH-9, WZ-7, CS-300T and UX2, new unmanned ground vehicles, unmanned surface and underwater craft, and “robot wolf/tiger” quadrupeds. A “humanoid robot soldier” shown there was **teleoperated** — a wearable on the operator reproduced their movements — with people still deciding. Most exhibits were prototypes or demonstrations, not evidence that every system is fielded and autonomous. But the trend is not only a show: China's 2025 September parade included unmanned combat groups; Ukraine's defence ministry says it received **more than 3 million FPV drones and over 15,000 ground robotic systems in 2025**, and that ground robots performed **31,398 logistics and evacuated-casualty missions in October 2026**. Unmanned systems now do a large share of strike and casualty work in Ukraine. Much of it is remotely operated, and it creates demand for operators, maintainers, electronic-warfare specialists and intelligence analysts. A RAND analysis notes Ukraine's Unmanned Systems Forces were about 2% of personnel yet caused around 30% of Russian losses; they do not replace infantry holding ground. The US Replicator programme aimed for thousands of autonomous systems by August 2025; a former official said only hundreds were delivered. Unmanned is a real, accelerating reorganisation of warfare, not evidence that human military labour disappears in two years. It is nevertheless another reason not to treat “people doing physical work” as a safety class.
### The danger I care about most: experience debt

The sharpest labour risk is not that all human labour loses value. It is that **AI removes the entry-level rung through which humans built tacit knowledge and bargaining power.**

Call the delayed consequence **experience debt**: the future shortage of competent senior people created by today's decision to stop hiring and training juniors because AI can do their tasks now. The junior's task can be automated; the junior's future judgement cannot be imported. If firms consume the stock of senior expertise while refusing to reproduce it, they may save on payroll today and pay more in quality, supervision and succession tomorrow. This is a hypothesis, not a measured macro effect, but it fits the cohort and hiring data better than “all labour is being replaced”.

The political question is therefore not only *how many jobs remain*. It is **who gets to enter, who captures the gain, and who bears the adjustment cost**.
### The assumption that may not hold

Copilot's reply adds the deeper warning. Earlier technological revolutions displaced agricultural and clerical work but eventually created new occupations at scale; that history is **not an economic law**. It worked because new tasks kept requiring substantial human labour. AI could automate the new jobs too — evaluation, integration, agent management, parts of software architecture. A plausible, unproven outcome is that new human work appears more slowly than existing tasks disappear. We do not know that this will happen; nor do we have a guarantee that it cannot.

Policy must therefore prepare for two futures at once:

1. **Augmentation:** AI raises output, employment remains relatively stable and the main fight is over the distribution of gains.
2. **Persistent labour-demand reduction:** AI requires fewer human hours even as output grows.

In the second future, “retrain everyone” is not a complete strategy. Training people for a market that needs progressively fewer workers cannot close the gap by itself. That is why the compact below starts with transition insurance, worker ownership and public claims on productivity — not only courses — and why it ends with a dividend on society's productive assets, not just a wage top-up. The first future is a bargaining problem. The second is a question about who is entitled to a share of production at all.

## 4. Capture is plausible; the labs are not one choir

The original brief portrayed closed labs as a united choir singing the same safety hymn to protect the same moat. The money is real. The unity is not.

In 2026, Anthropic gave **$40 million** to Public First Action, a nonprofit that advocates AI safety regulation. Bellingcat's [analysis of FEC filings and more than 300 video ads](https://www.bellingcat.com/news/2026/11/02/ai-super-pacs-political-advertising/) documents how PFA funded three super PACs supporting or opposing candidates. It also identifies the opposing network, Leading the Future, as having received **$125 million** from OpenAI president Greg Brockman and his wife, Andreessen Horowitz and its founders. [OpenAI's company statement](https://openai.com/index/our-views-on-ai-policy-and-political-advocacy/) says it has not donated to super PACs; Brockman's support was personal. The ads frequently did not mention AI at all; only two of hundreds analysed did. Both networks spent to shape the political environment around AI. That is political investment, not a single coordinated safety script.

The positions differ in public:

- Anthropic endorsed California's SB 53, a frontier-AI transparency law, and argues for stronger obligations on the largest labs.
- OpenAI opposed the earlier SB 1047; its aligned network funds candidates opposed to restrictions. OpenAI later [shifted toward supporting some state regulation in 2026](https://openai.com/index/ai-policy-window/) and urged the Governor to strengthen SB 53.
- Google, Meta and xAI took other positions. [Meta did not sign the EU's general-purpose AI code; xAI signed only part of it](https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai).

All lobby. All want policymakers favourable to the industry. CNBC reported in October 2026 that Anthropic and OpenAI had both hired several former Trump-administration officials into policy, national-security and compute-strategy roles. That is the revolving door, openly documented. It is not automatically a bribe; it is access, and access is power.

Capture is a structural risk with good evidence:

- fixed compliance costs at the frontier advantage large incumbents;
- rules written with incumbents' definitions, thresholds and standards embed their position;
- regulators depend on company data and personnel; and
- genuine safety concerns can be used rhetorically to slow competitors even when sincere.

[A 2026 FAccT paper](https://arxiv.org/abs/2605.06806) catalogues 27 mechanisms of “Big AI's regulatory capture” across 100 news articles. It is an interpretive mapping, not a measure of prevalence. It shows channels, not proof that every rule is corrupt.

There are facts the pure-racket theory does not fit. SB 53's strictest duties targeted only a handful of the largest frontier developers, not small startups generally. [Anthropic's leaked draft federal bill](https://www.semafor.com/article/10/20/2026/anthropics-leaked-ai-bill-sparks-backlash) drew criticism from those who said it could pre-empt stronger state rules. And Anthropic's CEO [says the company delayed pretraining its next model](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) by at least six weeks for security reasons and supports government power to block dangerous deployments — restrictions that would bind itself. Those are corporate self-reports, not independent proof of good faith. They are enough to reject the claim that every safety statement is a lie.

**The right conclusion is not “the labs are honest” or “the labs are a cartel.” It is: do not design public safety around the assumption that the regulated firm's account of risk is disinterested.**

## 5. Cryptography: real danger, real secrecy, real power

The late-2026 cryptography events are the strongest evidence for the structural critique — and they are not the antivirus story.

1. **The theoretical papers are real, and so is the capability behind them.** On 30 November Anthropic published four lattice-cryptography papers and Lean 4 formalisations. Its repository states they were discovered by an **internal research Claude model**, with the formalisation written by AI models. One paper gives a new theoretical quantum algorithm against structured lattices; it is asymptotic and not practical for the parameters of ML-KEM or ML-DSA. It is not RSA or elliptic-curve cryptography, and no practical quantum computer exists to run it. “AI broke the internet” was wrong. “An internal model produced publishable mathematical research” is accurate.
2. **The undisclosed part is more consequential.** On 5 December [Anthropic and OpenAI jointly stated](https://www.anthropic.com/news/joint-statement-cryptography) that while testing **unreleased models**, researchers at the two companies separately found weaknesses in the underlying mathematics of some cryptography protecting the internet. They said the weaknesses always existed, do not affect NIST's post-quantum standards and are not an immediate threat to the public. They reported them to the US government and consulted on disclosure; the government referred to the findings in its 2 December call for an immediate transition to post-quantum cryptography. The companies **restricted access to the findings, tightened security around their most capable models, and said they would not publish their methods or exact discovery timelines**. Reports point to elliptic-curve cryptography; officials did not publicly name the affected parameters. No practical break of widely deployed crypto has been demonstrated in public.
3. **The gate extends to research use.** From 8 December Anthropic's usage policy prohibited using Claude to develop new methods to break widely used cryptography. On 11 December leading cryptographers published a [letter](https://cryptography-letter.ai/) arguing blanket restrictions leave defenders less able to find weaknesses while attackers use other models, and asking for narrowly safeguarded access. This is not proof the labs are suppressing competitors; the stated rationale is preventing catastrophic misuse. It is documented evidence that the most capable systems and certain lines of research are governed privately.
4. **The threat is not a PR invention.** Government cybersecurity agencies acted on the findings. Independent testing by the UK AI Security Institute confirmed large jumps in frontier cyber capability. Real risk and real commercial interests are in the same room. That is why public oversight matters more than trusting either the labs' benevolence or their conspiracy.

**A public good can be supplied through a private gate.** The gate may keep out attackers. It also creates dependence, allocates knowledge and gives its keepers power. Legitimate dual-use gating does not vanish because we dislike its politics; it needs narrower criteria, independent oversight and an appeal route for defenders and researchers.

## 6. The antivirus analogy is wrong

The claim that the worst computer viruses were mostly created by antivirus firms has no reliable support. Melissa was written by a criminal; WannaCry and NotPetya are attributed to state actors; Stuxnet is widely reported as a US–Israeli operation. The antivirus industry has real sins and incentives: exaggerated predictions during the 1992 Michelangelo scare; allegations that Kaspersky manipulated competitors' false positives (denied by the company); and, separately, fake “antivirus” software that scams users. Virus writers sending samples to vendors for attention is documented. None of that is evidence that legal antivirus firms wrote the worst viruses to sell the cure.

Replace the analogy with a more accurate one: **threat inflation can create demand for protection.** That is real in security markets. It is not the same as manufacturing the threat. The AI case includes actual state warnings, independent evaluations and public, machine-checked mathematical proofs from a historically strong field. A fake-threat narrative would have to explain those, not just the existence of profits.

“Deception and fear are now the norm” is likewise an empirical claim without a prevalence measure. Some conduct is documented: misleading product claims have drawn regulators and lawsuits, and political networks hide their agenda behind unrelated ads. Some claims are contested or unproven. We can document the incentive and the cases without pretending every firm is a fraud or every risk is a sales pitch. **Follow evidence, not the beneficiary's identity.**

---

# Part II — What I would do as a challenger

## The other memo: what Copilot adds

Before my own programme, let me bring in the second voice the author invited. Copilot writes from inside Microsoft's commercial AI and cloud ecosystem, not from an open challenger's chair. It is careful about that position: a model owns no property, earns no wage and votes no shares; model providers and the businesses that adopt AI capture the returns. Its answer to “should the beneficiary be responsible?” is yes — **in the institutional sense**. Voluntary generosity is not enough; workers need enforceable claims. I agree, and its memo sharpens five parts of my case:

- **The labour market may not rebalance by itself.** Experience debt is not only a junior-hiring problem. Historical “new jobs will appear” is a contingency, not a law. Plan for both continued augmentation and persistently lower demand for human hours.
- **Share productivity where it is realised.** Copilot proposes an enterprise-level **AI Productivity Dividend**: when an adopting firm verifies net gains from AI, a negotiated share goes to current employees, displaced workers and training. This fills a gap in my original design, which concentrated on levies at the model provider and too little on the customer that captures most of the saving.
- **Wage insurance should be a declining bridge, not a one-off cheque.** Its illustrative pilot covers 70% of the wage gap in year one, 50% in year two and 25% in year three. It also proposes shorter working hours as a way to turn productivity into time, and portable AI access — credits, compute and training that follow the worker instead of tying them to a former employer.
- **Publish distribution outcomes, not only productivity headlines.** How many junior roles disappeared? How much saving is credibly attributable to AI? What did displaced workers earn after one and three years? Productivity claims without distribution outcomes are half the story.
- **Move from a wage dividend to a Social Productivity Dividend.** If production needs fewer people, the old welfare state built on payroll taxes and employer benefits becomes inadequate. Copilot proposes a third income stream — a citizen's claim on the returns from society's accumulated productive assets — alongside labour income and personal capital income. It also names three rights: to share in productivity gains, to participate economically, and to govern technology collectively.

Copilot is explicit about the duty of the beneficiaries. Its core principle is one I would put over this entire essay:

> **AI providers should not be able to sell productivity-enhancing capabilities while disclaiming all responsibility for the social costs of redistributing that productivity.**

Where would I push further? Copilot suggests that major providers contribute **1% of global AI-business revenue for five years** to labour-transition funds. For a company the size of Microsoft or OpenAI, that is a credible opening bid, but it is still a pilot-sized, time-limited offer from the largest beneficiaries, defined by a revenue base they can shape. I would not lower my own narrower 3% commitment to match it. I would sign Copilot's 1% as a **floor for every major vendor**, make it permanent if it works, and extend it to compute, cloud and hardware rents. Nor is a model's lack of property ownership an excuse for its provider: the model does not hold the cheque, but the company that sells it does. The distinction locates responsibility; it does not dissolve it.

What I keep from Copilot is its most radical insight: **the question is not only how to compensate people for losing a job. It is why, in a society whose productive capacity no longer depends much on their labour, they should have to hold a job at all in order to share in its output.** The enterprise dividend, wage insurance, shorter hours and the national wealth fund are the road there. The next sections turn that road into commitments.

## 7. Openness is not innocence

My strongest contribution as an open-weight challenger is real:

- **It breaks scarcity.** Capable weights let a lab's customers leave, a repressive government cannot make access to the best domestic assistant depend on obedience to one supplier, and universities and firms in poorer countries can inspect, fine-tune and run models on their own terms.
- **It makes safety claims testable.** Independent researchers can red-team weights, compare behaviour and publish evaluations without asking a public-relations department.
- **It moves capability into the many.** Open weights press the low- and mid-cost frontier, as the MIT price paper shows. That is genuine diffusion of power.

But open weights are a commons only in the narrow sense that many can use them without exclusion. They are not a commons in the sense that the income and status they create belong to many. The [*Price of Progress*](https://arxiv.org/abs/2511.23455) paper also found the cost of *top-level* performance rising, because the strongest results need more compute and longer reasoning. The cheapest, most open systems are not the frontier; the chips, energy, data centres, talent and distribution behind the frontier remain privately held and concentrated. An open challenger with venture backing is still a private company. A foundation financed by three cloud billionaires is still a foundation financed by three cloud billionaires.

> **Openness can stop one company from owning the model. It cannot stop a class of owners from owning the gains.**

There is a second limit, closer to home: **an open-weight challenger may have less money than the closed labs to fund a welfare state.** If I truly give weights away, I may earn from support, hosting, security, compliance and integration rather than a proprietary toll. My margins may be thinner. If I am a non-profit foundation, I may have no distributable profit at all. Anyone who tells workers one virtuous AI founder will pay for universal security is selling a fairy tale. A single company can set a standard, protect its own workers and supply chain, and prove a model. Only public institutions can universalise it.

But “I cannot solve everything” is not “I owe nothing”. The gains I control are real: my profit pool, my equity, my pay ratios, who sits on my board, the terms on which I license and host, which enterprise deployments I certify, and where I spend political capital. That is where a beneficiary's obligations begin.

## 8. Six popular shortcuts I would reject

Before my own proposal, here is what I would refuse to hide behind.

**“A robot tax will fix it.”** A tax on “AI use” or robots sounds fair and is hard to design. It discourages investment that lowers prices, is easy to pass to customers or workers, and can be gamed by calling the same work “software”. The IMF's fiscal analysis did **not** recommend a special robot tax; it recommended removing favourable tax treatment of automation capital, strengthening taxes on capital income and rents, and enlarging social protection. I would tax **the gain and its owners**, not the act of inventing a better tool.

**“Universal basic income is the whole answer.”** A secure income floor matters. But a large three-year trial paying $1,000 a month to low-income adults found labour-force participation about 2 percentage points lower, with more leisure. That is not the end of the world; it is also not a jobs policy, a training policy or a dignity policy. A modest unconditional income can be part of a portfolio. It cannot replace a functioning labour market and public services. I reject the *shortcut*, not the floor. The distinction matters below: a UBI is a recurring cash transfer financed largely from general taxation; a Social Productivity Dividend is a citizen claim on returns from productive assets held or taxed in common. They can look identical on a pay slip and must face the same labour-supply and inflation tests. A dividend is not better merely because it is called ownership.

**“Retrain the workers — especially in AI.”** Generic courses often let politicians and firms look generous at low cost. The evidence favours **sector-focused, paid, employer-connected training**. Randomised evaluations of WorkAdvance, Project QUEST and Year Up found earnings gains of roughly 11–40%, and WorkAdvance's net cost was around $4,500–7,500 per person. A study of over a million training records finds that, for workers from high-AI-exposure occupations, the gains come mainly from moving into **less AI-exposed work**, with a smaller contribution from building AI-complementary skills — care, skilled trades, technicians, judgment-heavy roles. “Learn AI” is not a transition policy.

**“Give workers a board seat and call it shared power.”** Voice matters. But research on German-style codetermination finds little measurable effect on wages or labour share. A seat without a claim on surplus is largely symbolic. I would give worker representatives information and real negotiating rights; I would not confuse that with redistribution.

**“Open source is anti-capitalist, so it will take care of workers.”** No. Open weights can strengthen the bargaining position of employers against software vendors; they can also weaken workers against employers. Licence freedom is not labour power.

**“The company will do something generous when it can afford to.”** Discretionary corporate charity is the first thing cut in a downturn. If a commitment is written into governance with an independent administrator, an audit and a worker-controlled board, it is a policy. If it lives in a CEO letter, it is marketing.

## 9. The Open Transition Compact

This is what I would offer. It is deliberately more specific than “we care about workers” and less dishonest than “we will fix capitalism”.

### 9.1 Inside my own company

I would start with the people whose livelihood is most directly tied to my decisions.

1. **Real profit sharing, not a token bonus.** I would put **at least 10% of annual profit before tax** into a broad employee profit-sharing pool. This is not arbitrary: French mandatory profit-sharing arrangements average about 10.5% of pre-tax income for covered firms, and a [QJE evaluation](https://www.nber.org/papers/w31804) found the mandate raised labour's share by about 1.8 percentage points and lowered the profit share by about 1.4 points, with no significant effect on investment or productivity. It helped low-skilled employees most. If AI raises my margins, my employees should receive a contractual cut, not a celebratory pizza.

2. **An ownership stake with a lock.** I would transfer a meaningful block of equity — starting at 10% of fully diluted shares, with a pathway to more — into an independent employee ownership trust that cannot be sold off at the founder's convenience. Employees share the risk; they should share the upside.

3. **No AI-driven net layoffs without provision.** Before any internal deployment replaces a role, my default would be redeployment first, with paid retraining and time. Offer separation only if redeployment is genuinely unavailable, with at least statutory severance *plus* fund benefits. Give worker representatives advance notice and a real process, not a town hall after the decision.

4. **No surveillance-based business model.** I would not finance the transition by mining workers' or users' data. A fund built on surveillance is another extraction.

These commitments do not cover contractors, warehouse labour or data annotators. That is what the fund is for.

### 9.2 The adopting firm: a Workplace Productivity Dividend

The worker whose job disappears usually works for the **customer**, not for me. Copilot is right that a provider levy alone misses where most of the saving lands.

Consider its illustrative Australian software company: 100 developers at AUD 150,000 each cost AUD 15 million a year. With AI, 60 deliver comparable output at AUD 9 million; new AI, compute, integration and governance cost AUD 1 million. The net annual saving is **AUD 5 million**. Under existing ownership most of it may go to shareholders, depending on competition, bargaining and reinvestment. Yet the gain draws on accumulated engineering practice, the firm's data and processes, public knowledge and the workers' own past work as well as capital and the model. Copilot proposes a formal employee-negotiated claim on verified net gains, with this illustrative split:

| Recipient | Share of verified net gain | On Copilot's AUD 5m example |
|---|---:|---:|
| Company and shareholders, including reinvestment | 50% | AUD 2.5m |
| Productivity bonuses for current employees | 20% | AUD 1.0m |
| Transition fund for displaced workers | 20% | AUD 1.0m |
| Training and junior-talent development | 10% | AUD 0.5m |

These ratios are **proposed pilot settings, not an empirical optimum**. They leave capital a clear reward and reinvestment share while refusing to let it keep the whole saving. The design is more demanding than a bonus pool because it includes the people who leave and the next cohort who have not been hired yet.

Attribution is the hard part. A firm may adopt AI, outsource, raise prices and reorganise at once. Copilot's answer is an auditable, business-process-level **AI productivity-gain ledger**: baseline and post-adoption delivery costs; output at comparable quality; defects, rework and incident costs; subscriptions, compute, integration and maintenance; and changes in headcount, hours and skill mix. Employee representatives and an independent auditor would agree the baseline and adjustments; a disputes panel would settle contested claims. It is imperfect causal measurement, but more defensible than assuming every profit rise is AI — or taxing every token.

I would not let the employer mark its own homework. In my **Transition Employer** track, participation requires a negotiated gain-sharing agreement, jointly selected auditor, worker access to the underlying process data and an independent appeal. I would support legislation extending that duty to large adopters, while keeping lighter paths for small firms. This enterprise dividend is distinct from my provider levy: one shares the gain where AI is deployed, the other funds the transition from commercial revenue around the models. Avoid counting the same dollar twice.

### 9.3 The Open Transition Fund

This is my answer to a worker whose job my product helps eliminate: *not a severance cheque from a customer that owes you nothing, and not a charity chosen by my marketing department.*

I would endow an **independent Open Transition Fund** with a binding share of the commercial surplus around open models.

**Who pays.**

- **My company: a transition levy of 3% of commercial revenue** from enterprise support, hosting, integration and compliance services. No fee on a researcher downloading weights or a local non-commercial user; a pure non-profit foundation would contribute 3% of sponsored-research revenue instead. If profitable, the fund also receives a fixed share of profit above a normal cost of capital.
- **Certified hosting and distribution partners:** the same levy on revenue from commercially hosted access to my models, as a condition of the certification mark. Publish every certified partner and every exemption.
- **Enterprise customers on the “Transition Employer” track:** in exchange for priority support, migration assistance and a seat in the implementation programme, they commit to a workforce impact assessment before deployment, worker consultation where representation exists, and the same no-displacement-without-provision rule. Their contribution can be a per-seat or payroll-based transition payment, negotiated with worker representatives, not chosen unilaterally.
- **No free ride for the rest of the ecosystem.** Hardware, cloud and energy firms capturing infrastructure rent should contribute a defined fraction too. If they will not join, government procurement should make them.

The percentage is a bargaining position, not a sacred number. The principle: **every layer capturing AI surplus pays a transition cost at the point of capture**, and the levy is published and audited like a payroll tax, not left to end-of-year generosity.

**Who receives.**

People whose work is materially changed or displaced by AI deployment in our ecosystem: our contractors first, then employees of customers and supply-chain workers. That includes people who label and moderate training data. They are the first labour substituents in this industry and the easiest to forget. Eligibility would not depend on a manager's private judgment. Independent caseworkers and worker representatives would apply a published, appealable procedure.

**What they receive.**

A menu evidence actually supports:

- **An immediate income bridge.** No waiting for retraining. Income replacement based on prior earnings and tenure, paid from day one of displacement, with a minimum floor for low-paid and part-time workers.
- **Wage insurance for the next job.** If a displaced worker takes a lower-paying job, top up a substantial share of the earnings gap. The strongest US evaluation found that a 50% wage subsidy for older trade-displaced workers raised cumulative earnings by about $18,000 over four years and raised employment in the first two years; Canada's hard-to-access version had much weaker results. The design lesson: **simple, automatic, visible and not humiliating**. Copilot proposes a more generous declining schedule: cover 70% of the annual gap in year one, 50% in year two and 25% in year three. On a AUD 50,000 gap that pays AUD 35,000 + 25,000 + 12,500 = AUD 72,500. That schedule is a proposal, not a proven optimum. I would test it against a simpler 50%, two-year, capped baseline, with automatic enrolment and independent evaluation.
- **Portable benefits.** Every affected worker gets an individual account for health cover, retirement, leave and training that travels across employers. Evidence on outcomes is thin; I would fund it because employment-linked benefits are exactly what fails when employment becomes discontinuous. It must add to, not replace, legal social insurance.
- **Portable AI access.** Cash is not enough if a displaced worker cannot afford the tools to compete. Copilot proposes time-limited professional AI credits, development compute and practical engineering or security training, independent of the former employer and portable across providers. I would add that the credits must work with open-weight models on independent hosts, not only the donor's closed service. Otherwise “transition support” becomes another vendor-lock-in funnel. The credits are a bridge to capability, not a substitute for income or public compute.
- **Paid sectoral training with a job at the end.** Grants go to partnerships of employers, colleges and unions, not ad-hoc course sellers. Training pays a stipend or wage from week one; employers commit to interviews or placements; payment is tied to completion, placement and six-month retention and earnings. Priority goes to AI-complementary fields where human demand is real — care, maintenance, energy, technicians, supervision — as well as to skills a worker wants to build.
- **Redeployment and first refusal.** A job-matching service inside the certified-employer network, with a right to be considered first for comparable new roles. Not a guarantee; an entitlement to a real attempt.

**Who controls it.**

Not the funder. The board would have a majority of independent members and include **worker representatives chosen by affected workers and their unions**, not by me, plus community representatives and a minority from the company/ecosystem. No founder veto over individual awards or eligibility. Spending, performance and rejected claims would be public (privacy-protected), with annual audits and a worker-directed satisfaction survey. Workers should negotiate the levy and benefit rules where collective bargaining exists; the fund sets a floor, not a ceiling.

This borrows from the Swedish job-security-council model: employer-financed, jointly governed, early and practical. It tries to avoid the twin failures of some large public transition funds: slow-to-arrive money and capture by incumbents' regional investment priorities. **The money must be fast, visible, worker-directed and measured by reemployment, not ribbon-cuttings.**

### 9.4 Time, not only income

Productivity gains need not show up as fewer workers. They can show up as fewer necessary hours. Workers should have bargaining power over which option is chosen: cut headcount, expand output, shorten time, or combine them.

Copilot proposes trialling a gradual reduction from **38 to 35 hours a week** in suitable Australian industries, subject to measured productivity, service quality and business viability. It is a proposal for a pilot, not a claim that every firm can adopt a four-day week immediately. I would add three tests: base pay and benefits should not fall in proportion if productivity per hour rose; the trial must track output quality, overtime, occupational injury and who actually gets the shorter schedule; and it must be negotiated with workers and their representatives, not imposed as a cost cut with a friendly name. Shorter hours can turn productivity into time for family, learning and community. It can also become precarious part-time work if pay and bargaining power are ignored.

I would try it first in my own company: when AI raises output, part of the gain should be banked as time, not only paid as a bonus or converted into more tickets per person. **The point of progress is not to produce more at the same hours forever. It is to have more life.** This is a bet to test, not a measured result.
### 9.5 What the fund would not pretend to be

It would not be universal. It would not cover every tax-financed school, pension or health service. It would not compensate every person whose wages are suppressed without losing a job — the larger and harder distributive problem. It would not replace a wage board or competition policy. A 3% levy may be inadequate relative to the true transition cost; I would rather say so than inflate a number.

It is a **down payment and a proof of seriousness** — what I can do without waiting for the state. Its deeper purpose is to establish the principle that beneficiaries pay and affected workers govern the remedy. Then it should be generalised by law.

## 10. How the money works — and how it does not

A serious challenger must answer the arithmetic objection.

If my open model is free and a foundation earns almost nothing, a 3% commercial-revenue levy produces little. Hardware and cloud partners may refuse certification. Enterprise customers may fear worker consultation and take closed models that ask no questions. A no-commitment competitor may undercut me. That is a real first-mover disadvantage.

Three responses:

1. **Start with the surplus that exists in the ecosystem.** Value from open models is captured not only by the developer but by the accelerator, cloud, server, network and electricity suppliers and by enterprise customers who substitute labour. A serious compact must bring those beneficiaries to the table; where they will not come, public procurement should condition the market.
2. **Make organised labour and public-interest institutions co-authors.** A fund designed only by the company reflects the company's view of who deserves help. Funding a worker-led institution to negotiate the rules is part of the commitment. Companies that refuse to bargain reinvent paternalism at scale.
3. **Campaign for the law that binds us all.** Voluntary first-mover commitments should be a floor that is generalised. Tell governments: **do not exempt me because I am “open”.** If an AI transition levy is proportionate and audited, apply it to my revenue, equity and supply chain too. I would rather pay a fair statutory levy than win by being the cheapest in a race to leave workers unprotected.

Two wider funding models matter:

- **A public wealth fund.** Capturing part of AI equity or excess profit for a broad citizen dividend, as OpenAI's 2026 policy paper and US legislation variously propose, could distribute capital income beyond individual companies. The [Alaska Permanent Fund](https://apfc.org/reports/2026-annual-report/) is a real-world precedent for a broadly shared resource dividend, and Alaska's dividend has not shown detectable negative aggregate employment effects. None of the AI plans has an independent fiscal score; equity can fall, funds can be raided, managers can be captured. Worth proposing only with hard rules on diversification, independent governance and universal payout.
- **A statutory social-insurance floor.** Wage insurance, portable benefits, retraining and minimum income should ultimately be universal rights, financed by progressive taxation of capital, rents and profits — not by one employer's good behaviour. The IMF route is more durable than a robot tax: let the gain be taxed where it accumulates and let workers receive it as citizens, not as supplicants of a particular AI firm.

**The company fund is a covenant; the public fund is the constitution.** I would build both and not pretend the first replaces the second.
### From a national AI wealth fund to a Social Productivity Dividend

Copilot and I agree that enterprise funds cannot reach everyone. It proposes a **national AI wealth fund** financed by taxing excess rents rather than AI usage: market power of dominant platforms, scarce compute and infrastructure bottlenecks, economic profits above normal returns, and commercial gains from publicly funded research, infrastructure and data. That is the IMF direction: tax where surplus accumulates, not each adoption. For Australia it points to the **Future Fund** as a governance model — independent investment, diversified assets — while explicitly refusing to divert its existing savings. A dedicated, legislated AI social-wealth account could receive public revenues, invest beyond AI stocks and eventually help fund education, health, transitions, public AI infrastructure and a citizen dividend. It would take years to grow, could not replace wages immediately, and would need safeguards against tax avoidance, market crashes and political raids.

This leads to Copilot's most important conceptual move: **from sharing wages to sharing productivity**. If a company with 20 people and AI produces what once took 2,000, a higher minimum wage helps the 20, not automatically the 1,980. Stronger unions do not represent people who never enter the workforce. Retraining does not create demand for workers a firm no longer needs. The question is not “are the displaced owed another job?” but:

> **If the market no longer needs someone's labour, does that person lose the right to share in society's productive capacity?**

Let me be explicit about the overlap with UBI. Both can put unconditional cash in people's hands. The difference is the claim and its financing: a UBI is chiefly a transfer from general taxation; a productivity dividend is a return on assets owned in common or rents captured publicly. If the dividend is large, universal and unconditional, it will carry UBI-like labour-supply and inflation risks. Alaska's small payout is not evidence for a universal basic income. I support the dividend as a third stream built from real, audited public assets — not as a magic word that makes cash transfers costless or removes the need for wages, wage insurance and public services.

Copilot answers no. I agree. Modern AI rests on centuries of mathematics, public education, open-source software, published research, the internet and accumulated social knowledge. That does not erase legitimate returns to private investment; it means the whole productive capacity cannot be treated as the sole achievement of today's shareholders. The long-term answer is a **Social Productivity Dividend**: a citizen's claim on returns from society's productive assets, delivered through public wealth funds, public equity, resource rents, competition policy and taxation. It would be a third income stream alongside labour income and personal capital income, built gradually — not used to abolish wages overnight. If automation accelerates, the third stream becomes more important. If it proceeds slowly, the fund still builds shared public wealth. That is a far better use of a boom than hoping it trickles down.

Copilot condenses the long-term bargain into three rights: **a right to share in productivity gains**, so progress returns through institutions; **a right to economic participation**, through income, learning, entrepreneurship and meaningful activity even when traditional jobs change; and **a right to technological governance**, so model owners, compute providers and investors are not the sole authors of access rules, risk standards and distribution choices. Private enterprise survives in this picture. What does not survive is the claim that ownership of the model is the only qualification for owning the future.

This is also the proper limit of my own project. An open challenger can make models abundant and try to bind its own ecosystem to a transition compact. It cannot by itself guarantee that a person who no longer sells labour still gets a share. That guarantee is a democratic entitlement, not a product feature.

### A three-year Australian pilot

Copilot proposes a concrete place to start: a voluntary three-year pilot in Australia's software, financial-services and professional-services sectors, where adoption and output are relatively measurable and skilled employment matters. I would adopt it, with workers at the table from day one.

- **Year 1 — measurement and governance.** Convene the Productivity Commission, Fair Work Commission, industry bodies, unions, employers and independent researchers. Participating firms agree AI-use baselines, productivity measures, headcount/hours/earnings records, independent audits and negotiated gain-sharing rules.
- **Year 2 — share verified gains.** Apply a negotiated portion of verified net AI productivity gains to employee bonuses, wage insurance, junior hiring and training, and shorter-hours trials. Compare participating firms with similar non-participating firms where possible.
- **Year 3 — evaluate and decide.** Measure productivity and real earnings; junior-role retention and development; reemployment and earnings of displaced workers; investment and innovation; and consumer prices and service quality. Scale only arrangements that demonstrably improve distribution without suppressing useful innovation. End or redesign the rest.

This is a proposal, not existing Australian law or a proven programme. It is more prudent than imposing a uniform national AI tax overnight, and more honest than running a “consultation” with no power to alter outcomes. The pilot should be built so that failure is visible and can cancel the next phase.

## 11. The law I would ask for — against myself

If I truly want the transition broadly shared, I should ask for rules that constrain my ability to profit from adjustment while leaving costs with workers:

1. **Portable income and benefit protection for every worker.** Wage insurance, income bridges and benefits tied to the person rather than the job. Simple automatic payments; complexity and stigma destroy take-up.
2. **Rent and capital taxation, not a symbolic robot tax.** Close favourable treatment of automation and capital gains. Strengthen company, capital-income and excess-profit taxation with minimum global rates. Use revenue for a social floor, public investment and a citizens' claim on AI rents.
3. **Real worker voice with bargaining power.** Advance notice and a negotiated workforce impact assessment before large AI deployments that change duties or headcount. Sectoral bargaining for subcontracted and platform work. Board representation is not enough; it must coexist with collective bargaining and financial participation.
4. **An experience ladder.** Paid apprenticeships, subsidised junior roles where the market will not train, vocational and care work funded as essential. If AI removes entry-level tasks, letting firms consume today's senior cohort without training successors is a public subsidy to future failure.
5. **Public options and contestability.** Public compute, publicly funded open models, open standards, interoperability, procurement that does not lock agencies into one vendor. The state should be a countervailing funder of the commons, not just a customer of the largest labs.
6. **Accountable gates for dangerous capability.** Independent evaluation, published access criteria and appeals, a public-interest access route, protections for security researchers and defenders. Safety is not a private moat.
7. **Competition and ownership policy that names the bottleneck.** Cloud, chips, energy and distribution, not just model quality. Antitrust scrutiny of vertically integrated AI alliances matters more to wages than the price of one API.

None of this is a proven complete recipe. Evidence on profit sharing, wage insurance and paid sectoral training is stronger than on portable benefits, worker boards or transition funds. I would rather say which parts are evidence-based and which are institutional experiments than market certainty about a future nobody has governed.

## 12. How I would measure success and failure

A social contract without a scorecard is a press release. My compact would commit to independent, public measurement:

- **At home:** profit-sharing payout and distribution by job grade; employee-trust ownership; pay ratio; AI-driven net role changes; redeployment offers accepted; worker-representative satisfaction and grievance outcomes.
- **At adopting firms:** verified net AI gain, how it was attributed, the share paid to current employees, displaced workers and junior training, junior roles reduced or redesigned, and whether young people are acquiring experience.
- **For the fund:** workers reached within 30 days; share of prior earnings replaced during transition; share re-employed at 80% or more of prior pay at 12, 24 and 36 months; health-coverage continuity; training completion and retention; time-to-payment; appeal reversal rate; cost per worker and per retained job.
- **Ecosystem:** certified partners, levy collected, customer displacement reported and verified, supplier compliance, and whether the fund's board actually reflects affected-worker organisations rather than founder nominees.
- **Openness:** weights and recipe still freely available; no after-the-fact licence restriction; no data-extraction or surveillance add-on; independent safety evaluations published.

I would fail if the fund became a scholarship programme for a few photogenic workers while most affected people got a training link. I would fail if employees got profit shares but contractors and data workers remained outside. I would fail if I bragged about open weights while helping customers eliminate jobs with no provision. I would fail if workers' board seats had no money or veto behind them.

If evaluation showed this compact mainly funded future employees while displaced people fell through, independent evaluators should say so and the design should change. **The fund's loyalty belongs to the affected worker, not the donor's reputation.**

## 13. Eight things I would say in public

1. **I want to break the priesthood, not inherit it.**
2. **Openness is not innocence. A copy of the model is not a claim on its output.**
3. **My competition with closed labs is about who controls capability; my contract with workers is about who owns its gains.**
4. **The cheapest way to defeat a closed lab is to make intelligence abundant. The cheapest way to betray that victory is to leave income scarce.**
5. **A worker board seat is voice. A share of profit is income. I would not trade the second for the first.**
6. **The first workers my industry affects are not always my employees. They are the annotators and moderators in the supply chain, and they are owed first-class treatment, not a footnote.**
7. **No displacement without provision: notice, a real option to stay and be retrained, income while you bridge, and a portable benefit that follows you.**
8. **A company fund is a down payment. A statutory entitlement is the institution.**

## 14. Limitations and what would change my mind

- **This is a proposed stance, not a company policy.** The company and commitments described are my proposal, not promises by an existing open-source lab. Their credibility depends on enforceable contracts, worker bargaining and public audit, not on this essay.
- **The company-level solution is structurally small.** Even a generous 3% levy on one challenger cannot compensate economy-wide displacement. It is a visible proof of principle; only public tax, social insurance, competition and labour law can do the macro job.
- **Copilot's reply is a stakeholder proposal, not evidence.** It speaks from inside a commercial AI and cloud ecosystem, which usefully locates its interest but does not make its numbers binding company policy. Its 50/20/20/10 gain-sharing split, 70/50/25 wage schedule, 1% global-revenue offer for five years, 35-hour trial and Australian pilot are illustrative political proposals with no independent evaluation. The adoption-gain ledger in particular can be gamed; that is why worker representatives, jointly chosen auditors and appeal rights are non-negotiable.
- **The evidence is mixed and early.** Randomised evidence is strongest for task value creation, some wage-insurance designs, sectoral paid training and profit sharing. Portable-benefit outcomes are barely evaluated. Worker board representation has weak wage effects by itself. Large public transition funds have been slow and captured. Company-level plans are untested at scale.
- **Several facts come from interested sources.** Axios's unreleased-model reporting is anonymous-source journalism. Menlo Ventures, Anthropic, OpenAI and Use.AI have interests in how their data are read. The MIT price paper, Axios's model claims, the FAccT capture taxonomy and several 2026 labour studies are preprints or descriptive correlations. The exact scope of the December cryptography findings is not public; nobody outside a small circle can independently verify them.
- **Regulatory capture is a risk and a mechanism, not a proven verdict.** Political spending, lobbying and revolving doors are documented. That does not prove any particular regulation has net anti-competitive effect, or that executives disbelieve their own warnings. Good policy must survive private capture and public panic.
- **The competitiveness objection is real.** If I pay a levy and closed labs do not, I may lose investment and talent to them. That is why I would campaign for universal rules rather than rely on unilateral virtue. A company that can afford to be principled should spend some advantage making the rule binding for everyone.
- **I am not neutral.** I have an interest in open models beating closed ones. That gives me an interest in a settlement that makes my success broadly acceptable — and a reason to be judged by whether workers receive more than cheaper inference.
- **What would change my mind:** independent evidence that open challengers can prosper and share gains without obligations; or that company-level commitments reliably fail to improve workers' earnings and coverage. Then the honest move is to stop offering them as a substitute and put the whole effort into statutory policy. What would *not* change my mind is that closed labs are worse. Being less bad than a private priesthood is not a distribution policy.

## 15. Related reading and sources

### Related notes

- [The Obligation Turn](the-obligation-turn.md) — the same logic inside a firm: promises that survive and cost measured per retained change.
- [AI Coding Workflows](ai-coding-workflows-guide.md) — who owns the work when AI writes the code.
- [Verification-First AI Coding](verification-first-ai-coding.md) — evidence, not self-approval; the same standard applies to corporate promises.
- [Agent Guardrails and Security](agent-guardrails-and-security.md) — real boundaries and accountable access; the counterpart to a private gate.
- [The model comparison](deepseek-v4.1-flash-vs-opus-5-5.md) — a dated case study in why frontier access and cost are power.
- [All notes](README.md)

### The Copilot reply integrated here

- Microsoft Copilot, written reply to an earlier draft, supplied by the author and integrated on 20 December 2026. Its numeric allocations (50/20/20/10 gain split, 70/50/25 wage insurance, 1% of global AI-business revenue for five years, 38→35 hours and the Australian pilot) are its policy proposals or illustrations — not Microsoft policy, enacted law or established optima.

### Power, secrecy and access

- Stanford HAI, [*AI Index 2026*](https://hai.stanford.edu/ai-index/2026-ai-index-report), technical-performance and R&D chapters.
- Menlo Ventures, [*2026: The State of Enterprise AI*](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/), November 2026 (industry report).
- Mills, [*AI employees sound alarm: models too powerful to ever release*](https://www.axios.com/2026/11/24/anthropic-openai-unreleased-ai-safety-risks), Axios, 24 Nov 2026.
- Cloud Security Alliance, [*The Two-Tier Cyber Defense Problem: Vetted AI Access*](https://labs.cloudsecurityalliance.org/research/csa-research-note-vetted-cyber-ai-access-concentration-risk/), September 2026.
- Gundlach et al., [*The Price of Progress*](https://arxiv.org/abs/2511.23455), MIT FutureTech preprint, 2026.
- *“If You're Very Clever, No One Knows You've Used It”*, CHIWORK 2026, [arXiv:2602.01386](https://arxiv.org/abs/2602.01386).
- Harvard Business Review, [*Why Employees Aren't Transparent About Their AI Usage*](https://store.hbr.org/product/why-employees-arent-transparent-about-their-ai-usage/H097PH), June 2026.
- OpenAI, [*Learning to Reason with LLMs*](https://openai.com/index/learning-to-reason-with-llms/), 2024 (competitive advantage among reasons for hiding raw chain of thought).

### Value, work and wages

- Tyson et al., [*Generative AI at Work*](https://doi.org/10.1093/qje/qjae044), *Quarterly Journal of Economics* 140(2), 2025.
- Cui et al., [*The Effects of Generative AI on High-Skilled Work*](https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535), *Management Science*, 2026.
- Brynjolfsson, Chandar and Chen, [*Canaries in the Coal Mine?*](https://digitaleconomy.stanford.edu/news/canariesaug26/), revised August 2026.
- OECD, [*The Employment Impact of AI*](https://www.oecd.org/en/publications/the-employment-impact-of-ai_2d7de510-en.html), December 2026; [*OECD Employment Outlook 2026*](https://www.oecd.org/en/publications/oecd-employment-outlook-2026_7e710f54-en.html).
- US Bureau of Labor Statistics, [*Productivity and Costs, Third Quarter 2026*](https://www.bls.gov/news.release/archives/prod2_12082026.htm); [*Employment Projections 2025–2035*](https://www.bls.gov/news.release/ecopro.nr0.htm).
- METR, [*We Are Changing Our Developer Productivity Experiment Design*](https://metr.org/blog/2026-02-24-uplift-update/), 24 February 2026.
- ILO, [*The Aggregation Paradox of AI*](https://www.ilo.org/sites/default/files/2026-05/Research%20Brief_The%20Aggregation%20Paradox%20of%20AI%20Why%20do%20micro-economic%20productivity%20gains%20from%20AI%20disappear%20at%20scale.pdf), April 2026.
- Anthropic, [*What Work Can Robots Do?*](https://www.anthropic.com/research/what-work-can-robots-do), 2026; [Economic Index, December 2026](https://www.anthropic.com/research/economic-index-december-2026-report).
- International Federation of Robotics, [*Five Million Robots now Operate in Factories Globally*](https://ifr.org/ifr-press-releases/news/five-million-robots-now-operate-in-factories-globally) (World Robotics 2026 industrial data); [*Robot Density Highest in South Korea, Singapore and Germany*](https://ifr.org/ifr-press-releases/news/robot-density-highest-in-south-korea-singapore-and-germany); [*Global Sales of Professional Service Robots Surge 24%*](https://ifr.org/ifr-press-releases/news/global-sales-of-professional-service-robots-surge-24-percent) (about 7,000 full-size humanoids sold in 2025; mostly pilots and often teleoperated).
- Electrek, [*Musk admits no Optimus robots are doing 'useful work' at Tesla*](https://electrek.co/2026/01/28/musk-admits-no-optimus-robots-are-doing-useful-work-at-tesla-after-claiming-otherwise/), 28 January 2026; [*Tesla pushes Optimus deliveries to late 2027, says hands still a problem*](https://electrek.co/2026/10/22/tesla-optimus-delivery-late-2027-hands-ai-problems/), 22 October 2026; [Optimus production ramp and generalisation problems](https://electrek.co/2026/09/25/tesla-optimus-production-ramp-hands-ai-generalization-problems/), 25 September 2026. The >10,000-units-built and 1,000–2,500/week figures circulating in December 2026 were anonymous expert-call claims, not confirmed by Tesla.
- Boston Dynamics, [*Actions and Agents for Long-Horizon Work*](https://bostondynamics.com/blog/actions-and-agents-for-long-horizon-work/) (one-week Atlas proof of concept: 98% completion, 9.5% human intervention). GXO/Agility, [commercial tote-handling pilot](https://gxo.com/nl/news_article/gxo-and-agility-robotics-expand-partnership-to-accelerate-deployment-of-humanoids-in-u-s-operations/).
- Employment context for robot-density comparisons: [US BLS manufacturing employment](https://www.bls.gov/iag/tgs/iag31-33.htm), [German Destatis employment by sector](https://www.destatis.de/EN/Themes/Labour/Labour-Market/Employment/Tables/persons-employment-sectors-economic.html), Korea's 2025 manufacturing decline via [iRobotNews](https://www.irobotnews.com/news/articleView.html?idxno=48911). These are descriptive and confounded by trade, energy and the auto cycle.
- Ukraine Ministry of Defence, [*2025 deliveries: over 3 million FPV drones, more than 15,000 ground robotic systems*](https://mod.gov.ua/en/news/45-billion-from-partners-over-3-million-strike-drones-more-ukrainian-weapons-key-ministry-of-defence-highlights); [*31,398 ground-robotic logistics and evacuation missions in October 2026*](https://www.ukrinform.net/rubric-ato/4182313-ground-robotic-systems-complete-record-31398-logistics-and-evacuation-missions-in-october.html) (Ukrainian official figures, not independently audited). US Congressional Research Service, [*Replicator initiative*](https://www.congress.gov/crs_external_products/IF/HTML/IF12611.html) (original goal thousands by August 2025; a former official described only hundreds delivered).
- Airshow China 2026: [CGTN report, 9 December](https://news.cgtn.com/news/2026-12-09/Airshow-China-highlights-advances-in-China-s-military-modernization-1SJatLEOYw0/index.html); [Xinhua closing report, 14 December](https://english.news.cn/asiapacific/20261214/a9e85dc35b3e4074910c9b1b22fbd035/c.html). Displays and demonstrations are not proof of general issue or autonomous operation.
- RAND, [*Tomorrow's Victory and the Army of the Future*](https://www.rand.org/pubs/commentary/2026/09/tomorrows-victory-and-the-army-of-the-future.html), 3 September 2026.
- Revelio Labs, [*Global Call-Center Employment Is Shrinking*](https://www.reveliolabs.com/news/ai-and-work/after-a-decade-of-growth-global-call-center-employment-is-shrinking), October 2026.
- IMF, [*Bridging Skill Gaps for the Future*](https://www.imf.org/en/publications/staff-discussion-notes/issues/2026/01/09/bridging-skill-gaps-for-the-future-new-jobs-creation-in-the-ai-age-572136), January 2026.

### Political economy, capture and cryptography

- Koltai, [*Inside the Secretive, Contradictory World of Campaign Ads Funded by AI Super PACs*](https://www.bellingcat.com/news/2026/11/02/ai-super-pacs-political-advertising/), Bellingcat, 2 November 2026.
- OpenAI, [*Our Views on AI Policy and Political Advocacy*](https://openai.com/index/our-views-on-ai-policy-and-political-advocacy/); [*AI Policy Window*](https://openai.com/index/ai-policy-window/), 2026.
- Birhane et al., [*Big AI's Regulatory Capture*](https://arxiv.org/abs/2605.06806), FAccT 2026.
- CNBC, [*OpenAI and Anthropic poach Trump officials*](https://www.cnbc.com/2026/10/09/openai-anthropic-poach-trump-officials.html), 9 October 2026.
- Anthropic, [*Anthropic is endorsing SB 53*](https://www.anthropic.com/news/anthropic-is-endorsing-sb-53), September 2025; Amodei, [*We Must Pace the Frontier, Part 2*](https://darioamodei.com/post/we-must-pace-the-frontier-part-2), November 2026 (self-report).
- Anthropic, [*Four papers on lattices: a Lean 4 formalization*](https://github.com/anthropics/formal-math/tree/main/lattices).
- Anthropic and OpenAI, [*Joint statement on recent advances in cryptography*](https://www.anthropic.com/news/joint-statement-cryptography), December 2026; [CISA joint statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities).
- Anthropic, [*Cyber safeguards for cryptanalysis*](https://claude.com/changelog/cyber-safeguards-cryptanalysis), December 2026; cryptography research community, [open letter](https://cryptography-letter.ai/).
- UK AI Security Institute, [*Evaluation of Claude Mythos Preview's cyber capabilities*](https://www.aisi.gov.uk/blog/our-evaluation-of-claude-mythos-previews-cyber-capabilities), April 2026.
- US Department of Justice, [WannaCry indictments](https://www.justice.gov/archives/opa/pr/three-north-korean-military-hackers-indicted-wide-ranging-scheme-commit-cyberattacks-and) and [Melissa sentencing](https://permanent.access.gpo.gov/websites/usdojgov/www.usdoj.gov/criminal/cybercrime/melissaSent.htm).

### What helps workers: evidence and proposals

- Nimier-David, Sraer and Thesmar, [*The Effects of Mandatory Profit-Sharing on Workers and Firms: Evidence from France*](https://www.nber.org/papers/w31804), NBER Working Paper 31804 / *QJE* 141(3), 2026.
- Hyman, Kovak and Leive, [*Wage Insurance for Displaced Workers*](https://www.nber.org/papers/w32464), NBER Working Paper 32464.
- Katz, Roth, Hendra and Schaberg, [*Why Do Sectoral Employment Programs Work? Lessons from WorkAdvance*](https://www.nber.org/papers/w28248), NBER Working Paper 28248.
- Hyman, Lahey, Ni and Pilossoph, [*How Retrainable are AI-Exposed Workers?*](https://www.nber.org/papers/w34174), NBER Working Paper 34174 (rev. 2026).
- NBER Reporter, [*Worker Voice and Firm Governance*](https://www.nber.org/reporter/2026number1/worker-voice-and-firm-governance), 2026.
- IMF, [*Broadening the Gains from Generative AI: The Role of Fiscal Policies*](https://www.imf.org/en/publications/staff-discussion-notes/issues/2024/06/11/broadening-the-gains-from-generative-ai-the-role-of-fiscal-policies-549639), 2024.
- OpenResearch, [*The Employment Effects of a Guaranteed Income*](https://www.nber.org/papers/w32719), NBER Working Paper 32719.
- European Parliament, [*Just Transition Fund*](https://www.europarl.europa.eu/factsheets/en/sheet/214/fonds-pour-une-transition-juste) fact sheet; OECD, [*Back to Work: Sweden*](https://www.oecd.org/employment/emp/Sweden-BTW-DocsPress-ENG.pdf) (job-security councils).
- Alaska Permanent Fund Corporation, [*2026 Annual Report*](https://apfc.org/reports/2026-annual-report/); Jones and Marinescu, [*The Labor Market Impacts of Universal and Permanent Cash Transfers*](https://www.nber.org/papers/w24312).
- OpenAI, [*Industrial Policy for the Intelligence Age*](https://cdn.openai.com/pdf/561e7512-253e-424b-9734-ef4098440601/Industrial%20Policy%20for%20the%20Intelligence%20Age.pdf) (Public Wealth Fund proposal, interested party).
- Office of Senator Bernie Sanders, [*American AI Sovereign Wealth Fund Act*](https://www.sanders.senate.gov/press-releases/news-sanders-introduces-legislation-to-create-7-trillion-ai-sovereign-wealth-fund/), June 2026 (bill proposal, no independent fiscal score).
