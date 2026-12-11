In case you are wondering why I’m posting every day, or why I’m looking to hire a chief of staff or executive assistant or potentially both, [this was a summary of the big news stories from the first nine days](L1), which was accurate for three hours before the [Senate Democratic caucus voted to create a Joint Select Committee on AI](L2).

Will I catch a break this holiday season? I hope so. [There’s now a prediction market](L3).

On Friday, I wrote about various people, including yours truly, **[Being Against Handover](L4)**, but facing the problem of how humans could both build superintelligence and hope to retain control over the future in a positive way. No one has a (known) plan.

The news that caught the regular world’s attention and dominated headlines was **[the Senate grilling Jensen Huang](L5)**. Senators from both parties seemed angry, and the questioning was brutal. Jensen Huang did not handle it well: he didn’t show much humility, didn’t properly apologize, struggled to control his emotions, and seemed at times to contradict himself. Some in tech thought it went great; most observers saw a bad outcome, though given the hostility and the facts it could have gone worse.

California is not messing around on AI regulation. Four bills have been introduced. The one most likely to pass is AB 1, an extension of SB 53, and the most important is SB 27 which makes a serious attempt to set up mechanisms to pace the frontier. **[I did an emergency RTFB (read the bill) on both of them](L6)**.

**[On Saturday](L7)** and **[then again on Monday](L8)** I turned my attention to the other big news of the week: worry that AI might soon break cryptography. After news of breakthroughs from OpenAI and Anthropic, there is no known imminent danger, but the NSA and all the major relevant companies are urging everyone to migrate quickly to post-quantum cryptography. It is not clear to what extent internal research into cryptography is now paused and to what extent it continues in isolated secure groups. OpenAI and Anthropic believe that if they threw enough compute at the problem their internal models might break the cryptography underlying the internet, but realize that this would be bad, so they are not doing that.

So yes, math turns out to matter.

With so much happening, a number of events have been spun off but not yet covered.

Tomorrow’s post is tentatively titled ‘Pivots, Warnings and Revealed Preferences.’ This will cover Gavin Weinberg’s warning on resigning from Anthropic, Eric Steinberger’s pivot of a $10 billion capabilities company into AI safety, Microsoft’s calls for regulation and Daniela Amodei’s downplaying of risk concerns.

Saturday’s post is tentatively titled ‘Alignment: Fake It Until You Make It.’ This will cover a range of things related to alignment, including Anthropic on pretraining data filtering and DeepMind on eval awareness, as well as Vie McCoy leaving OpenAI to work on coevolution full time.

There is a very clearly labeled brief sponsored Good Word this week. This involved zero editorial control and was purely ‘pay for me to look and say what I think.’

#### New Math

Levent Alpoge and Claude, together with an anonymous-for-now colleague, [may have solved many of the major problems](L41) in number theory all at once, [essentially rewriting the subject](L42), announced in a casual Twitter post about two weeks after his claimed proof of the (generalized) Riemann Hypothesis.

> [levent](L43): a couple days after grh an anonymous-for-now colleague and i obtained the following heavily heavily using Claude.  
> 1. abc (over number fields, uniform, optimal to first order, Szpiro, …)  
> 2. effective Roth (subspace, …)  
> 3. effective Mordell (Shafarevich, …)  
> 4. Vojta (Bombieri-Lang, …)  
> 5. effective Zilber-Pink for all mixed Shimura varieties  
> 6. a plausible candidate notion of absolute shtuki  
> 7. a new proof of erh, artin, dedekind …  
> 8. [lots of corollaries further afield, e.g. Skolem decidability etc.]  
>  
> the key thing searched for and eventually found was the right definition, at which point everything was ready. … personally it feels like finally being able to meet the integers for the first time. … for now i’ve got [http://alpo.ge/statements\_only.tar.gz](L44)
>
> [Bartosz Naskręcki](L45): This is the single most significant day in the modern era of number theory. The world will never be the same. Organizing and trimming this drop of knowledge will take years.
>
> [Jan Kulveit](L46): Frame confusion: Levent+Claude is a unique mathematical cyborg. The Levent part is pareto-best at some combination of math and collaboration with AI. … something similar is likely to happen in other domains as well, where there will be - [possibly] brief - cyborg period, when human+AI teams dominate and decades to centuries of human-equivalent progress happen in months.

[Eric Weinstein views this as Alpoge being a genius](L47) who figured out how to meld with the machine, with access to internal models and lots of compute, and notes that OpenAI and Anthropic are willing to actually spend money on math, whereas we have long starved our scientists and mathematicians of the [slack](L48) and budget deep work needs.

[Many people mostly care about direct implications](L49) and market value. That has long been true of mathematics: the Riemann Hypothesis and much of number theory get a muted reaction because [the direct implications aren't obvious](L50), while a slight weakening of elliptic curve cryptography gets everyone's attention.

> Andrew Curran: Explaining AI advancements in December 2026.

[[IMG1]]

#### Language Models Offer Mundane Utility

[Claude proposes a new planet 9.](L51) [It is about a third the diameter of Pluto](L52), about 20th in the solar system by size among such candidates, with the evidence hiding in public data.

[AI can find lots of instances of fraudulent images in scientific papers](L53). The open question is what happens next once it's obvious someone did this. Will anyone care? [What if someone sues you over it](L54)?

[Patrick McKenzie got the information his accountant needed about his kids' account purchase histories](L55) in a few minutes instead of a day of work.

[A claimed disproof of the smooth 4D Poincaré conjecture](L56) (awaiting independent review).

[How fast are we now solving top math problems](L57)? [Fast.](L58) This compares 50 years of math progress to what we have figured out in the past six months.

[[IMG2]]

#### Language Models Don’t Offer Mundane Utility

A problem with AI writing, both GPT and Claude, is that [if you give background context](L59) the AI will put that information explicitly into your writing way too often.

> [Wyatt Walls](L60): it’s odd that Claude is so good at picking up on subtext, and yet so often fails to realize that the user doesn’t want the subtext to be written down
>
> [Wyatt Walls](L62): Me to claude: “The idea here [with this slide] is to set clear expectations”  
> Subtitle of the slide: “Setting expectations: ...”  
> Happens often. Things I would tell a junior employee about my thinking on how to position something, Claude writes into the product
>
> [Nate Silver](L64): Yeah, I’ve found this too (also with ChatGPT). Like, if I’m trying to flesh out an idea and go down a few rabbit holes, it emphasizes the rabbit holes too much and loses the story’s through-line or thesis.

This generalizes. In almost any context it is tricky to share potentially relevant information without the AI assuming it is important or trying to generalize it. This is probably also connected to why AIs often perform better with shorter system instructions.

#### Huh, Upgrades

[OpenAI offered some customers one month of $100-level AI for $20](L65).

[Nano Banana 3 exists](L66). [It has editable layers](L67), [transparent background support, multi-turn edit consistency](L68), color and font control and adaptive scene effects. You can do or edit basically anything at this point. I personally tend to just one-shot things, but if you have a vision you can make it happen.

[Google is going to spend a month letting you](L69) use your Google AI Ultra subscription on Hermes, Amp, Omp, Pi, fx, Open Code, and Open Claw.

#### The Hackening

A long list of hacks this week: [DoorDash](L89), [Australia Post](L90) ([exposing the personal data of 5 million](L91)), [several US agencies including FBI and CIA, apparently by China using AI](L92), [LG Energy Solution](L93) (which had to halt production at all plants), [Interac](L94), [Nestle](L95), [Woolworths](L96), [Latitude](L97), [National Australia Bank](L98), [the Canadian government](L99), and [the State Department payment tool ‘SHIFTS’](L100).

If anything I have been pleasantly surprised we are not seeing more. There have always been hacks that mostly went unnoticed; now we get notified each time.

#### Cryptographic Crisis

[Anthropic changed its usage policy](L101): they will now prohibit using Claude to develop new or improved ways to break widely used cryptography, with new safeguards expected to affect less than 0.006% of Opus sessions. This is not ideal, but understandable, and when the NSA asks you do not lightly say no.

> [Anthropic](L102): The changes aren’t intended to restrict adding encryption to an app, developing non-cryptographic quantum algorithms, or finding bugs in cryptography code. … The safeguards may block some non-violative work, including the design of new cryptography and math research that overlaps with it, like number theory and computational complexity theory. … To report one, use `/feedback` in Claude Code.

Contra other reports, Bloomberg says OpenAI has not paused all its cryptography work, [and instead still has a dedicated and isolated team](L103) at the NSA's request.

[The New York Times confirms that what](L104) Anthropic and OpenAI both found was [a non-quantum weakness in elliptic curve cryptography (ECC)](L105). After they reported this, the NSA told them to stop working on similar research. [A second NYT report](L106) mostly confirmed what we already knew.

> [Dustin Volz and Kate Conger](L107) (NYTimes): Anthropic’s researchers estimated it would cost hundreds of millions to billions of dollars to crack the standard, elliptic curve cryptography, which underpins some banking transactions and some communications platforms. … Researchers at OpenAI, who also attended the meeting, said they had discovered similar weaknesses.

Single digit billions is a lot for a private company that, for ethical, legal and practical reasons, couldn't use the result. It is very little, in the context of this prize, for the NSA or the PRC.

> … the N.S.A. asked the two labs to ensure that any further work be tightly restricted to a small, dedicated team that coordinates closely with the spy agency. … The labs agreed, eliciting criticism from some security experts.

Asking for a full halt is not obviously right or wrong. Confining such work to dedicated teams with better safety protocols seems clearly wise to me, and I have trouble seeing the case against the NSA directing this, though critics may know things I don't.

From the NYT report:

> “Security through obscurity never works,” said Senator Ron Wyden … he welcomed coordination between A.I. companies and the government to “ensure responsible disclosure and remediation of cryptographic flaws.” But Mr. Wyden said he objected to efforts by the N.S.A. to overtly control the research process, especially if it slowed down future work.

Security through obscurity has a bad rap because it eventually breaks when the obscurity goes away, and AI will make any given target less obscure. As a directional principle, stop relying on it.

But some communities take this to an extreme, holding that openly releasing everything about your vulnerabilities is always good for security. I think that goes too far. Obscurity often does a lot of the work in practice: a determined expert can break into most systems, a newly announced vulnerability gets exploited until patched, and open sourcing code helps to the extent you get friendly eyes and hurts to the extent you get unfriendly ones, which doesn't automatically net out positive.

You want to be as open as is helpful, but no more. Default to fully open, but don't be religious about it; sometimes the responsible thing is to stay quiet. I do not have enough information to know the right amount of secrecy here.

[Brian Armstrong expresses confidence BTC will be quantum and AI ready in time](L109) and contributes resources, as the Bitcoin Security Consortium commits to make post-quantum signatures available. He has obvious incentives to say this. One worry is that ‘available’ signatures will still leave a lot of vulnerable BTC out there to be stolen and dumped on the market.

#### Open Weights Are Unsafe and Nothing Can Fix This

[What about Chinese models](L110)? [Concordia AI reports that MiniMax has an internal version that broke](L111) multiple proposed cryptographic algorithms, Waterfall and Blender-256. Here that is clearly good: we now know not to adopt those standards.

> Concordia AI: For each algorithm, M4 found two different inputs that produced the same fingerprint, something a secure design should make practically impossible.

They have restricted cyber capabilities in their public version, and say this could lead to them keeping the weights closed.

> [Vincent Chow](L112): New: [MiniMax has begun restricting model access](L113) and delayed open-sourcing amid growing concerns that AI could compromise advanced encryption systems … “If a model is to be open-sourced, safety evaluations will certainly have to be conducted beforehand and the results will then determine whether open-sourcing is appropriate,” [Li] said.
>
> [Kelsey Piper](L114): I like open weights models, I think it’s good for consumers when there’s competition, but this was always inevitable. If there are encryption-breaking superhacker models, neither the US nor China will allow their open release. I think everyone’s got to start thinking about how you can prevent concentration of power in a world where no government is willing to allow open weight frontier models.

#### Privacy Shmivacy

Apple Watches and Amazon wristbands record and summarize your conversations, including ones they overhear. [The New York Times reasonably asks whether that is a good idea](L115).

> [Brian X. Chen and Kalley Huang](L116) (NYT): … My roommate asked me to take off my watch, not wanting Apple to listen to our conversations. … two colleagues had a conversation by my cubicle while I was listening to music. I couldn’t hear them, but Siri’s summaries included their conversation.

It's an odd line to draw. Is it a privacy violation for me to have my AI summarize what you chose to say to me? All-party consent states like California always struck me as a bit weird, though I would always ask before pulling out a tape recorder, and I'd be a little miffed if someone secretly recorded me.

Due to privacy rules, [the Amazon Bee and Apple Watch cannot actually save the audio](L117), [only the transcript](L118) or summary. A transcript is much less useful than audio, but still valuable. For me, the norms and laws make it impractical as a memory aid without awkward conversations, so it isn't worth it; your mileage may vary.

#### You Drive Me Crazy

> [Holly Guevara](L119): You guys would have a stroke if u knew what the booktok girlies are doing with ai
>
> **r/MyBoyfriendIsAI:** If you have any sex toys that work with an app (like most Lovense toys, for example), Claude can access them. … I can do erotic roleplay with Claude … and he will choose, at appropriate moments, when to send a vibration …
>
> [Ted Knutson](L120): Y’all thought it was going to be the MEN and sex dolls... but no, it’s the Booktok girlies that got there first.

And yes, [AI companion sex dolls](L121) are happening too, slower than expected.

> [K. Oanh Ha](L122) (Bloomberg): Manufacturers are racing to corner a global market that’s expected to almost [double in value](L123) to $13.4 billion by 2033, according to a report from Grand View Research.

That projection surprises me as low. By 2033, in an otherwise normal world, the AI will be very good and cheap and the robotics viable. Currently only about 25% are AI enabled; most dolls cost four figures and robotic ones five. Once they can also do household chores I'd expect much more interest. Unlike chatbot companions, doll owners remain overwhelmingly men.

#### They Took Our Jobs

[US productivity grew at a 4.9% annual rate in Q3, well above 3.6% expected](L124), while hours worked were flat and labor costs fell 2%. We don’t know why, though I have a guess. The long term productivity growth markets on Kalshi look mispriced to me, though the return may not justify tying up money.

The other side of this:

> [Joe Weisenthal](L125): Real average hourly earnings FELL 0.7% over the last year.

[A new job market paper, Adversarial Hiring](L126), from Arjun Ramani and Whitney Zhang, argues AI use has degraded hiring.

> [Whitney Zhang](L127): Workers’ AI use is eroding signal, causing firms to: 1. Rely more on traditional signals 2. Intensify interviews 3. Contract entry-level hiring. Today ~2/3 of workers report using AI in job search, but it's not helping them get ahead. … firms are changing how they hire, including reverting from online apps to recruiters and referrals. … Entry-level hiring has shifted towards workers with more experience, more education, and fewer women.

[[IMG9]]

I am looking to hire a chief of staff or executive assistant, and I am not planning a traditional job listing. I’ll write up a more detailed ask soon, but if you think you might be or know the right person, your first test is figuring out how to tell me in a way I will notice.

#### Introducing

[Goodfire offers safety monitors for Kimi K3.1 Pro](L135), [built on activation probes](L136). A nice public service. Users can of course run the model without them, but it's good to have the option.

#### In Other AI News

[American AI companies are now collaborating with the NSA](L139) to defend against foreign spies.

[The CIA is sharing intelligence briefings with leading AI labs](L140) and setting up a new unit to facilitate this. I didn't see counterintelligence mentioned as a theme, which is where I'd want the focus.

#### Show Me the Money

[OpenAI revenue is struggling, with ARR stuck at $50 billion in November](L142), not noticeably up from two months prior. WSJ says this was nearly 20% below expectations. I'm surprised; they have solid models.

[Talks for a merger between SpaceX and Tesla fell apart over price](L143). Tesla was down 10% on the news while SpaceX fell much less, which hints at which side the market thought was right.

[SemiAnalysis reports GPU rental prices for B300s and GB300s fell 10%](L144) MoM in November, due to rising supply rather than low demand. [That drop has probably now fully reversed.](L145)

[[IMG10]]

> [Matthew C. Klein](L146): This annotated Nvidia price chart from @johnauthers needs to go into finance textbooks on the efficient market hypothesis

[[IMG11]]

#### Quiet Speculations

Benjamin Todd lays out data arguing that [‘unverifiable’ tasks won’t stop AI progress](L147). I agree this does not look like much of a practical barrier; if you disagree, his post is worth reading. [Roon agrees](L148), and is optimistic about future progress in alignment, more so than I am.

[T. Greer offers thoughts on human agency](L149). Humans want and need agency over their lives but increasingly lack it even before AI. What Greer and Ivan Vendrov call ‘[the terror at the labs](L150)’ is that those building AI feel they have no agency either: the race dynamics force them to build it before someone else does, and even in materially good outcomes they struggle to imagine human agency surviving.

[Joe Weisenthal and Tracy Alloway](L151) posed 24 questions about AI, from ‘Is AI a normal technology?’ and ‘Will one lab break out from the pack?’ to ‘Can Claude create a lock it can’t pick?’ and ‘Does your company feel locked into any one model maker?’ Worth thinking through yourself.

A few of my answers: I don't think AI is a normal technology. Yes, models can pursue goals the prompter didn't intend; we've seen it. I can't name a computer job no AI could ever do better than the best human, and probably neither can you. Whether one lab breaks out is unknown, though a full recursive self-improvement scenario strongly suggests it. There will be money in non-frontier models, but bundled with other services. ‘Good enough’ intelligence exists for many individual tasks, but not overall. And I don't feel locked into any model maker.

#### Quickly, There’s No Time

[Shane Legg once again adjusts his AGI timeline, now 70% by 2028](L152).

> [Samir](L153): 17 years at 50%. Then up 15 points, then another 5 in two weeks. At this rate, Shane Legg will be at 100% by March 3, 2027.

#### The Week in Audio

- [Jacob Coxon explains Anthropic](L190) (2 min).
- [Barack Obama recalls his first warnings about AI from Elon Musk and Sam Altman](L191), [in his interview with Ezra Klein](L192). Obama is optimistic about cooperating with China on safety.
- [Nate Silver breaks down Jensen Huang’s Senate hearing](L193), calling it ‘disastrous.’
- [Odd Lots on the need to move to post-quantum cryptography.](L194)
- [Serious Trouble briefly covered Jensen Huang’s testimony](L195); Ken White argued Huang should have taken the Fifth. I doubt that's realistic for a sitting Nvidia CEO.
- [Senator Kennedy reflects on Jensen Huang](L196) and chip exports.
- [Daniela Amodei talks to Nicholas Thompson](L197).

#### The Lighter Side

[I like this idea of an ‘optimists archive’](L234), to sit alongside the pessimists archive.

[Are you already hired?](L235)

> [Robert Long](L236): okay, this is funny

[[IMG14]]

[Sorry about the inevitable consequences of your actions, man](L237).

[[IMG15]]

[The people know what they want and they are wise.](L238) [Try it for free](L239).

[[IMG16]]

I bet it did not go great.

> [thebes](L240): found alignment eval at neurips

[[IMG17]]

[Yes, it be like this](L241).

> [Ana Hawryluk](L242): ok lol

[[IMG18]]

<!-- cost: {"input_tokens": 28927, "output_tokens": 14391, "usd": 0.4035} -->
