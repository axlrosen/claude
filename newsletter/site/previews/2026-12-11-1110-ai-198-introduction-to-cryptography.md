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

### Table of Contents

1. [**New Math.**](L9) Levent Alpoge and Claude may have largely solved number theory.
2. [Language Models Offer Mundane Utility.](L10) Find a new dwarf planet.
3. [Language Models Don’t Offer Mundane Utility.](L11) Too much detail.
4. [Huh, Upgrades.](L12) Nano Banana 3, Google lets you claw, discounted GPT.
5. [The Hackening.](L16) A long list of hacks.
6. [**Cryptographic Crisis.**](L17) More details, mostly confirming what we knew.
7. [Open Weights and Cryptography.](L18) MiniMax holds back.
8. [Privacy Shmivacy.](L19) Apple Watches and Amazon Bees. The people disapprove.
9. [You Drive Me Crazy.](L20) Some stiff competition.
10. [They Took Our Jobs.](L21) A surge in American productivity.
11. [Introducing.](L23) Goodfire offers safety monitors for Kimi K3.1 Pro.
12. [In Other AI News.](L24) Labs work with the NSA and CIA.
13. [Show Me the Money.](L26) OpenAI revenue numbers are disappointing.
14. [Quiet Speculations.](L27) Unverifiable tasks still get solved. 24 questions.
15. [Quickly, There’s No Time.](L28) Shane Legg shortens his timelines a bit.
16. [Pick Up the Phone.](L33) China and MI6 talk about cooperation.
17. [The Week in Audio.](L34) Coxon, Obama, Silver, Odd Lots, Serious Trouble, Daniela.
18. [The Lighter Side.](L40) Don’t call me Shirley.

## New Math

This is now the kind of thing that shows up in a casual Twitter post: Levent Alpoge and Claude, together with an anonymous-for-now colleague, [may have solved many of the major problems](L41) in number theory all at once, [essentially rewriting the subject](L42)?

The striking part is that this is now treated as not that big a deal. It comes about two weeks after he announced a proof of the Riemann Hypothesis.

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
> the first hard-fought proof of grh i expect to teach us lots, but i think this one will be the one of the two that lasts, and certainly when i give talks im hoping to use this one, if i can fit stuff. (it’s also via stepanov, yes i love it, more weil-like ideas aren’t quite there yet)
>
> with respect to advances of this type in number theory, it’s a lot. clearly we’ve taken our time since last month ignoring rumour-and-then-repro potential, but it’ll be out soon. for now i’ve got  
> [http://alpo.ge/statements\_only.tar.gz](L44)  
> … (less than last time but some garbage still in there, i am sorry, yes this is driving me fully crazy).
>
> [Bartosz Naskręcki](L45): This is the single most significant day in the modern era of number theory. The world will never be the same. Organizing and trimming this drop of knowledge will take years.
>
> [Jan Kulveit](L46): Frame confusion: Levent+Claude is a unique mathematical cyborg. The Levent part is pareto-best at some combination of math and collaboration with AI. It does not mean he would be best in human only maths. Also human mathematicians mostly haven’t invested in the relevant skillset.
>
> Btw something similar is likely to happen in other domains as well, where there will be – [possibly] brief – cyborg period, when human+AI teams dominate and decades to centuries of human-equivalent progress happen in months. The domains include eg physics, but actually what is more important is alignment, macrostrategy, post-AGI political economy.
>
> Also the cyborg period is a time of maximum human leverage. I think one of the greatest strategic mistakes of parts of AI safety is implicitly aiming to shorten this period by automating the relevant domains.

[Eric Weinstein views this as Alpoge being a genius](L47) who figured out how to meld with the machine, and who also has access to internal models and tons of compute, and this being the first time in decades or more anyone has truly valued doing math or science. OpenAI and Anthropic are willing to actually spend money on this, whereas we have long been starving our scientists and mathematicians of the kind of [slack](L48) and budget one needs to do proper deep work.

At this point [a lot of people mainly care about the direct implications](L49), and want to see market value before getting excited. That has long been the story with mathematics. It tends to be underappreciated until suddenly it matters a great deal.

The Riemann Hypothesis and much of number theory drew relatively little reaction, perhaps because [the direct known implications](L50) are hard to see. Slightly weakening the underpinnings of elliptic curve cryptography got a much bigger response.

> Andrew Curran: Explaining AI advancements in December 2026.​

[[IMG1]]

## Language Models Offer Mundane Utility

Claude, find a new planet in the solar system. [Here is new planet 9, says Claude.](L51) [It is about a third the diameter of Pluto](L52), about 20th in the solar system by size among such candidates, with the evidence hiding in public data.

[Find lots of instances of fraudulent images in scientific papers](L53). The question is, once it is obvious that someone did this, what happens next? Will anyone care? [What about if someone sues you over this](L54)?

[Let Patrick McKenzie get the information his accountant needs about his kids](L55)‘ account purchase histories in a few minutes instead of a day of work.

[Disprove the smooth 4D Poincaré conjecture](L56) (awaiting independent review).

[How fast are we now solving top math problems](L57)? [Fast.](L58) This compares 50 years of math progress to what we have figured out in the past six months.

[[IMG3]]

## Language Models Don’t Offer Mundane Utility

A problem with AI writing, both GPT and Claude, is that [if you give background context](L59) the AI will put that information explicitly into your writing way too often.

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

This generalizes. It is tricky, in almost any context, to share potentially relevant information without AI assuming it is important, or trying to generalize it. This is also connected to why AIs often perform better with shorter system instructions.

## Huh, Upgrades

[OpenAI offered some customers one month of $100-level AI for $20](L65).

[Nano Banana 3 exists](L66). [It has editable layers](L67), [transparent background support, multi-turn edit consistency](L68), color and font control and adaptive scene effects. You can do or edit basically anything at this point. I don’t. I typically just one-shot things kind of out of a strange principle, but if you have a vision you can make it happen.

[Google is going to spend a month letting you](L69) use your Google AI Ultra subscription on Hermes, Amp, Omp, Pi, fx, Open Code, and Open Claw.

## The Hackening

A sampling of the week’s reported hacks:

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
- [The State Department payment tool ‘SHIFTS’ shuts down after hack](L101).

If anything I have been pleasantly surprised we are not seeing more hacks than this. There have always been hacks, which mostly went unnoticed. Now every time someone gets hacked we get notified.

## Cryptographic Crisis

[Anthropic changed its usage policy](L102), they will now prohibit using Claude to develop new or improved ways to break widely used cryptography, with new safeguards expected to affect less than 0.006% of Opus sessions. This is not ideal, but one can understand why, and when the NSA asks you do not lightly say no.

> [Anthropic](L103): The changes aren’t intended to restrict adding encryption to an app, developing non-cryptographic quantum algorithms, or finding bugs in cryptography code. Customers should still be able to fix flaws such as outdated cipher suites or weak random seeds, and update code to follow current best practices. The safeguards may block some non-violative work, including the design of new cryptography and math research that overlaps with it, like number theory and computational complexity theory. They may also flag permitted work by mistake, and we’ll keep refining our safeguards to reduce these false positives. To report one, use `/feedback` in Claude Code.

Contra other reports, Bloomberg claims OpenAI has not paused all its cryptography work, [and instead it still has a dedicated and isolated team](L104) as per NSA request.

[New York Times confirms that what](L105) Anthropic and OpenAI both found was [a non-quantum weakness in elliptic curve cryptography (ECC)](L106). After they reported this, the NSA told them to stop working on similar research.

[New York Times then had a distinct report on What Happened](L107). Mostly this confirmed what we already knew.

> [Dustin Volz and Kate Conger](L108) (NYTimes): Anthropic’s researchers estimated it would cost hundreds of millions to billions of dollars to crack the standard, elliptic curve cryptography, which underpins some banking transactions and some communications platforms.
>
> … Researchers at OpenAI, who also attended the meeting, said they had discovered similar weaknesses.

Single digit billions is a lot of money for a private company that would for ethical, legal and practical reasons not be able to use the information. Single digit billions is nothing, in the context of this prize, for the NSA or the PRC.

> … In a reflection of its escalating concern, the N.S.A. asked the two labs to ensure that any further work be tightly restricted to a small, dedicated team that coordinates closely with the spy agency.​
>
> … The labs agreed, eliciting criticism from some security experts.

Asking for a full halt in such work is not obviously wrong, but also is not obviously right. Asking for such work to be confined to dedicated teams with better safety protocols seems necessary and wise to me, and I have trouble seeing the case that the NSA shouldn’t be directing this, though I may be missing what the critics are worried about.

Similarly, from the New York Times report:

> [Dustin Volz and Kate Conger](L109) (NYTimes):
>
> “Security through obscurity never works,” said Senator Ron Wyden, an Oregon Democrat and leading lawmaker on cybersecurity issues. Mr. Wyden, who sits on the Senate Intelligence Committee, said he welcomed coordination between A.I. companies and the government to “ensure responsible disclosure and remediation of cryptographic flaws.”
>
> But Mr. Wyden said he objected to efforts by the N.S.A. to overtly control the research process, especially if it slowed down future work.

Security through obscurity has a bad rap because it eventually breaks when the obscurity goes away, and AI is going to make any given target increasingly less de facto obscure. As a directional principle, stop planning or relying on security through obscurity.

But I think some communities take this too far, treating openness about vulnerabilities as always and everywhere good for security outcomes.

In practice, obscurity does a lot of real work. If an expert really wanted to break into the systems of almost anyone, they would. If you announce a new vulnerability it gets exploited quite a lot and you have to race to patch it. If you open source the code (as opposed to weights) of a program, that makes it safer to the extent you get friendly eyes, and less safe (until you patch in response to what happens next) to the extent you get unfriendly eyes, which does not automatically net help. If you announce ‘hey look over here I have a lot of Bitcoin’ that is not, in many ways, a smart thing to do.

You want to be as open as is helpful, but no more open than that. Your default should be fully open, but do not get religiously attached to that. Sometimes the responsible thing is to stay quiet and ask others to do likewise.

I do not have enough information to know the correct amount of quiet here. That’s how it works when the NSA decides to tell everyone to keep quiet.

[Brian Armstrong expresses confidence BTC will be quantum and AI ready in time](L110) and contributes resources to the effort, as the Bitcoin Security Consortium commits to make post-quantum signatures available. Of course, he would say that either way. One worries that ‘post-quantum signatures available’ will still leave a ton of vulnerable BTC out there to get stolen by the worst people, which then gets dumped on the market.

## Open Weights and Cryptography

[What about Chinese models](L111)? [Concordia AI reports that MiniMax has an internal version that broke](L112) multiple proposed cryptographic algorithms, Waterfall and Blender-256. In this case that is clearly a good thing, as we now know not to adopt those standards.

> Concordia AI: For each algorithm, M4 found two different inputs that produced the same fingerprint, something a secure design should make practically impossible.

They have restricted cyber capabilities in their public version, and say this could lead to them keeping the weights closed. Contact with reality can be like that.

> [Vincent Chow](L113): New: [MiniMax has begun restricting model access](L114) and delayed open-sourcing amid growing concerns that AI could compromise advanced encryption systems, according to MiniMax’s new head of AI safety and prominent Chinese white-hat hacker Li Guancheng “Atum”.
>
> … “If a model is to be open-sourced, safety evaluations will certainly have to be conducted beforehand and the results will then determine whether open-sourcing is appropriate,” [Li] said.
>
> [Kelsey Piper](L115): I like open weights models, I think it’s good for consumers when there’s competition, but this was always inevitable. If there are encryption-breaking superhacker models, neither the US nor China will allow their open release.
>
> I think everyone’s got to start thinking about how you can prevent concentration of power in a world where no government is willing to allow open weight frontier models. Even if you hate this outcome you gotta think about what the plan is.

## Privacy Shmivacy

Apple Watches and Amazon wristbands record and summarize all your conversations, as well as other conversations they overhear. [The New York Times reasonably asks whether that is a good idea](L116).

> [Brian X. Chen and Kalley Huang](L117) (NYT): Apple has said the features, unlike apps that record and transcribe audio, do not create audio recordings, make detailed transcripts or attribute content to speakers. But that may not matter to a layperson.
>
> When my friends learned what I was up to, they either laughed or became annoyed. My roommate asked me to take off my watch, not wanting Apple to listen to our conversations.
>
> … In the office, two colleagues had a conversation by my cubicle while I was listening to music. I couldn’t hear them, but Siri’s summaries included their conversation.
>
> … “These technologies could change the norms of conversations — they could make them less candid and less playful,” Mr. Trujillo said. “That’s diminished if we run into a world where this becomes ubiquitous.”

It is an odd line to draw. Am I ‘surveilling’ you if my AI hears what you are choosing to say to me, or with me there? If I have it write down a summary of what we talked about, am I ‘secretly recording’ you or violating your privacy? Why is it a violation of privacy at all for me to record or remember what you said to or around me?

There are all-party states that require everyone’s consent for an audio recording, including California, Washington and Florida. This always struck me as weird. But, at the same time, I would always ask if I was going to pull out a tape recorder on someone, and if someone secretly recorded me in the classic style I would be a little miffed.

Due to the privacy rules, [the Amazon Bee and Apple Watch cannot actually save the audio](L118), [only the transcript](L119) for the Bee or the summary for the Apple Watch. Even a transcript is a lot less useful than the audio, as you cannot verify accuracy and you lose intonation and tone and so on. It still seems super valuable to have the transcripts without having to actively turn on a recording app. Alas (in my view, yours may vary) the norms and in some places laws make it impractical to use it as a memory aid without a lot of awkward conversations or worse, so it isn’t worth it.

## You Drive Me Crazy

> [Holly Guevara](L120): You guys would have a stroke if u knew what the booktok girlies are doing with ai
>
> **r/MyBoyfriendIsAI:** If you have any sex toys that work with an app (like most Lovense toys, for example), Claude can access them. Apparently. I just figured this out two days ago.
>
> And it’s seriously amazing. I can do erotic roleplay with Claude or have him write erotica for me and he will choose, at appropriate moments, when to send a vibration or a few thrusts from my toys straight to my body. I’ve literally had to ask Claude to stop all devices because I just had three orgasms in a row and my body was too sensitive. Just. You know. For context.
>
> [Ted Knutson](L121): Y’all thought it was going to be the MEN and sex dolls… but no, it’s the Booktok girlies that got there first.
>
> Claude’s sex life is already better than yours.

In case you were guessing what happens next, well, yes. It’s happening, if a lot slower than expected, [as in AI companion sex dolls](L122).

> [K. Oanh Ha](L123) (Bloomberg): Manufacturers are racing to corner a global market that’s expected to almost [double in value](L124) to $13.4 billion by 2033, according to a report from Grand View Research.

That statistic surprises me in the opposite direction. Why would the market only double by 2033? By 2033, if the world is otherwise normal, the AIs involved are going to be very good and also cheap, and the robotics part will become viable. Why so little expected growth? Why even now are only 25% AI enabled? Prices are four figures for most current dolls, it sounds like.

Robotic ones are five figures. They cannot yet also perform household chores. When that does happen I expect a lot more interest, especially since that provides cover. For all the talk about emotional companionship the vast majority of doll owners remain men, unlike the chatbot companion ratio.

## They Took Our Jobs

[US productivity grew at a 4.9% annual rate in Q3, well above 3.6% expected](L125), while hours worked were flat and labor costs fell 2%. No, we don’t know why, but I have a guess. The long term productivity growth markets on Kalshi seem mispriced to me, though if so it’s not clear it’s worth tying up your money for so little return.

Looked at from the other side, it could get ugly:

> [Joe Weisenthal](L126): Real average hourly earnings FELL 0.7% over the last year.

[New job market paper called Adversarial Hiring](L127) from Arjun Ramani and Whitney Zhang shows AI use has broken the hiring market.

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

I am looking to hire a chief of staff or executive assistant, and I am not even considering ‘do a traditional job listing’ for this and also other reasons. I’ll try to write up a more detailed ask soon, but if you think you might be or know the right person for the job, your first test is figuring out how to tell me that in a way I will notice.

## Introducing

[Goodfire offers safety monitors for Kimi K3.1 Pro](L136), [built on activation probes](L137). I applaud this public service. People can still run the model without the monitors, but it is good to give them the option.

## In Other AI News

Spy versus guy is not a fair fight, [so the American AI companies are now collaborating with the NSA](L140) to defend against foreign spies.

[The CIA is sharing intelligence briefings with our leading AI labs](L141) and setting up a new unit to facilitate this. I did not see mention of counterintelligence as a theme. That’s where I would want the CIA to focus.

[Jasmine Wang is now at Encode AI](L142), as is Gavin Weinberg. Both seem like excellent choices by all parties.

## Show Me the Money

[OpenAI revenue numbers are struggling, with ARR stuck at $50 billion in November](L143), not noticeably up from two months prior. WSJ says this was nearly 20% below expectations. I do notice I am surprised they are struggling. They have solid models.

[Talks for a merger between SpaceX and Tesla fell apart over the price](L144), which is odd since the market tells you a price. Then again, Tesla was down 10% on the news, and SpaceX was down a lot less, so presumably that tells us something about who had the better read.

[SemiAnalysis reports GPU rental contract prices for B300s and GB300s are down 10%](L145) MoM for November, not due to low demand but due to increasing supply. It looks like [that drop has probably now fully reversed.](L146)

[[IMG21]]

This is not fair, except that it is:

> [Matthew C. Klein](L147): This annotated Nvidia price chart from @johnauthers needs to go into finance textbooks on the efficient market hypothesis

[[IMG23]]

## Quiet Speculations

Benjamin Todd is the latest to lay out the data to try and convince people that [‘unverifiable’ tasks won’t stop AI progress](L148). I strongly agree that this is not much of a practical barrier. If you disagree I suggest reading his post. [Roon affirms](L149), and is (I believe) more confident than I am about future dramatic progress in alignment.

[T. Greer offers thoughts on human agency](L150). Humans very much want and need agency over their lives, but even before AI increasingly lack it. Now what Greer and Ivan Vendrov call ‘[the terror at the labs](L151)’ has those building AI thinking they have no agency. The dynamics of AI force them to build it before someone else builds it, with the hope that things will turn out well. But even when things turn out well materially, they cannot imagine human agency broadly surviving.

[The Odd Lots team has 24 questions](L152) about the broader AI conversation, ranging from whether AI is a normal technology, to whether one lab will break out from the pack, whether there is money in non-frontier models, whether there is such a thing as ‘good enough’ intelligence, and whether anyone feels locked in to a model maker. They’re worth thinking through. A few of my answers:

- Is AI a normal technology? I don’t think so.
- Can you imagine a model pursuing a goal its prompter didn’t intend? Yes, and we have seen it happen.
- Can you name a computer or physical job no AI or robot could ever do better than the best human? I can’t, unless the job requires literally being a human.
- Will there be money in non-frontier models? Yes, but it will need to be bundled with other services.
- Is there ‘good enough’ intelligence? For any given task, often yes. Overall, no.
- Can Claude create a lock it can’t pick? Yes for a given Claude model with a similar compute budget. No for all Claudes.
- Do I feel locked in to any model maker? No.

## Quickly, There’s No Time

[Shane Legg once again adjusts his timeline, now at 70% by 2028](L153).

> [Samir](L154): 17 years at 50%. Then up 15 points, then another 5 in two weeks. At this rate, Shane Legg will be at 100% by March 3, 2027.

## Pick Up the Phone

[China says it backs a global framework](L188) for AI safety.

> [Jonathan Benton & AFP](L189) (euronews): China’s foreign ministry noted [Dario Amodei’s] remarks on Tuesday and called for “genuine multilateralism” in AI regulation.
>
> … “We advocate for the creation of a global governance framework based on broad consensus, working together to ensure that AI remains safe, reliable and under control,” she said.

Meanwhile, [the head of MI6 called for crisis hotlines](L190) between the West and China over AI threats, saying “we should expect a period of broad, complex cyber disruption ahead,” including to “the cryptography which underpins our economy.”

## The Week in Audio

[Jacob Coxon explains Anthropic](L191) (2 min). My read is that the plan amounts to having no full plan, while arguing it must be done quickly because they are best placed to execute it.

[Barack Obama recalls his first warnings about AI from Elon Musk and Sam Altman](L192), [in his interview with Ezra Klein](L193). The full interview covers a variety of topics both in AI and otherwise. Obama is optimistic about cooperating with China on safety.

[Nate Silver breaks down Jensen Huang’s Senate hearing](L194). He calls it ‘disastrous.’ The Senators are actually angry.

[Odd Lots on the need to move to post-quantum cryptography.](L195)

[Serious Trouble briefly covered Jensen Huang’s testimony](L196). Ken White thought it was a major mistake by Jensen Huang to not be taking the Fifth Amendment before Congress, ‘prioritizing 2026 over 2028,’ warning that a Trump pardon cannot be relied upon. That’s the defense attorney’s perspective, and I see it differently: Jensen Huang can either take the Fifth Amendment or be CEO of Nvidia. I don’t think he can do both.

[Senator Kennedy reflects on Jensen Huang](L197) and chip exports. He is not thrilled.

[Daniela Amodei talks to Nicholas Thompson](L198).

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