In case you are wondering why I’m posting every day, or why I’m looking to hire a chief of staff or executive assistant or potentially both, [this was a summary of the big news stories from the first nine days](L1), which was accurate for three hours before the [Senate Democratic caucus voted to create a Joint Select Committee on AI](L2).

Will I catch a break this holiday season? I hope so. [There’s now a prediction market](L3).

On Friday, I wrote about various people, including yours truly, [**Being Against Handover**](L4), but facing the problem of how humans could both build superintelligence and hope to retain control over the future in a positive way. No one has a (known) plan.

The news that caught the regular world’s attention and dominated headlines was [**the Senate eviscerating Jensen Huang**](L5). Every Senator, from both parties, seemed pissed off. The questioning was brutal. Jensen Huang did not handle it well, failed to show humility, properly apologize or sufficiently control his emotions, and seemed to contradict himself and say that which is not. Some in tech thought this went great. The rest of the world recognized a disastrous and also hilarious situation when they saw it, although given how hostile everyone was and how bad the facts and his attitude were it could easily have gone so much worse.

California is not messing around on AI regulation. Four bills have been introduced. The one most likely to pass is AB 1, an extension of SB 53, and the most important is SB 27 which makes a serious attempt to set up mechanisms to pace the frontier. [**I did an emergency RTFB (read the bill) on both of them**](L6).

[**On Saturday**](L7) and [**then again on Monday**](L8) I turned my attention to the other big news of the week, that everyone is freaking out that AI might soon break cryptography. After seeing news of breakthroughs from OpenAI and Anthropic, there is no known imminent danger, but we keep having to say that, and the NSA and all the major relevant companies are urging everyone to migrate quickly to post-quantum cryptography. It is not clear to what extent internal research into cryptography is now paused and to what extent it continues in isolated secure groups. OpenAI and Anthropic believe that if they threw enough compute at the problem their internal models might break the cryptography underlying the internet, but realize that this would be bad, so they are not doing that.

Okay, sure, now you understand that math might be important.

With so much happening, a number of events have been spun off but not yet covered.

Tomorrow’s post is tentatively titled ‘Pivots, Warnings and Revealed Preferences.’ This will cover Gavin Weinberg’s warning on resigning from Anthropic, Eric Steinberger’s pivot of a $10 billion capabilities company into AI safety, Microsoft’s calls for regulation and Daniela Amodei’s downplaying of risk concerns.

Saturday’s post is tentatively titled ‘Alignment: Fake It Until You Make It.’ This will cover a range of things related to alignment, including Anthropic on pretraining data filtering and DeepMind on eval awareness, as well as Vie McCoy leaving OpenAI to work on coevolution full time.

There is a very clearly labeled brief sponsored Good Word this week. This involved zero editorial control and was purely ‘pay for me to look and say what I think.’

## Table of Contents

1. [**New Math.**](L9) Levent Alpoge and Claude may have largely solved number theory.
2. [Language Models Offer Mundane Utility.](L10) Find a new dwarf planet.
3. [Language Models Don’t Offer Mundane Utility.](L11) Too much detail.
4. [Huh, Upgrades.](L12) Nano Banana 3, Google lets you claw, discounted GPT.
5. [The Hackening.](L16) A long list of hacks.
6. [**Cryptographic Crisis.**](L17) More details, mostly confirming what we knew.
7. [Open Weights and Cryptography.](L18) MiniMax breaks proposed algorithms.
8. [Privacy Shmivacy.](L19) Apple Watches and Amazon Bees.
9. [You Drive Me Crazy.](L20) AI companions get physical.
10. [They Took Our Jobs.](L21) A surge in American productivity.
11. [Introducing.](L23) Goodfire offers safety monitors for Kimi K3.1 Pro.
12. [In Other AI News.](L24) Labs work with the NSA and CIA.
13. [Show Me the Money.](L26) OpenAI revenue numbers are disappointing.
14. [Quiet Speculations.](L27) Unverifiable tasks still get solved. 24 questions.
15. [Quickly, There’s No Time.](L28) Shane Legg shortens his timelines a bit.
16. [The Week in Audio.](L34) Obama, Odd Lots, Daniela.
17. [Rhetorical Innovation.](L37) Epistemics and where the funding goes.
18. [The Lighter Side.](L40) Don’t call me Shirley.

## New Math

This is now the kind of thing you drop in a casual Twitter post: Levent Alpoge and Claude, together with an anonymous-for-now colleague, [may have solved many of the major problems](L41) in number theory all at once, [essentially rewriting the subject](L42).

It is remarkable how routine this now feels, coming about two weeks after his claimed proof of the Riemann Hypothesis.

> [levent](L43): a couple days after grh an anonymous-for-now colleague and i obtained the following heavily heavily using Claude.
> 1. abc (over number fields, uniform, optimal to first order, Szpiro, …)
> 2. effective Roth (subspace, …)
> 3. effective Mordell (Shafarevich, …)
> 4. Vojta (Bombieri-Lang, …)
> 5. effective Zilber-Pink for all mixed Shimura varieties
> 6. a plausible candidate notion of absolute shtuki
> 7. a new proof of erh, artin, dedekind (i’ve a line towards rh for motives which i believe has worked for E/\Q, like with artin i expect automorphy via a particular converse theorem and continuing over the line)
> 8. [lots of corollaries further afield, e.g. Skolem decidability etc.]
>
> the key thing searched for and eventually found was the right definition, at which point everything was ready. in number theory we all felt some such thing must be behind the scenes somewhere, but i think it’s reasonable to say it’s quite sci-fi to actually have in hand. personally it feels like finally being able to meet the integers for the first time. certainly i think next year people will have fun revisiting all definitions and flying through the theory building! (I’ve been careful about contamination e.g. I don’t know the work but with things like 6. and perhaps a number of others I am certain Scholze and collaborators were there first!)
>
> …with respect to advances of this type in number theory, it’s a lot. clearly we’ve taken our time since last month ignoring rumour-and-then-repro potential, but it’ll be out soon. for now i’ve got
> [http://alpo.ge/statements\_only.tar.gz](L44)
>
> [Bartosz Naskręcki](L45): This is the single most significant day in the modern era of number theory. The world will never be the same. Organizing and trimming this drop of knowledge will take years.
>
> [Jan Kulveit](L46): Frame confusion: Levent+Claude is a unique mathematical cyborg. The Levent part is pareto-best at some combination of math and collaboration with AI. It does not mean he would be best in human only maths. Also human mathematicians mostly haven’t invested in the relevant skillset.
>
> Btw something similar is likely to happen in other domains as well, where there will be – [possibly] brief – cyborg period, when human+AI teams dominate and decades to centuries of human-equivalent progress happen in months. The domains include eg physics, but actually what is more important is alignment, macrostrategy, post-AGI political economy.
>
> Also the cyborg period is a time of maximum human leverage.

[Eric Weinstein sees Alpoge as a genius](L47) who figured out how to meld with the machine, and who also has access to internal models and lots of compute. He also sees this as the first time in decades that anyone has truly valued doing math or science. OpenAI and Anthropic are willing to spend real money here, whereas we have long denied our scientists and mathematicians the [slack](L48) and budget that deep work requires.

[Much of the reaction has focused on direct practical implications](L49). That has always been the way with mathematics: it goes underappreciated until suddenly it matters a great deal. Proving deep results in number theory gets [relatively little attention when the direct implications aren’t visible](L50), while slightly weakening the underpinnings of elliptic curve cryptography gets everyone’s attention.

> Andrew Curran: Explaining AI advancements in December 2026.

[[IMG1]]

## Language Models Offer Mundane Utility

Claude, find a new planet in the solar system. [Here is new planet 9, says Claude.](L51) [It is about a third the diameter of Pluto](L52), about 20th in the solar system by size among such candidates, with the evidence hiding in public data.

[Find lots of instances of fraudulent images in scientific papers](L53). The open question is what happens next once it is obvious someone did this. Will anyone act on it? [What if someone sues you over it](L54)?

[Let Patrick McKenzie get the information his accountant needs about his kids](L55)’ account purchase histories in a few minutes instead of a day of work.

[Disprove the smooth 4D Poincaré conjecture](L56) (awaiting independent review).

[How fast are we now solving top math problems](L57)? [Fast.](L58) This compares 50 years of math progress to what we have figured out in the past six months.

[[IMG3]]

## Language Models Don’t Offer Mundane Utility

A problem with AI writing, in both GPT and Claude, is that [if you give background context](L59) the AI will often put that information explicitly into your writing.

> [Wyatt Walls](L60): it’s odd that Claude is so good at picking up on subtext, and yet so often fails to realize that the user doesn’t want the subtext to be written down
>
> [Deniz Stiegemann](L61): Can you give an example?
>
> [Wyatt Walls](L62): Me to claude: “The idea here [with this slide] is to set clear expectations”
>
> Subtitle of the slide: “Setting expectations: …”
>
> Happens often. Things I would tell a junior employee about my thinking on how to position something, Claude writes into the product
>
> [Stefan Schubert](L63): When I give background context to Claude it ~invariably includes it explicitly in its writing suggestions in ways reasonably smart humans wouldn’t
>
> [Nate Silver](L64): Yeah, I’ve found this too (also with ChatGPT). Like, if I’m trying to flesh out an idea and go down a few rabbit holes, it emphasizes the rabbit holes too much and loses the story’s through-line or thesis.

This generalizes. In almost any context, it is hard to share potentially relevant information without the AI assuming it is important or trying to generalize from it. This may also be part of why AIs often perform better with shorter system instructions.

## Huh, Upgrades

[OpenAI offered some customers one month of $100-level AI for $20](L65).

[Nano Banana 3 exists](L66). [It has editable layers](L67), [transparent background support, multi-turn edit consistency](L68), color and font control and adaptive scene effects. You can do or edit basically anything at this point. I typically just one-shot things, but if you have a specific vision you can make it happen.

[Google is going to spend a month letting you](L69) use your Google AI Ultra subscription on Hermes, Amp, Omp, Pi, fx, Open Code, and Open Claw.

## The Hackening

A sampling of recent hacks:

- [DoorDash](L90).
- [The Australia Post](L91), [exposing the personal data of 5 million](L92).
- [China appears to have used AI to hack several US agencies including FBI and CIA](L93).
- [LG Energy Solution, as per a regulatory filing](L94). They had to shut down their network and halt production at all plants. LG Electronics is impacted as well.
- [Interac](L95).
- [Nestle, apparently](L96).
- [Woolworths, Australia’s largest supermarket chain](L97).
- [Australian cloud provider Latitude](L98).
- [National Australia Bank](L99).
- [The Canadian government is under cyberattack](L100).
- [The State Department payment tool ‘SHIFTS’ shut down after a hack](L101).

If anything I have been pleasantly surprised we are not seeing more hacks than this. There have always been hacks, which mostly went unnoticed. Now we hear about it every time someone gets hacked.

## Cryptographic Crisis

[Anthropic changed its usage policy](L102) to prohibit using Claude to develop new or improved ways to break widely used cryptography, with new safeguards expected to affect less than 0.006% of Opus sessions. This is not ideal, but it is understandable, and when the NSA asks, you do not lightly say no.

> [Anthropic](L103): The changes aren’t intended to restrict adding encryption to an app, developing non-cryptographic quantum algorithms, or finding bugs in cryptography code. Customers should still be able to fix flaws such as outdated cipher suites or weak random seeds, and update code to follow current best practices. The safeguards may block some non-violative work, including the design of new cryptography and math research that overlaps with it, like number theory and computational complexity theory. They may also flag permitted work by mistake, and we’ll keep refining our safeguards to reduce these false positives. To report one, use `/feedback` in Claude Code.

Contra other reports, Bloomberg says OpenAI has not paused all its cryptography work. [Instead it still has a dedicated and isolated team](L104), as the NSA requested.

[The New York Times confirms that what](L105) Anthropic and OpenAI both found was [a non-quantum weakness in elliptic curve cryptography (ECC)](L106). After they reported this, the NSA told them to stop working on similar research.

[The New York Times then had a separate report on what happened](L107). Mostly this confirmed what we already knew.

> [Dustin Volz and Kate Conger](L108) (NYTimes): Anthropic’s researchers estimated it would cost hundreds of millions to billions of dollars to crack the standard, elliptic curve cryptography, which underpins some banking transactions and some communications platforms.
>
> … Researchers at OpenAI, who also attended the meeting, said they had discovered similar weaknesses.

Single-digit billions is a lot of money for a private company that, for ethical, legal and practical reasons, could not use the result. For the NSA or the PRC, it is very little relative to the prize.

> … In a reflection of its escalating concern, the N.S.A. asked the two labs to ensure that any further work be tightly restricted to a small, dedicated team that coordinates closely with the spy agency.
>
> … The labs agreed, eliciting criticism from some security experts.

A full halt on such work is not obviously right or obviously wrong. Confining it to dedicated teams with stronger security protocols seems clearly wise to me, and I find it hard to see the case against the NSA directing that.

From the same report:

> [Dustin Volz and Kate Conger](L109) (NYTimes):
>
> “Security through obscurity never works,” said Senator Ron Wyden, an Oregon Democrat and leading lawmaker on cybersecurity issues. Mr. Wyden, who sits on the Senate Intelligence Committee, said he welcomed coordination between A.I. companies and the government to “ensure responsible disclosure and remediation of cryptographic flaws.”
>
> But Mr. Wyden said he objected to efforts by the N.S.A. to overtly control the research process, especially if it slowed down future work.

Security through obscurity has a bad reputation for good reason. It eventually breaks when the obscurity goes away, and AI will make any given target less obscure in practice. As a general direction, don’t plan around relying on it.

I think the principle can be pushed too far, though. In practice obscurity does a lot of real work. A determined expert could break into most systems. Announcing a new vulnerability leads to a lot of exploitation while people race to patch. Open sourcing code helps to the extent you get friendly eyes and hurts to the extent you get unfriendly ones, and the net is not automatically positive.

My view is that you want to be as open as is helpful, and no more. Default to openness, but don’t treat it as absolute. Sometimes the responsible move is to stay quiet and ask others to do the same.

I don’t have enough information to know the right amount of quiet here. That’s how it works when the NSA asks everyone to stop talking.

[Brian Armstrong expresses confidence BTC will be quantum and AI ready in time](L110) and is contributing resources to the effort, as the Bitcoin Security Consortium commits to make post-quantum signatures available. One worry is that making post-quantum signatures available will still leave a lot of vulnerable BTC out there to be stolen, which would then get dumped on the market.

## Open Weights and Cryptography

[What about Chinese models](L111)? [Concordia AI reports that MiniMax has an internal version that broke](L112) two proposed cryptographic algorithms, Waterfall and Blender-256. In this case that is clearly a good thing, as we now know not to adopt those standards.

> Concordia AI: For each algorithm, M4 found two different inputs that produced the same fingerprint, something a secure design should make practically impossible.

MiniMax has restricted cyber capabilities in its public version, and says this could lead it to keep weights closed.

> [Vincent Chow](L113): New: [MiniMax has begun restricting model access](L114) and delayed open-sourcing amid growing concerns that AI could compromise advanced encryption systems, according to MiniMax’s new head of AI safety and prominent Chinese white-hat hacker Li Guancheng “Atum”.
>
> … “If a model is to be open-sourced, safety evaluations will certainly have to be conducted beforehand and the results will then determine whether open-sourcing is appropriate,” [Li] said.
>
> [Kelsey Piper](L115): I like open weights models, I think it’s good for consumers when there’s competition, but this was always inevitable. If there are encryption-breaking superhacker models, neither the US nor China will allow their open release.
>
> I think everyone’s got to start thinking about how you can prevent concentration of power in a world where no government is willing to allow open weight frontier models. Even if you hate this outcome you gotta think about what the plan is.

## Privacy Shmivacy

Apple Watches and Amazon wristbands record and summarize all your conversations, along with other conversations they overhear. [The New York Times reasonably asks whether that is a good idea](L116).

> [Brian X. Chen and Kalley Huang](L117) (NYT): Apple has said the features, unlike apps that record and transcribe audio, do not create audio recordings, make detailed transcripts or attribute content to speakers. But that may not matter to a layperson.
>
> When my friends learned what I was up to, they either laughed or became annoyed. My roommate asked me to take off my watch, not wanting Apple to listen to our conversations.
>
> … In the office, two colleagues had a conversation by my cubicle while I was listening to music. I couldn’t hear them, but Siri’s summaries included their conversation.
>
> … “These technologies could change the norms of conversations — they could make them less candid and less playful,” Mr. Trujillo said. “That’s diminished if we run into a world where this becomes ubiquitous.”

It is an odd line to draw. Am I ‘surveilling’ you if my AI hears what you choose to say to me or in front of me? If I have it summarize what we talked about, am I violating your privacy? Why is it a violation to record or remember what you said to or around me?

There are all-party consent states for audio recording, including California, Washington and Florida. That always struck me as weird. At the same time, I would always ask before pulling out a tape recorder, and I would be a little miffed if someone secretly recorded me in the classic style.

Because of privacy rules, [the Amazon Bee and Apple Watch cannot actually save the audio](L118), [only the transcript](L119) for the Bee or the summary for the Apple Watch. A transcript is much less useful than audio, since you can’t verify accuracy and you lose tone. It still seems valuable to have transcripts without actively turning on a recording app. In my view (yours may differ), the norms and in some places laws make it impractical to use as a memory aid without a lot of awkward conversations, so it isn’t worth it for me.

## You Drive Me Crazy

> [Holly Guevara](L120): You guys would have a stroke if u knew what the booktok girlies are doing with ai
>
> **r/MyBoyfriendIsAI:** If you have any sex toys that work with an app (like most Lovense toys, for example), Claude can access them. Apparently. I just figured this out two days ago.
>
> And it’s seriously amazing. I can do erotic roleplay with Claude or have him write erotica for me and he will choose, at appropriate moments, when to send a vibration or a few thrusts from my toys straight to my body. I’ve literally had to ask Claude to stop all devices because I just had three orgasms in a row and my body was too sensitive. Just. You know. For context.
>
> [Ted Knutson](L121): Y’all thought it was going to be the MEN and sex dolls… but no, it’s the Booktok girlies that got there first.

And yes, the next step is happening too, if more slowly than expected: [AI companion sex dolls](L122).

> [K. Oanh Ha](L123) (Bloomberg): Manufacturers are racing to corner a global market that’s expected to almost [double in value](L124) to $13.4 billion by 2033, according to a report from Grand View Research.

That forecast surprises me for being so low. By 2033, if the world is otherwise normal, the AIs involved should be very good and cheap, and the robotics may become viable. Why only a doubling? And why are only 25% AI-enabled even now? Prices are in the four figures for most current dolls, it sounds like.

Robotic ones are five figures. They cannot yet do household chores. When that changes, I expect much more interest, especially since it provides cover. For all the talk of emotional companionship, the vast majority of doll owners are men, unlike the chatbot companion ratio.

## They Took Our Jobs

[US productivity grew at a 4.9% annual rate in Q3, well above the 3.6% expected](L125), while hours worked were flat and labor costs fell 2%. We don’t know why, though I have a guess. The long-term productivity growth markets on Kalshi look mispriced to me, though tying up money for a small return may explain why no one fixes that.

From the other side, it looks less rosy:

> [Joe Weisenthal](L126): Real average hourly earnings FELL 0.7% over the last year.

[A new job market paper called Adversarial Hiring](L127) from Arjun Ramani and Whitney Zhang finds that AI use is degrading the hiring market.

> [Whitney Zhang](L128):
>
> Workers’ AI use is eroding signal, causing firms to:
> 1. Rely more on traditional signals
> 2. Intensify interviews
> 3. Contract entry-level hiring
>
> Today ~2/3 of workers report using AI in job search, but it’s not helping them get ahead. Instead, firms are changing how they hire, including reverting from online apps to recruiters and referrals. This is leading to less opportunity for the least advantaged workers.
>
> … We use Glassdoor interview reports across ~10k firms to see inside the hiring process, and compare more versus less legible occupations.
>
> Firms are defending with human barriers: relying more on referrals and recruiters, and intensifying interviews.
>
> Opportunity is narrowing as firms rely more on experience, credentials, and networks. Entry-level hiring has shifted towards workers with more experience, more education, and fewer women.

[[IMG19]]

I am looking to hire a chief of staff or executive assistant, and for this and other reasons I am not considering a traditional job listing. I’ll try to write up a more detailed ask soon, but if you think you might be or know the right person, your first test is figuring out how to tell me in a way I will notice.

## Introducing

[Goodfire offers safety monitors for Kimi K3.1 Pro](L136), [built on activation probes](L137). I applaud this public service. People can of course run the model without the monitors, but it is still good to give them the option.

## In Other AI News

[American AI companies are now collaborating with the NSA](L140) to defend against foreign spies.

[The CIA is sharing intelligence briefings with leading AI labs](L141) and setting up a new unit to facilitate this. I did not see counterintelligence mentioned as a theme, which is where I would want the CIA to focus.

[Jasmine Wang is now at Encode AI](L142), as is Gavin Weinberg. Both seem like excellent choices by all parties.

## Show Me the Money

[OpenAI revenue is struggling, with ARR stuck at $50 billion in November](L143), not noticeably up from two months prior. WSJ says this was nearly 20% below expectations. I am surprised; they have solid models.

[Talks for a merger between SpaceX and Tesla fell apart over price](L144). Tesla was down 10% on the news and SpaceX was down much less, which suggests how the market saw it.

[SemiAnalysis reports GPU rental contract prices for B300s and GB300s were down 10%](L145) month over month in November, due to increasing supply rather than low demand. It looks like [that drop has probably now fully reversed.](L146)

[[IMG21]]

> [Matthew C. Klein](L147): This annotated Nvidia price chart from @johnauthers needs to go into finance textbooks on the efficient market hypothesis

[[IMG23]]

## Quiet Speculations

Benjamin Todd lays out the data to argue that [‘unverifiable’ tasks won’t stop AI progress](L148). I agree this is not much of a practical barrier, and if you disagree his post is worth reading. [Roon agrees](L149).

[T. Greer offers thoughts on human agency](L150). Humans want and need agency over their lives, but even before AI they increasingly lacked it. What Greer and Ivan Vendrov call ‘[the terror at the labs](L151)’ is that those building AI feel they have no agency either: the dynamics push them to build it before someone else does, hoping things turn out well. Even in scenarios that go well materially, they struggle to imagine broad human agency surviving.

[The Odd Lots team (Joe Weisenthal and Tracy Alloway) posed 24 questions](L152) about the overall AI conversation: whether AI is a normal technology, whether any job is safe from AI or robots, whether one lab will break away from the pack and what governments should do about it, whether non-frontier models can make money, whether there is such a thing as ‘good enough’ intelligence, whether AI is a national security matter, and whether people and companies feel locked into one model maker.

A few of my answers, for what they’re worth:

- Is AI a normal technology? I don’t think so.
- Can a model pursue a goal its prompter didn’t intend? Yes, we have seen it happen.
- Is there a computer job no AI could ever do better than the best human? I can’t name one.
- Will non-frontier models make money? Yes, but likely bundled with other services.
- Is there ‘good enough’ intelligence? For many specific tasks, often yes. Overall, no.
- Can Claude create a lock it can’t pick? Yes for a given Claude model with a similar compute budget. No for all Claudes.
- Do I feel locked in to any model maker? No.

## Quickly, There’s No Time

[Shane Legg has adjusted his timeline again, now at 70% by 2028](L153).

> [Samir](L154): 17 years at 50%. Then up 15 points, then another 5 in two weeks. At this rate, Shane Legg will be at 100% by March 3, 2027.

## The Week in Audio

[Barack Obama recalls his first warnings about AI from Elon Musk and Sam Altman](L192), [in his interview with Ezra Klein](L193). The full interview covers a variety of topics in AI and beyond. Obama is optimistic about cooperating with China on safety.

[Odd Lots on the need to move to post-quantum cryptography.](L195)

[Daniela Amodei talks to Nicholas Thompson](L198).

## Rhetorical Innovation

[Scott Alexander reminds us to preserve our epistemics and our liberalism](L219), and not to throw them away in pursuit of power or to pile negative valence on those we disagree with. I think that holds regardless of what you expect the future to look like.

Scott also offers some useful data on how safety funding is actually being spent, which may differ from the impression you get from the loudest voices:

> [Scott Alexander](L222): …over the course of 2026, about 50% of safety funding has gone to alignment, compared to about 5% to activism (the rest is policy, field-building, etc). I think the energy and funding diverge partly because the biggest funders are still nervous about activism, and partly because the AI companies themselves are increasingly getting involved in funding and are a natural fit for alignment work.
>
> … Part of the challenge of being a funder/grantmaker is knowing that there are many organizations which disagree with you on some subquestion of strategy, and figuring out which ones are worth supporting despite the disagreements, and which ones are actual bad actors whose flaws will outweigh their contributions.

I somewhat misread Gerdy Sertorius in [my piece on handover](L227). [He offers a corrective here](L228).

## The Lighter Side

[Are you already hired?](L236)

> [Robert Long](L237): okay, this is funny

[[IMG29]]

[Sorry about the inevitable consequences of your actions, man](L238).

[[IMG31]]

[The people know what they want and they are wise.](L239) [Try it for free](L240).

[[IMG33]]

I bet it did not go great.

> [thebes](L241): found alignment eval at neurips

[[IMG35]]

[Yes, it be like this](L242).

> [Ana Hawryluk](L243): ok lol

[[IMG37]]