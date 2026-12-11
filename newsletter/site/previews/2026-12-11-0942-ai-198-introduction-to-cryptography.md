## Key points

- Levent Alpoge says that he, an anonymous colleague, and Claude have obtained results on many major open problems in number theory, including abc, effective Mordell and Vojta. Only the statements have been released so far, and the work has not been independently verified.
- Anthropic and OpenAI each found a non-quantum weakness in elliptic curve cryptography. Anthropic estimated that exploiting it would cost hundreds of millions to billions of dollars. At the NSA's request, further work is confined to small dedicated teams, and Anthropic now prohibits using Claude to break widely used cryptography.
- MiniMax reports that an internal model broke two proposed cryptographic algorithms. It has restricted cyber capabilities in its public model and may delay open-weight releases.
- US productivity grew at a 4.9% annual rate in Q3, above the 3.6% expected. Over the past year, real average hourly earnings fell 0.7%.
- A new paper argues that applicants' use of AI is eroding hiring signals. Firms are responding with more referrals, more intense interviews and less entry-level hiring.
- According to reports, OpenAI's annualized revenue stayed flat at about $50 billion in November. The WSJ says that was nearly 20% below expectations.
- There are more AI-assisted research claims, including a candidate new dwarf planet and a claimed disproof of the smooth 4D Poincaré conjecture. The latter is awaiting review.
- Shane Legg now puts 70% probability on his AGI benchmark being reached by 2028.

## New Math

Levent Alpoge reports that he, an anonymous colleague, and Claude ([thread](L41), [more](L42)) have obtained a broad set of number theory results. The list includes versions of abc, effective Roth, effective Mordell, Vojta and effective Zilber-Pink, along with a new proof of ERH. He says the key step was finding "the right definition," after which much of the theory followed. So far he has released only the statements ([his post](L43)), and he credits Scholze and collaborators with getting to some of the ideas first. This comes shortly after his earlier claimed proof of GRH. None of it has been independently verified yet.

Reactions:
- Bartosz Naskręcki [called it](L45) the most significant day in modern number theory and expects it to take years to organize.
- Jan Kulveit [argues](L46) that we should think of Alpoge plus Claude as a "cyborg" team. On this view, Alpoge is unusually good at the combination of math and AI collaboration, which is different from being the best human-only mathematician. Kulveit expects similar short periods of human+AI dominance in other fields, and argues these periods are when humans have the most leverage.
- Eric Weinstein [credits](L47) Alpoge's skill at working with the model, plus access to internal models and large amounts of compute. He sees this as a rare case of institutions actually funding deep mathematical work.

Zvi notes that these results got much less public attention than the cryptography news, which had more obvious practical consequences.

## Language Models Offer Mundane Utility

- Claude [identified a candidate new dwarf planet](L51) in public data. It is [about a third the diameter of Pluto](L52).
- AI is being used to [find fraudulent images in scientific papers](L53). It is unclear what happens once someone is identified, and there are [legal risks for those who report findings](L54).
- [Patrick McKenzie got information his accountant needed](L55) in a few minutes rather than a day.
- A claimed [disproof of the smooth 4D Poincaré conjecture](L56) is awaiting independent review.
- [A comparison](L57) of 50 years of progress on top math problems against the last six months ([chart source](L58)):

[[IMG2]]

## Language Models Don't Offer Mundane Utility

Several users report that when [you give Claude or GPT background context](L59), it writes that context directly into the output. For example, an explanation of a slide's purpose ends up as the slide's subtitle ([Wyatt Walls](L62), [Nate Silver](L64)). Zvi thinks this is a general problem: models tend to treat any shared information as important. He suspects this is related to why shorter system prompts often work better.

## Huh, Upgrades

- OpenAI [offered some customers a month of its $100 tier for $20](L65).
- [Nano Banana 3](L66) adds [editable layers](L67), [transparent backgrounds, consistent multi-turn edits](L68), and control over color and fonts.
- For a month, Google is [letting Google AI Ultra subscribers use their subscription](L69) in third-party tools including Open Code and Open Claw.

## The Hackening

This week brought many reported breaches: [DoorDash](L89), [Australia Post](L90) ([5 million people's data exposed](L91)), [LG Energy Solution](L93) (production halted at all plants), [Interac](L94), [Nestle](L95), [Woolworths](L96), [Latitude](L97), [National Australia Bank](L98), the [Canadian government](L99), and the State Department's [SHIFTS payment tool](L100). There are also [reports that China used AI to hack several US agencies](L92).

Zvi says he expected more hacks than this. He points out that hacks have always happened and often went unnoticed, while today more of them get disclosed.

## Cryptographic Crisis

- **Anthropic's policy change:** Anthropic [now prohibits](L101) using Claude to develop new or improved ways to break widely used cryptography. It expects the safeguards to affect fewer than 0.006% of Opus sessions. Anthropic says normal security work, such as fixing weak cipher suites or adding encryption, is still allowed. It acknowledges that some legitimate work, including cryptography design and overlapping number theory, may be blocked by mistake ([details](L102)).
- **OpenAI:** Bloomberg reports that OpenAI has not paused all cryptography work. Instead, it has [a dedicated, isolated team](L103) at the NSA's request.
- **The weakness:** The New York Times [confirms](L104) that both labs found [a non-quantum weakness in elliptic curve cryptography](L105). Anthropic estimated that exploiting it would cost hundreds of millions to billions of dollars ([NYT](L107)). Zvi notes that this is a lot for a company but small for a state actor.
- **NSA restrictions:** The NSA asked both labs to restrict further work to small teams that coordinate with it, and some security experts criticized this ([NYT](L108)). Senator Ron Wyden argued that "security through obscurity never works." He welcomed coordination on responsible disclosure but objected to NSA control of research, especially if it slows the work down.

Zvi's view is that confining this work to dedicated secure teams is clearly sensible, while a full halt might or might not be right. He agrees that people shouldn't rely on obscurity long-term, since AI makes targets less obscure. He disagrees with treating full openness as always best for security. In his view, a newly announced vulnerability gets exploited before it is patched, and secrecy sometimes really is protective. His position is that openness should be the default but not an absolute rule. He says he doesn't have enough information to judge the right level of secrecy in this case.

Brian Armstrong [says he is confident](L109) that Bitcoin will be ready for quantum and AI threats in time, and the Bitcoin Security Consortium has committed to offering post-quantum signatures. Zvi's concern is that a large amount of BTC may still sit in vulnerable addresses even after new signatures become available.

## Open Weights Are Unsafe and Nothing Can Fix This

[Concordia AI reports](L111) that an internal MiniMax model found collisions in two proposed algorithms, Waterfall and Blender-256. That means those algorithms shouldn't be adopted. MiniMax has [restricted model access and delayed open-sourcing](L113). Its new head of AI safety says that future open releases will depend on safety evaluations ([Vincent Chow](L112)). Kelsey Piper, who generally likes open-weight models, [expects](L114) that neither the US nor China will allow open release of models that can break encryption. She argues that people should plan for how to prevent concentration of power in that world.

## Privacy Shmivacy

Apple Watches and Amazon's Bee wristband can summarize conversations, including ones the wearer only overhears. [The New York Times asks whether this is a good idea](L115). It reports friends' discomfort and an expert's concern that conversations could become less candid ([excerpt](L116)). Because of privacy rules, the devices keep [only a transcript (Bee) or a summary (Apple Watch)](L117), [not audio](L118).

Zvi is unsure where the privacy line belongs, since the wearer could simply remember the conversation. On the other hand, he would ask before openly recording someone. He thinks transcripts would be valuable as a memory aid, but that current norms and laws make them awkward enough that he doesn't use them.

## You Drive Me Crazy

Some users [report connecting Claude](L119) to app-controlled sex toys during roleplay. Bloomberg reports that [AI companion sex dolls](L121) are a growing market, forecast to [roughly double to $13.4 billion by 2033](L123) ([article](L122)). Zvi expects much faster growth than that if AI and robotics keep improving. He notes that most buyers are men, unlike chatbot companion users.

## They Took Our Jobs

[US productivity grew at a 4.9% annual rate in Q3](L124), against 3.6% expected, with hours flat and labor costs down 2%. The cause is not known, though Zvi suspects AI. Meanwhile, [real average hourly earnings fell 0.7%](L125) over the year.

[Adversarial Hiring](L126) is a new paper by Arjun Ramani and Whitney Zhang that draws on Glassdoor data from about 10,000 firms. It finds that applicants' use of AI is eroding hiring signals. Firms are responding by leaning on referrals, recruiters and credentials, intensifying interviews, and hiring fewer entry-level workers. The shift in entry-level hiring has been toward people with more experience and education, and fewer women ([thread](L127)).

[[IMG9]]

Zvi is also looking to hire a chief of staff or executive assistant outside of traditional job listings.

## Introducing

Goodfire [offers safety monitors for Kimi K3.1 Pro](L135), [built on activation probes](L136). Since the model is open-weight, users can choose whether to run them.

## In Other AI News

- American AI companies are [working with the NSA](L139) to defend against foreign espionage.
- The CIA is [sharing intelligence briefings with leading labs](L140) through a new unit. Zvi would like to see a focus on counterintelligence.
- [Jasmine Wang has joined Encode AI](L141), as has Gavin Weinberg.

## Show Me the Money

- [OpenAI's annualized revenue was about $50 billion in November](L142), roughly flat over two months. The WSJ says this was nearly 20% below expectations. Zvi finds this surprising given the strength of OpenAI's models.
- [SpaceX–Tesla merger talks ended over price](L143).
- SemiAnalysis reports that [B300/GB300 rental prices fell 10% month over month in November](L144) because of increased supply rather than weak demand. The drop [appears to have since reversed](L145).

[[IMG10]]

## Quiet Speculations

Benjamin Todd [presents data](L147) arguing that tasks without clear verification won't hold back AI progress. Zvi agrees.

T. Greer [writes about human agency](L149). He argues that people building AI feel they have little choice, which Greer and Ivan Vendrov call "[the terror at the labs](L150)." In his account, they feel they must build AI before someone else does, and even in good outcomes they struggle to imagine broad human agency surviving.

Odd Lots [posed 24 questions](L151) about AI. A few of Zvi's answers:
- He does not think AI is a normal technology.
- He cannot name any computer job that AI could never do better than the best human.
- Whether one lab breaks away is unknown, though rapid recursive self-improvement would make that likely.
- Non-frontier models can still make money if bundled with other services.

## Quickly, There's No Time

Shane Legg [has raised his estimate again](L152) and now puts 70% on his AGI benchmark being reached by 2028.

## Also notable

- Senate Democrats [voted to create a Joint Select Committee on AI](L2), and Jensen Huang's [Senate testimony](L5) was widely viewed as having gone badly for him.
- California has introduced four AI bills. AB 1 is seen as most likely to pass, and SB 27 tries to pace frontier development ([Zvi's analysis](L6)).
- An [OpenRouter report](L73) finds that 79% of its tokens are now agentic, and that closed models still account for most spending even though open models are 78% of tokens.
- After [reading Senator Sanders' bill](L178) to ban superintelligence, Zvi says he would now support a fixed version of it.
- China's foreign ministry [said it backs a global AI safety framework](L187), and the head of MI6 [called for crisis hotlines](L189) between the West and China on AI.

Skipped: On Your Marks; Deepfaketown and Botpocalypse Soon; Copyright Confrontation; Get Involved; The Quest for Sane Regulations; California Regulating; RTFB in Brief: The Ban Artificial Superintelligence Act; Chip City; Pick Up the Phone; The Week in Audio; People Just Say Things; Please Speak Directly Into This Microphone; Rhetorical Innovation; Liberal Democratic Handoverism; Aligning a Smarter Than Human Intelligence Is Difficult; The Lighter Side.