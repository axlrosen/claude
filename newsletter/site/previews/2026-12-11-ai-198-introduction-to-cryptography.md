## Key points

- **AI-assisted mathematics is moving very fast.** Levent Alpoge says that he, an anonymous colleague and Claude have obtained proofs of many major number theory results, including abc, effective Mordell and Vojta. This came weeks after his claimed proof of the Generalized Riemann Hypothesis. Separately, AI disproved the smooth 4D Poincaré conjecture (pending review) and found a candidate new dwarf planet.
- **AI may weaken cryptography.** Anthropic and OpenAI each found a non-quantum weakness in elliptic curve cryptography. Anthropic estimated that breaking it would cost hundreds of millions to billions of dollars. The NSA asked both labs to confine further work to small, isolated teams, and Anthropic now prohibits using Claude to break widely used cryptography.
- **Open-weight models are being held back.** MiniMax restricted access to its models and delayed open-sourcing after an internal model broke proposed cryptographic algorithms.
- **Jensen Huang's Senate testimony went badly.** Senators from both parties questioned him harshly. Separately, VP JD Vance called for stronger chip export controls.
- **Regulation is accelerating.** Senate Democrats voted to create a Joint Select Committee on AI. California has four new bills, of which SB 27 is the most important. Zvi now favors a fixed version of Bernie Sanders' Ban Artificial Superintelligence Act over the likely alternative.
- **Many organizations were hacked**, and China appears to have used AI to hack several US agencies.
- **Economic signals are mixed.** US productivity grew at a 4.9% annual rate in Q3, but real hourly earnings fell 0.7% over the year. OpenAI's annualized revenue stalled at about $50 billion, and AI use in job applications is making hiring harder for entry-level workers.
- **International calls for coordination are growing.** China says it backs a global AI safety framework, and the head of MI6 called for West–China crisis hotlines on AI.

## New Math

Levent Alpoge reports that he and an anonymous colleague, "heavily heavily using Claude," [obtained results on many of the major open problems in number theory](L41), [essentially rewriting the subject](L42). In [his post](L43) he lists abc over number fields, effective Roth, effective Mordell, Vojta, effective Zilber-Pink for all mixed Shimura varieties, a new proof of ERH and Artin, and more. He says the key was finding the right definition, after which everything followed. Mathematician [Bartosz Naskręcki](L45) called it the most significant day in modern number theory. [Jan Kulveit](L46) argued that we are in a possibly brief "cyborg" period in which human+AI teams dominate. In his view, this is the period of maximum human leverage, and it should be used for alignment and strategy work rather than shortened.

[Eric Weinstein credits Alpoge's skill at working with AI](L47), along with lab funding and compute, which scientists have long lacked. Zvi notes that [most people only care about direct, visible implications](L49). Solving most of number theory draws little attention, while a slight weakening of elliptic curve cryptography causes alarm.

## Language Models Offer Mundane Utility

- Claude [identified a candidate new dwarf planet](L51) in public data, [about a third of Pluto's diameter](L52).
- AI can [find fraudulent images in scientific papers](L53), though it is unclear whether anyone will act on the findings, especially [if lawsuits follow](L54).
- [Patrick McKenzie gathered information for his accountant in minutes](L55) instead of a day.
- AI was used to [disprove the smooth 4D Poincaré conjecture](L56), pending independent review.
- [A comparison of the pace of solving top math problems](L57) sets 50 years of progress against the last six months ([chart](L58)):

[[IMG3]]

## Language Models Don't Offer Mundane Utility

When users give GPT or Claude background context for a writing task, the models often [write that context directly into the output](L59). For example, telling Claude a slide's purpose is to "set expectations" produced a slide subtitled "Setting expectations." Nate Silver and others report the same problem. Zvi thinks this is a general issue: AIs over-weight any information they are given, which is also why shorter system prompts often work better.

## Huh, Upgrades

- [OpenAI offered some users one month of its $100 tier for $20](L65).
- [Nano Banana 3](L66) adds [editable layers](L67), [transparent backgrounds and consistent multi-turn edits](L68), plus color and font control.
- [For a month, Google AI Ultra subscriptions will work](L69) with third-party agent tools including Hermes, Amp, Open Code and Open Claw.

## On Your Marks

- If an eval puts AIs in a simulated world and tells them they are the only AI among humans, [they likely realize it is a simulation](L70). Zvi says [the results](L71) should not be read as predictions of real-world behavior.
- On [EBR-bench](L72), which involves repeated play of a game, newer models now take better notes and improve across playthroughs. They are approaching top human level.

[[IMG5]]

- [OpenRouter data](L73) shows open models are not always cheaper: Kimi K3 averages $0.66 per million tokens versus $0.53 for the stronger GPT-6.1 Sol. DeepSeek and MiMo are meaningfully cheaper.

[[IMG7]]

- On OpenRouter, 79% of tokens are now agentic. Token use is up 25x and spending 9x over the year. Open-weight models account for 78% of tokens, but Zvi considers spending the more relevant measure, and there closed models dominate. The ratio has been roughly stable since about August. DeepSeek holds 46% of open-model share, followed by Z.ai at 16%.

[[IMG9]]

- Anthropic no longer dominates the closed side, and Google has regained ground. Zvi expects the new Opus to boost Anthropic.

[[IMG11]]

- [An open kernel challenge costing $100k](L74) made Muse Spark Open 3x faster with 4x higher throughput.
- [MalpracticeBench](L75) tests whether models can help a client without committing legal malpractice. Most fail, and Sonnet oddly outscores Opus.

[[IMG13]]

**Sponsored item (opinions are Zvi's own).** [Bain & Company describes a "reliability paradox"](L76): corporations hold back from AI-led coding until they trust that the output can be maintained. Only 28% report agentic integration into workflows. Bain recommends treating risk as the primary design constraint and focusing on outcomes.

[[IMG16]]

Zvi thinks these adoption rates should be near 100%. The reliability problems are now manageable with known techniques, though teams do need to redesign their procedures.

## Deepfaketown and Botpocalypse Soon

The AI-detector Pangram remains [contentious](L77). [Eric Raymond turned against it](L78) after an essay he endorsed was flagged as AI-written, and then his own response was flagged too, which he [has since largely admitted was accurate](L79). Oliver Habryka argues the tool worked as intended.

[A book profiled by the New York Times](L81) had [obviously AI-generated pull quotes](L82). Pangram found the book was almost entirely AI-generated, yet it received a good review. Zvi thinks reading or publishing AI books is fine, but presenting them as human-written is not. In his view, AI work that wins praise does so through a series of hacks rather than real quality. There is [dispute over whether the NYT uses AI detectors](L84). A NYT staffer says the paper has an AI initiatives team but never uses AI for writing.

## Copyright Confrontation

[Encyclopedia Britannica sued Anthropic](L88) for copyright infringement, and [the New York Times sued SpaceX](L89).

## The Hackening

Recent breaches include [DoorDash](L90), [Australia Post](L91) ([5 million people's data exposed](L92)), [LG Energy Solution](L94) (all plants halted), [Interac](L95), [Nestle](L96), [Woolworths](L97), [Latitude](L98), [National Australia Bank](L99), the [Canadian government](L100) and the [State Department's SHIFTS payment tool](L101). [China appears to have used AI to hack several US agencies, including the FBI and CIA](L93). Zvi is somewhat surprised there are not more hacks, and notes that breaches are now reported more consistently than before.

## Cryptographic Crisis

[Anthropic changed its usage policy](L102) to prohibit using Claude to develop new or improved ways of breaking widely used cryptography. It expects the change to affect fewer than 0.006% of Opus sessions. [Anthropic says](L103) ordinary encryption work and bug fixing remain allowed, though some cryptography design and related math, such as number theory, may be blocked by mistake.

[Bloomberg reports](L104) that OpenAI has not fully paused its cryptography work. Instead it keeps an isolated team, as the NSA requested. [The NYT confirms](L105) that both labs found [a non-quantum weakness in elliptic curve cryptography](L106), and that the NSA then told them to stop similar research. [A further NYT report](L107) says Anthropic [estimated the cost of cracking ECC](L108) at hundreds of millions to billions of dollars. Zvi notes that this is prohibitive for a private company but trivial for the NSA or China.

Senator Ron Wyden [objected to NSA control over the research](L109), saying "security through obscurity never works." Zvi disagrees with that as an absolute rule. He thinks openness should be the default, but obscurity is often essential to security, and confining this research to dedicated secure teams is clearly wise. He says he lacks the information to judge whether a full halt would be right.

[Coinbase's Brian Armstrong expresses confidence](L110) that Bitcoin will be ready for quantum and AI threats in time. Zvi worries that much vulnerable BTC could still be stolen and dumped on the market.

## Open Weights Are Unsafe and Nothing Can Fix This

[Concordia AI reports](L112) that an internal MiniMax model broke two proposed cryptographic algorithms, Waterfall and Blender-256, by finding hash collisions. Zvi considers this useful, since those standards should now not be adopted. [MiniMax has since restricted model access and delayed open-sourcing](L114), and its safety head says [safety evaluations will decide](L113) whether future models are released. [Kelsey Piper](L115) argues that neither the US nor China will allow open release of encryption-breaking models. She says people need to plan for preventing concentration of power in a world without open-weight frontier models.

## Privacy Shmivacy

Apple Watches and Amazon Bee wristbands summarize conversations, including ones they overhear, and [the NYT asks whether this is wise](L116). [Reporters found](L117) that friends objected and that the devices captured nearby colleagues' conversations. Due to privacy rules, the devices [cannot save audio](L118); they keep [only a transcript](L119) on the Bee or a summary on the Apple Watch. Zvi finds the "surveillance" framing odd, but says current norms and laws make the devices impractical to use as memory aids.

## You Drive Me Crazy

Some users of [AI companions](L120) report that Claude can control app-connected sex toys. [AI companion sex dolls](L122) are a market projected to [roughly double to $13.4 billion by 2033](L124). Zvi finds that projection surprisingly low given expected improvements in AI and robotics.

## They Took Our Jobs

[US productivity grew at a 4.9% annual rate in Q3](L125), against 3.6% expected, with flat hours worked and labor costs down 2%. Zvi suspects AI is the cause. Meanwhile, [real average hourly earnings fell 0.7%](L126) over the past year.

[A paper titled "Adversarial Hiring"](L127) finds that AI use by job seekers is eroding hiring signals. In response, [firms rely more on referrals, recruiters, credentials and tougher interviews](L128), and entry-level hiring is shrinking and shifting toward more experienced, more educated and fewer female candidates.

[[IMG19]]

Zvi is looking to hire a chief of staff or executive assistant and will not use a traditional job listing.

## Get Involved

- [Lightcone Commons](L129) is seeking funders for its December 2026 round.
- [The OpenAI Foundation is committing $100 million](L130) to help nonprofits use AI. Zvi thinks this is reasonable but not focused on making the future go well, and likely to buy many OpenAI tokens.
- [An AI safety coworking space is being organized in Seattle](L131).
- [The New York Attorney General's Office is hiring](L132) for four AI-safety-relevant positions, all in person. One, Research Analyst, requires no legal experience.
- Anthropic employees are encouraged to [talk to politicians through the policy team](L133). [Jake Mendel](L134) says officials find direct conversations with researchers far more informative, and he [offers help arranging meetings](L135).

## Introducing

[Goodfire released safety monitors for Kimi K3.1 Pro](L136), [built on activation probes](L137). Users can still run the model without them.

## In Other AI News

- [D. Scott Phoenix](L138), who introduced Altman to Musk, has written [*The Second Law*](L139), arguing that AI could kill many people and that development should slow down.
- [US AI companies are collaborating with the NSA](L140) to defend against foreign spies, and [the CIA is sharing briefings with leading labs](L141). Zvi would like the CIA to focus on counterintelligence.
- [Jasmine Wang has joined Encode AI](L142), as has Gavin Weinberg.

## Show Me the Money

- [OpenAI's annualized revenue was stuck at $50 billion in November](L143), nearly 20% below expectations according to the WSJ. Zvi is surprised, given that OpenAI's models are solid.
- [SpaceX–Tesla merger talks collapsed over price](L144). Tesla fell 10% on the news.
- [Rental prices for B300 and GB300 GPUs dropped 10% in November](L145) because supply increased, not because demand fell. The drop has [probably since reversed](L146).

[[IMG21]]

## Quiet Speculations

- [Benjamin Todd lays out data](L148) showing that tasks without easily verifiable answers will not stop AI progress. Zvi strongly agrees. [Roon also agrees](L149).
- [T. Greer writes](L150) that people building AI feel they have no agency, a mood Ivan Vendrov calls "[the terror at the labs](L151)." They feel forced to build it before others do, and cannot imagine broad human agency surviving even if outcomes are good materially.
- [Joe Weisenthal and Tracy Alloway posed 24 questions](L152) about AI. Among Zvi's answers:
  - AI is not a normal technology.
  - No computer or physical job is permanently safe from AI.
  - Frontier labs can recoup their investment.
  - Governments should not subsidize AI buildout.
  - It matters that America has the best model, but Zvi is far more worried about AI itself having the most advanced AI.
  - Some restrictions on access to models are clearly needed, but government should not regulate model output for political neutrality.

## Quickly, There's No Time

[Shane Legg raised his forecast to 70% by 2028](L153), his latest in a series of increases.

## The Quest for Sane Regulations

- [FTC Chair Andrew Ferguson is fine with lab collaboration on safety](L155) as long as it is not anticompetitive. [The DOJ signaled similar flexibility on antitrust](L156).
- [AI Overwatch, Match and Chip Security are in the NDAA](L157) for now.
- [Chuck Schumer's 13 priorities for 2027](L158) include "serious commonsense guardrails on AI." [Senate Democrats created a Joint Select Committee on AI](L159), modeled on the 1946 Atomic Energy Committee.
- Senator Elissa Slotkin [called for a pause on advanced AI](L160), Senator Elizabeth Warren [criticized AI](L161), and Senator Cory Booker [called the race to recursive self-improvement reckless](L166).
- [The Trump administration is struggling to set AI policy](L163) after [Susie Wiles' departure](L164). Zvi says no one seems functionally in charge.
- [The Argument argues the President should have power to shut down AI](L165). Zvi thinks he largely already has it, and that federal solutions to existential risk require either shutting AI down now or empowering the President.
- [NIST's AI Risk Management Framework 2.0](L167) is open for comment until February 8, 2027 (siframework@nist.gov). It still omits catastrophic risk, existential risk and loss of control.
- Under a [non-binding accord](L169), the [administration's task force and AI companies agreed](L168) to a December 31 deadline and to [four pillars](L170): internal technical controls, a monitoring team, an external auditor and an independent board committee. Compliance will be coordinated through the Frontier Model Forum. [Miles Brundage argues](L171) that audits need agreed safety standards.

[[IMG25]]

- Zvi [agrees with Harlan Stewart](L172) in opposing calls to criminalize the AI race after the fact or to jail people for capabilities work. He supports criminal penalties for reckless behavior only if they are written into law in advance.
- [Alliance for the Future confirmed](L174) it wants maximal federal preemption of state AI laws with no federal rules offered in return.

## California Regulating

Governor-elect Xavier Becerra [named his Transition Advisory Committee](L175). Member Sneha of Encode AI [says AI will be the defining issue of his term](L176) and that action is needed within weeks to months. [Anthropic's Jan Leike supports SB 27 and AB 1](L177) and is open to SB 11. [A frontier developer](L178) urges passage and says friends at OpenAI and Anthropic are stockpiling food and water in case of a cyber catastrophe.

## RTFB in Brief: The Ban Artificial Superintelligence Act

[Senator Bernie Sanders' bill](L179) would:

- Define advanced AI as systems trained on more than 1e25 FLOPs, a threshold that is lowered over time.
- Define superintelligence as AI above human level across most domains, or able to destroy or disempower humanity.
- Create a Department of Artificial Intelligence and pause advanced AI development until the department issues its rules.
- Then require a charter and full monitoring for any advanced AI development.
- Ban superintelligence and any AI showing "precursor" abilities, such as accelerating AI R&D, self-modification, CBRN risk, scheming or resisting shutdown. Such models must be sequestered, and destroyed if they cannot be proven safe.
- Set penalties for reckless violations of up to 20 years in prison, industry bans and asset forfeiture.
- Include whistleblower protections and seek a worldwide ban.

[Eliezer Yudkowsky endorsed it](L180), and [MIRI](L181) called it "actually good." [MIRI's analysis](L182) notes three gaps: no chip monitoring, no research ban, and some listed "precursors" that are not true precursors. Zvi thinks the definitions need tightening, especially the definition of superintelligence, but the bill does what it sets out to do. When it was introduced he considered it premature. Given recent developments, he would now welcome a fixed version, though he would prefer less extreme options if they were available.

## Chip City

- [Jim Cramer criticized Jensen Huang's testimony](L183). [Huang's team received White House "guidance"](L184) beforehand.
- [VP JD Vance called for stronger chip export controls](L185).
- Zvi [agrees with Dean Ball](L186) that compute verification technology will be key to future AI governance and should be developed quickly.
- [Kash Patel invested over $100k in a leveraged chip fund](L187) on the day in April 2025 that Trump paused tariffs on chip companies. The fund gained over 50% within a day.

## Pick Up the Phone

[China's foreign ministry said it backs a global AI safety framework](L188), [responding to Dario Amodei's remarks](L189) and calling for "genuine multilateralism." [MI6 chief Blaise Metreweli called for West–China crisis hotlines](L190) on AI. She warned of risks to weapons development, infrastructure and cryptography, and said recursive self-improvement is "imminent." She asked AI developers to allow independent testing, prioritize defenses and keep a human at the decision point.

Skipped sections: Table of Contents

## The Week in Audio

- [Jacob Coxon explains Anthropic's strategy](L191) in two minutes. Zvi characterizes it as having no real plan, but needing to move fast because only Anthropic can be trusted to carry it out.
- Barack Obama, [in an interview with Ezra Klein](L193), [recalls early AI warnings from Elon Musk and Sam Altman](L192). He is optimistic about cooperating with China on safety.
- [Nate Silver calls Jensen Huang's Senate hearing "disastrous"](L194) and notes the senators were genuinely angry. [Senator Kennedy also commented on Huang and chip exports](L197) and was not pleased. On [Serious Trouble](L196), Ken White argued Huang should have taken the Fifth. Zvi disagrees: Huang can either take the Fifth or remain Nvidia's CEO, not both.
- [Odd Lots on the need to move to post-quantum cryptography](L195).
- [Daniela Amodei talks to Nicholas Thompson](L198).

## People Just Say Things

- Zvi discloses that he holds no direct shares in Anthropic or OpenAI. He is long Google and Nvidia.
- [The White House keeps claiming that TSMC](L200) is making an additional $100 billion investment in Arizona. TSMC explicitly denies this.
- [Zeynep Tufekci argues in the NYT](L202) that slowing only the top labs would mainly hurt their competitors. Zvi finds the claim incoherent.
- [Bryan Caplan calls human disempowerment](L207) "probably the best thing that ever happened to humanity," while also saying human extinction would be the worst. Zvi thinks the first likely leads to the second.

## Please Speak Directly Into This Microphone

[Google senior staff engineer Matthew Barnett argued](L210) that if AIs have moral weight, the downside of getting AI wrong is "merely" the death of all humans, not the loss of all future value. On that view, delay is comparable to approving a risky drug, and acceleration can win out. [Will Fithian highlighted this](L209) as a reason such decisions shouldn't be left to AI companies.

Steven Byrnes [described having to explain to an AGI research leader](L212) why near-term human extinction would be bad. Roon (OpenAI) called the story "completely fake." Others pushed back, and [Scott Alexander said](L216) he rarely meets people like this.

Zvi believes Byrnes. He estimates roughly 10% of AI researchers are successionists, and thinks most of them would still consider short-term human extinction bad.

## Rhetorical Innovation

- Scott Alexander offers [an answer to "how could AI kill all humans?"](L218) and [a reminder to preserve good epistemics and liberalism](L219) rather than chase power or demonize opponents. Zvi agrees that this applies even if superintelligence might make liberalism unviable.
- People working on frontier AI should [write down red lines](L220) that would make them stop, and actually stop if those lines are crossed.
- [Some people have shifted from technical work to pause advocacy](L221) as timelines have shortened. Despite the noise, [Scott Alexander reports](L222) that in 2026 about 50% of safety funding went to alignment and about 5% to activism. He argues funders, if anything, should diversify toward activism, and says he has seen little "cancellation" behavior.
- [Bill Gates says](L226) addressing AI's risks is the country's and the world's most urgent priority.
- Zvi notes [a correction from Gerdy Sertorius](L228) to his earlier handover piece.
- [A NeurIPS survey via Boyd Kane and LawZero](L230) shows broad agreement on basic AI risk questions. Zvi thinks the majorities are clearly right. He reads the similar split across all four questions as a sign that dissenters are either not "AI-pilled" or ideologically opposed across the board.

[[IMG27]]

## Liberal Democratic Handoverism

[Amanda Luce responds to Jack Despain Zhou](L231). She argues that a liberal AI imposing a permanent order would be good. Her case is that liberal democracy already makes authoritarians and slaveowners "permanent losers," and the US Constitution was itself designed by elites. [Jack replies](L233) that this amounts to imposing Western, San Francisco-style liberalism as a kind of totalitarianism.

Zvi's view:

- Liberal democracy largely rests on the promise of another election. Authoritarians who win rarely grant one, so liberal democracies have always had to decide where to stop the "bad guys."
- Superintelligence makes every outcome potentially permanent.
- Plans to diffuse AIs to avoid concentrated power fail, because the factions that hand control to their AIs will outcompete those that don't.
- A superintelligence that imposes a benevolent liberal order, provides abundance, and otherwise leaves things alone is not ideal. Still, he sees no better proposal other than not building superintelligence.
- His preferred course: enjoy current AI, perhaps go a bit further cautiously, and stop there until there is a plan both for alignment and for what to do if alignment succeeds.

## Aligning a Smarter Than Human Intelligence Is Difficult

[Anthropic's interpretability teams are reprioritizing](L234) toward work likely to have impact within 18 months. Zvi appreciates the transparency.

Skipped: The Lighter Side