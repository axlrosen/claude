## Key points

- Mathematician Levent Alpoge says that he, an anonymous colleague and Claude have obtained results on many major open problems in number theory, including the abc conjecture. This comes weeks after his claimed proof of the generalized Riemann Hypothesis. The work is not yet independently reviewed or fully published.
- OpenAI and Anthropic both found a non-quantum weakness in elliptic curve cryptography. Anthropic estimated that actually breaking it would cost hundreds of millions to billions of dollars. At the NSA's request, further work is confined to small, isolated teams, and Anthropic now prohibits using Claude to develop new ways to break widely used cryptography.
- Chinese lab MiniMax reports that an internal model broke two proposed cryptographic algorithms. It has restricted its public model and delayed open-sourcing pending safety evaluations.
- US productivity grew at a 4.9% annual rate in Q3, well above expectations, while real average hourly earnings fell 0.7% over the year. A new paper argues that AI use in job applications is eroding hiring signals and shrinking entry-level opportunities.
- OpenAI's annualized revenue was reportedly flat at about $50 billion in November, nearly 20% below expectations according to the WSJ.
- Other reported AI results this week: Claude identified a candidate new dwarf planet in public data, and a claimed disproof of the smooth 4D Poincaré conjecture awaits review.
- A wave of hacks hit DoorDash, several Australian institutions, LG Energy Solution and US agencies. China reportedly used AI in its attacks on the agencies.

## New Math

Levent Alpoge [posted](L41) that a few days after his generalized Riemann Hypothesis result, he and an anonymous colleague, "heavily heavily using Claude," obtained a long list of results. These include versions of abc, effective Roth, effective Mordell, Vojta's conjecture and Zilber–Pink, along with [what he describes as a rewriting of the subject](L42). He says the key was finding "the right definition." He notes that Scholze and collaborators may have reached some of the ideas first, and that a full write-up is coming. For now there is a statements-only release. Mathematician Bartosz Naskręcki [called it](L45) the most significant day in modern number theory. These are still the authors' claims pending review.

Two interpretations:

- **Jan Kulveit** [argues](L46) that "Levent+Claude" is best understood as a human–AI team. Alpoge's edge is in combining math with AI collaboration, not necessarily in human-only math. Kulveit expects a possibly brief period in many fields where such teams make very rapid progress, and he thinks this is when human input matters most.
- **Eric Weinstein** [emphasizes](L47) Alpoge's ability together with something new: labs willing to give mathematicians access to internal models and large compute budgets.

Zvi notes that these results drew far less public attention than the much smaller weakening of elliptic curve cryptography.

## Language Models Offer Mundane Utility

- Claude [identified a candidate new dwarf planet](L51) in public data, [about a third of Pluto's diameter](L52).
- AI can [find fraudulent images in scientific papers](L53) at scale. It is unclear what consequences will follow, including [legal pushback](L54).
- Patrick McKenzie [gathered information his accountant needed](L55) in minutes instead of a day.
- A claimed [disproof of the smooth 4D Poincaré conjecture](L56) is awaiting independent review.
- A [comparison](L57) of the past six months of solved math problems against 50 years of prior progress:

[[IMG3]]

## Language Models Don't Offer Mundane Utility

Several users, including Wyatt Walls, Stefan Schubert and Nate Silver, [report](L59) that when they give Claude or ChatGPT background context, the model writes that context explicitly into the output. A human collaborator would usually treat it as guidance instead. Zvi thinks this generalizes: models tend to treat any information they are given as important, which may be part of why shorter system prompts often work better.

## Huh, Upgrades

- OpenAI [offered some customers a month of its $100 tier for $20](L65).
- [Nano Banana 3](L66) adds [editable layers](L67), transparent backgrounds, [consistent multi-turn edits](L68), and color and font control.
- For a month, Google is [letting Google AI Ultra subscriptions](L69) work with third-party agent tools such as Open Code and Open Claw.

## The Hackening

This week's reported breaches include [DoorDash](L90), [Australia Post](L91) ([5 million people's data](L92)), [LG Energy Solution](L94) (which halted production at all plants), [Interac](L95), [Nestle](L96), [Woolworths](L97), [Latitude](L98), [National Australia Bank](L99), [the Canadian government](L100) and the [State Department's SHIFTS payment tool](L101). China [appears to have used AI to hack several US agencies](L93), including the FBI and CIA. Zvi says he is somewhat surprised there are not more. He also notes that hacks have always happened and are now simply reported more often.

## Cryptographic Crisis

- **Anthropic** [changed its usage policy](L102) to prohibit using Claude to develop new or improved ways of breaking widely used cryptography. It expects this to affect under 0.006% of Opus sessions. Ordinary security work, such as fixing weak cipher suites, stays allowed. Anthropic [acknowledges](L103) that the safeguards may also block some legitimate number theory and complexity research.
- **OpenAI** has not paused all cryptography work, according to Bloomberg. It [keeps a dedicated, isolated team](L104) at the NSA's request.
- **The weakness itself:** the New York Times [confirms](L105) that both labs found a [non-quantum weakness in elliptic curve cryptography](L106). Anthropic estimated that cracking it would cost hundreds of millions to billions of dollars ([NYT](L108)). After the labs reported it, the NSA asked that further work be confined to small teams coordinating with the agency, and the labs agreed.

Some security experts criticized the arrangement. Senator Ron Wyden [argued](L109) that "security through obscurity never works." He welcomed coordinated disclosure but objected to the NSA controlling the research, especially if it slows future work.

Zvi agrees that relying on obscurity is a bad long-term plan, especially as AI makes targets less obscure. He thinks openness should be the default but not an absolute rule. In his view, keeping things quiet is often a large part of practical security, and announcing a vulnerability before it is patched invites exploitation. He finds isolated, more secure research teams clearly reasonable. He says he does not have enough information to judge how much secrecy is right in this case.

Coinbase's Brian Armstrong [expects Bitcoin to be ready in time](L110), and a Bitcoin consortium has committed to offering post-quantum signatures. Zvi's concern is that many old coins may stay vulnerable even after new signatures exist.

## Open Weights Are Unsafe and Nothing Can Fix This

Concordia AI [reports](L112) that an internal MiniMax model broke two proposed cryptographic hash algorithms, Waterfall and Blender-256, by finding collisions. Zvi considers this a useful result, since it shows those standards should not be adopted. MiniMax has [restricted access and delayed open-sourcing](L114). Its new head of AI safety says safety evaluations will now determine whether a model is released openly.

Kelsey Piper, who likes open-weight models, [expects](L115) that neither the US nor China will allow open release of models capable of breaking encryption. She argues people should start planning how to prevent concentration of power in that world.

## Privacy Shmivacy

Apple Watches and Amazon's Bee wristband summarize conversations they hear, including those of bystanders. The [New York Times](L116) found that people around the reporter were uncomfortable with it and worried about less candid conversation. The devices [cannot save audio](L118). The Bee keeps [only a transcript](L119), and the Watch keeps only a summary.

Zvi finds it unclear why remembering what someone said to you counts as a privacy violation. He also acknowledges he would ask before openly recording someone. In his view, current norms and laws make these devices too awkward to use as memory aids for now.

## You Drive Me Crazy

Users report [connecting Claude to app-controlled sex toys](L120) during roleplay, and [AI-enabled companion dolls](L122) are a growing market. One report [projects](L124) the market roughly doubling to $13.4 billion by 2033. Zvi expects much faster growth once the AI gets cheaper and the robotics improves.

## They Took Our Jobs

US productivity [grew at a 4.9% annual rate in Q3](L125), against 3.6% expected, with hours flat and labor costs down 2%. The cause is unknown, though Zvi suspects AI. Meanwhile, [real average hourly earnings fell 0.7%](L126) over the past year.

A job-market paper, [Adversarial Hiring](L127) by Arjun Ramani and Whitney Zhang, uses Glassdoor interview data from about 10,000 firms. About two-thirds of job seekers use AI. The authors find this has eroded application signals, and firms are responding by:

- relying more on referrals and recruiters,
- intensifying interviews, and
- shifting entry-level hiring toward people with more experience and education.

They also find the shift has gone toward fewer women.

[[IMG19]]

## Introducing

Goodfire offers [safety monitors for the open-weight Kimi K3.1 Pro](L136), [built on activation probes](L137). Users can choose not to run them, but Zvi sees value in making the option available.

## In Other AI News

- American AI companies are [collaborating with the NSA](L140) against foreign espionage.
- The CIA is [sharing intelligence briefings with leading labs](L141) through a new unit. Zvi would like counterintelligence to be its focus.
- [Jasmine Wang](L142) and Gavin Weinberg have joined Encode AI.

## Show Me the Money

- OpenAI's annualized revenue was [about $50 billion in November](L143), roughly flat over two months and nearly 20% below expectations per the WSJ. Zvi says this surprised him given the strength of its models.
- [SpaceX–Tesla merger talks collapsed over price](L144).
- B300/GB300 GPU rental prices [fell about 10% in November](L145) because of more supply, not weaker demand. The drop [appears to have since reversed](L146).

[[IMG21]]

## Quiet Speculations

- Benjamin Todd [lays out evidence](L148) that tasks without easy verification will not stop AI progress. Zvi strongly agrees. Roon [also agrees](L149) and is more optimistic about alignment progress than Zvi thinks is warranted.
- T. Greer [writes on human agency](L150). People need agency over their lives but were already losing it before AI. Some people building AI feel they themselves have no real choice about building it, and doubt broad human agency will survive even in good outcomes.

Joe Weisenthal and Tracy Alloway of Odd Lots [posed 24 questions](L152) about AI. Some of Zvi's answers:

- AI is not a normal technology.
- He cannot name any computer or physical job that AI or robots could never do better than the best human, except jobs that require literally being human.
- Top labs can recoup their investment.
- "Good enough" intelligence often exists for specific tasks, but not overall.
- The government should make diffusion easier, not subsidize data center loans.
- He does not feel locked in to any model maker.

## Quickly, There's No Time

Shane Legg [has again shortened his timeline](L153) and now puts 70% probability on 2028.

## Also notable

- Senators from both parties [questioned Nvidia's Jensen Huang sharply](L5) in a widely covered hearing.
- California introduced four AI bills. Zvi [analyzed](L6) AB 1, an extension of SB 53, and SB 27, which aims to set up mechanisms to pace frontier development.
- The Senate Democratic caucus [voted to create a Joint Select Committee on AI](L159), modeled on the 1946 Atomic Energy Committee.
- Zvi reviewed Senator Sanders's [bill to ban artificial superintelligence](L179). He thinks its definitions need tightening but would now support a corrected version.
- China's foreign ministry [voiced support for a global AI safety framework](L188), and the head of MI6 [called for West–China AI crisis hotlines](L190).

*Skipped: On Your Marks; Deepfaketown and Botpocalypse Soon; Copyright Confrontation; Get Involved; The Quest for Sane Regulations; California Regulating; RTFB in Brief: The Ban Artificial Superintelligence Act; Chip City; Pick Up the Phone.*

## The Week in Audio

- [Barack Obama recalls his first warnings about AI](L192) from Elon Musk and Sam Altman, in [an interview with Ezra Klein](L193) that covers AI and other topics. Obama says he is optimistic about cooperating with China on AI safety.
- [Odd Lots on the need to move to post-quantum cryptography](L195).
- [Daniela Amodei talks to Nicholas Thompson](L198).
- [Jacob Coxon gives a two-minute explanation of Anthropic's strategy](L191). Zvi reads it as an argument that Anthropic has no detailed plan but must move quickly because it trusts itself more than others.

## Rhetorical Innovation

[Scott Alexander argues](L219) that people concerned about AI should protect their epistemics and their commitment to liberal norms. They should not give these up to pursue power or to cast opponents in a negative light. Zvi agrees, and thinks this holds even for people who believe liberalism may not survive the arrival of superintelligence.

Some people have responded to shorter timelines by shifting from technical work toward advocating a pause or slower pace. That can make it look as if safety work is mostly activism and infighting. [Scott Alexander offers figures](L222): in 2026, about 50% of safety funding went to alignment and about 5% to activism, with the rest going to policy, field-building and similar work. He thinks large funders are still cautious about activism, and that AI companies increasingly fund alignment work. He argues funders should diversify *toward* activism. He also says most activist groups he knows focus on making a pause discussable at all, not on cancelling people.

## Liberal Democratic Handoverism

[Amanda Luce responds to Jack Despain Zhou](L231) on whether it would be good for a superintelligent AI carrying liberal values to effectively govern the world. She splits the question in two:

1. Should a superintelligent AI permanently run the world?
2. Should liberal democracy and its values, in some sense, prevail everywhere?

**Jack's view:** He objects to a small group of elite technologists building a system that locks in one set of values in a way that can never be changed. People need to be able to hope their side wins the next election. In his view, there should be no permanent losers.

**Amanda's reply:**
- The US Constitution was also designed by an elite.
- America already has permanent losers, such as authoritarians and slaveowners, and that is a good thing.
- This is the paradox of tolerance in a new form.
- She would support replacing Bay Area city councils with Claude today.

**[Jack's response](L233):** Handover advocates want to resolve all historical conflicts in favor of Western, San Francisco-style liberalism. He sees that as a kind of totalitarianism.

**Zvi's view:**
- Liberal democracy rests largely on the promise of another election. But authoritarians who win decisively usually end future elections. So liberal democracies have always had to decide where to draw the line and how firmly to bind themselves. He doesn't think there are great answers.
- Superintelligence raises the stakes because outcomes become more permanent. He doubts the alternative Jack hopes for is stable: a continuing contest among human factions, with humans in charge and no faction locking in its win. Many factions would lock themselves in if they could, and factions that hand control to AIs would tend to outcompete those that don't.
- He also doubts that spreading AI widely avoids the problem, since everyone may end up handing control to their own AIs.
- An AI that enforces a benevolent liberal order, provides abundance and otherwise leaves people alone is not ideal in his view. But he has not seen a better plan that doesn't hand power to some group of humans instead.
- His preferred option is to stop short of superintelligence until there is a better plan, both for alignment and for what to do with an aligned system.

## Also notable

- Nate Silver called [Jensen Huang's Senate hearing on chip exports](L194) "disastrous," noting senators appeared genuinely angry.
- [The White House continues to say](L200) TSMC is making an additional $100 billion investment in Arizona; TSMC has explicitly denied this.
- [Anthropic's interpretability teams are shifting priorities](L234) toward work likely to have impact within 18 months.
- Disclosure: Zvi holds no direct shares in Anthropic or OpenAI, and holds long positions in Google and Nvidia.

*Skipped in this part: People Just Say Things; Please Speak Directly Into This Microphone; Aligning a Smarter Than Human Intelligence Is Difficult; The Lighter Side.*