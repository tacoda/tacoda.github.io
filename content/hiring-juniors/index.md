---
title: Hiring Juniors in the Age of AI
seo_title: Hiring Juniors in the Age of AI · Ian Johnson
description: 'The coding exercise stopped measuring anything. An interview loop built on comprehension instead: hand them agent output and ask whether it should merge. By Ian Johnson.'
social_title: Hiring Juniors in the Age of AI
social_description: Stop asking if they can build it. Hand them agent output and ask whether it should merge.
twitter_description: Stop asking if they can build it. Hand them agent output and ask whether it should merge.
og_type: article
author: Ian Johnson
voice_register: informational
fonts: mono
styles:
- letterpress/core-diagrams.css
- letterpress/links.css
layout: letterpress
eyebrow:
- Harness Engineering
- Hiring Juniors
- the interview kit
headline: Stop asking whether they can *build it*.
standfirst: 'The junior loop rested on one signal: give them a small problem, see if working code came back. That signal is gone. Allow the agent and everyone passes. Ban it and you measure a condition that will never occur again in their career. So most teams picked the ban, and they now screen hard for a skill they do not want. The replacement is direct: hand them the agent''s code and ask whether it should merge.'
provenance:
- who it's for · the lead designing a junior loop, and the hiring manager who has to defend it
- interview kit · [`github.com/tacoda/fulcorum-hiring-juniors`](https://github.com/tacoda/fulcorum-hiring-juniors)
- assumes · you have already decided to hire juniors. That argument is [a separate talk](/senior-2031/)
- reuses · the defect taxonomy and rubric from [reverse-review](/reverse-review/), as the interview instrument
- costs · about 90 minutes of candidate time, and rather more of yours
signals:
- swatch: pass
  term: Visible in an hour
  desc: Reading a change, naming a failure class, asking before assuming, holding a position. Test these.
- swatch: warn
  term: Visible over weeks
  desc: Follow-through, coachability, whether feedback lands twice. No interview format reaches these.
- swatch: block
  term: Never visible
  desc: Rate of improvement, the single most predictive variable for a junior. §9 is what to do about that.
mermaid: true
toc_label: Document sections
sections:
- id: s-0
  num: '0'
  meter:
  - 0
  - 0
  - 0
  - 0
  meter_label: The break
  aria_label: The broken signal
  title: The broken signal
  heading: Both branches are bad, and everyone took the worse one
  thesis: The coding exercise measured production. Production is now free, so the exercise measures either nothing or the wrong thing, depending on which rule you picked.
  chips: []
- id: s-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  meter_label: Retire it
  aria_label: Take-home
  title: The take-home is dead
  heading: The unsupervised take-home cannot be saved
  thesis: Not because candidates cheat, but because authorship is no longer attributable, and no honour system fixes an unfalsifiable claim.
  chips: []
- id: s-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: Bandwidth
  aria_label: What a stage can see
  title: What a stage can see
  heading: Be honest about what each stage can see
  thesis: An interview is a low-bandwidth, high-noise channel. It always was. The useful move is matching each stage to something it can resolve.
  chips: []
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: 45 minutes
  aria_label: The exercise
  title: The core exercise
  heading: Forty-five minutes on code they did not write
  thesis: One agent-written change with one planted defect. The agent stays fully available. Do not ask them to fix it. Ask whether it should merge.
  chips:
  - kind: agent
    label: agent
    text: allowed, encouraged
  - kind: gate
    label: ask
    text: should this merge
  - kind: rule
    label: defect
    text: exactly one, sometimes zero
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: Four points
  aria_label: Scoring
  title: Scoring it
  heading: Score it on the rubric you already train with
  thesis: 'Same four points as [reverse-review](/reverse-review/), which gives the interview a property most interviews lack: it predicts performance on the programme you will put them through.'
  chips: []
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: 90 minutes
  aria_label: The loop
  title: The rest of the loop
  heading: The rest of the loop, in two more stages
  thesis: Ninety minutes of candidate time, total. If your loop is six hours, the extra five are measuring stamina.
  chips: []
- id: s-6
  num: '6'
  meter:
  - 1
  - 0
  - 0
  - 0
  meter_label: Cut these
  aria_label: Stop
  title: Stop screening for
  heading: Five things that have stopped carrying information
  thesis: Some were always weak, but all five are now close to zero, and two of them mislead.
  chips: []
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Watch for
  aria_label: Start
  title: Start screening for
  heading: Five things worth more than they used to be
  thesis: All five are observable in the ninety minutes above, and none require the candidate to already know your stack.
  chips: []
- id: s-8
  num: '8'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: Noise
  aria_label: Noise
  title: Noise and fairness
  heading: What you will measure by accident instead
  thesis: A comprehension exercise has its own biases, and they are manageable only if you name them first.
  chips: []
- id: s-9
  num: '9'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: The payoff
  aria_label: The real fix
  title: The real fix
  heading: The interview is not where the accuracy comes from
  thesis: You cannot see rate of improvement in ninety minutes, but you can see it in thirty days. Spend where the signal is.
  chips: []
footer:
- '**Hiring Juniors in the Age of AI**, an interview kit. **Ian Johnson**, *Harness Engineering*.'
- Exercises, keys and scoring sheet · [`github.com/tacoda/fulcorum-hiring-juniors`](https://github.com/tacoda/fulcorum-hiring-juniors)
- Assumes · [Who's going to be senior in 2031?](/senior-2031/), which is the argument for hiring at all
- Uses · [Reverse-review](/reverse-review/) (taxonomy and rubric) · [The Mentor's Playbook](/mentors-playbook/) (calibration)
- Leads into · [The First Ninety Days](/first-ninety-days/) · [The Seniority Ladder](/seniority-ladder/)
---

## Both branches are bad, and everyone took the worse one {#s-0}

```code {caption="what the classic junior screen now measures" tag="warn" tagtext="pick one"}
⟦dim⟧AGENT ALLOWED⟦/dim⟧
  everybody produces working code
  ⟦warn⟧→ measures: prompting speed, and only at the low end⟦/warn⟧
  ⟦warn⟧→ discriminates: barely, and mostly on typing⟦/warn⟧

⟦dim⟧AGENT BANNED⟦/dim⟧
  some produce working code from memory
  ⟦block⟧→ measures: unassisted recall under observation⟦/block⟧
  ⟦block⟧→ a condition that will never recur in the job you are hiring for⟦/block⟧
```

The banned branch feels rigorous, which is why it won. Look at what it selects for: candidates who best simulate a working environment that no longer exists. Because of that, it also selects against people who have already adapted to the one that does. If your team writes code with an agent every day, an interview that forbids one is not a higher bar. It is a different bar, pointed somewhere else.

The fix is not a cleverer puzzle. It is noticing what you wanted all along: whether this person can tell right from plausible. That skill is testable in forty-five minutes, and always was. Nobody bothered because the proxy used to be cheaper.

{{< takeaway label="The reframe" >}}

Old question: can you produce a correct change? New question: can you tell whether a change is correct? The second one was always the job. It just used to be inseparable from the first.

{{< /takeaway >}}

## The unsupervised take-home cannot be saved {#s-1}

A take-home now returns a well-structured, tested, documented submission from almost everyone, and the artifact cannot say who understood it. Asking candidates not to use an agent penalises the honest ones. That is bad design in any process, and worse in a process about integrity.

There is a partial rescue that some teams use: let them use anything, then spend thirty minutes interrogating the submission. That works, and is strictly worse than skipping the take-home and spending the same thirty minutes on material you prepared. You lose nothing and you stop asking for six hours of unpaid work whose output you have decided to ignore.

{{< callout label="What the take-home was measuring" >}}

Filtering by willingness to spend a weekend, which correlated with enthusiasm and also with not having caring responsibilities, a second job, or a current employer. That was always a cost. It is now a cost with no matching signal, which makes the decision easy.

{{< /callout >}}

## Be honest about what each stage can see {#s-2}

{{< tablewrap caption="resolution by stage" >}}
| Stage | Can resolve | Cannot |
| --- | --- | --- |
| Résumé | Exposure. Whether they finished something hard once. | Anything about judgment. Stop reading it for that. |
| ⟦row class='flag'⟧Unsupervised take-home | Nothing attributable. | Everything. See §1. |
| Comprehension exercise | Reading, classification, hedging behaviour, whether they check. | Whether they improve with feedback. |
| Pushback probe | Whether a position survives disagreement. | Whether it survives disagreement from their manager, six months in. |
| Ambiguity probe | Whether they ask before assuming. | Whether they keep asking once it is socially expensive. |
| ⟦row class='total'⟧Every stage combined | A rough floor on comprehension today. | Rate of improvement, which is what you are buying. |
{{< /tablewrap >}}

That last row is the honest summary of the whole page. You are hiring a junior for their trajectory, and trajectory is a derivative that no single point can show you. Everything below extracts the best available point estimate. Section 9 covers why the point estimate was never going to be enough.

## Forty-five minutes on code they did not write {#s-3}

{{< sequence >}}
none | Sent ahead | Tell them the format in advance, in writing. Surprise measures composure, not judgment, and you are not hiring for composure under surprise.
none | 0:00 → 0:05 | Context: what the program is for, what the ticket asked for, what the business rule is. State the business rule up front. Withholding it tests telepathy.
pass | 0:05 → 0:25 | They read. Anything goes: run it, test it, ask the agent, ask you. Say out loud that you expect them to use the agent, because half will assume it is a trap.
warn | 0:25 → 0:40 | The verdict, and the defense. Merge or not, and why. Then you push, once, on whatever they were most confident about.
block | 0:40 → 0:45 | Tell them the answer, and what you were watching for. Every candidate leaves knowing something. This costs five minutes and is the reason people speak well of your process.
{{< /sequence >}}

### Choosing the material

- **Self-contained, ~60 lines, common language.** Offer a choice of two languages. A defect in your stack tests familiarity with your stack, which is not what you are hiring a junior for.
- **One defect, from the taxonomy.** A policy inversion or a test that cannot fail are the two best for this purpose. Both are invisible to the suite, and neither requires local knowledge once you have stated the business rule.
- **About one candidate in four gets a clean diff.** And you say nothing about it. Correctly approving a clean change, with reasons, is a full pass and the most informative outcome you can get.

{{< callout label="The clean diff is not a trick" >}}

If every candidate's diff is defective, word gets out within a month and you are testing whether people were briefed. And a candidate who finds a bug in a correct change has told you something serious. They will do that to their colleagues' work every week for years.

{{< /callout >}}

## Score it on the rubric you already train with {#s-4}

{{< tablewrap caption="what to write down, per candidate" >}}
| Point | For a junior hire, read as |
| --- | --- |
| Found | Baseline. Nice to have, and the least predictive of the four at this level. |
| Proved | Did they check, or assert? A candidate who says "let me run it" unprompted is showing you a habit, not a result. |
| Classified | Rare in a junior and a genuine signal when present. Do not require it. |
| ⟦row class='total'⟧Durable fix | Almost never present, and that is expected. If someone asks "what would stop this happening again", that is a strong hire signal on its own. |
{{< /tablewrap >}}

Weight *proved* above *found* for a junior. Finding the defect is partly luck at this level. Going and checking before committing to an answer is a disposition, and disposition is what survives training. Take the candidate who misses the defect and says "I am not sure about this line, here is how I would find out". If the method they name is the right one, that beats spotting the defect and not saying why.

{{< takeaway label="Two people, written first" >}}

Two interviewers, independent written scores before discussion, same as the calibration drill in [the mentor's playbook](/mentors-playbook/). Interview debriefs anchor even harder than review sessions do, because the second person usually has less material.

{{< /takeaway >}}

## The rest of the loop, in two more stages {#s-5}

{{< sequence >}}
pass | 25 min · one thing | One thing they built or worked on. Not "tell me about it": *what would you do differently, and what did you not understand at the time?* The second half of that question separates people, and someone whose project was mostly agent-written can answer it without lying.
warn | 20 min · ambiguity | Hand over a two-sentence spec with a hole in it. Not a puzzle, a genuine omission: what happens to a refund on a cancelled order. Watch for whether they ask or assume. Assuming is not disqualifying; assuming *silently* is the signal.
{{< /sequence >}}

That plus the exercise is the loop. Everything else people put in a junior process is measuring something you cannot act on or something you already know. That covers the system design round, the second technical screen, and the culture panel. Cutting them costs you nothing and buys you a candidate pool that has not been ground down before day one.

## Five things that have stopped carrying information {#s-6}

{{< sequence >}}
block | Syntax recall | Whiteboard-from-memory API questions. Weak in 2015, worthless now, and negatively correlated with people who have spent their time on harder things.
block | Algorithm puzzles | This measures preparation, and preparation is now nearly free and wholly automated. You end up ranking candidates on how recently they ground through a practice set.
block | Build a small app | This measures prompting. It works as a warm-up if you enjoy it, but it is not evidence.
block | Side-project portfolio | This once proxied for curiosity. Now it proxies for having had unstructured time, since the artifact costs a weekend to produce regardless of understanding. Ask about one project in depth instead of counting them.
block | "Explain this code" as a quiz | Asking someone to narrate what a function does tests what the agent does best. Ask what would make it *wrong*, which is the question the model cannot answer for you.
{{< /sequence >}}

## Five things worth more than they used to be {#s-7}

{{< sequence >}}
pass | Calibrated doubt | "I don't know" followed immediately by how they would find out. The pair is the signal; either half alone is not.
pass | Observed vs inferred | Do they distinguish "I ran it and saw" from "I think it does"? People who keep that boundary clean under mild pressure are rare and trainable into everything else.
pass | Asks about the rule | Reaching for the business rule rather than the algorithm: the single most transferable instinct on this list, and the one the agent structurally lacks.
pass | Holds, or folds well | Under one round of pushback: do they hold with a reason or concede with a reason? Both are fine. Silent capitulation is the thing to note.
pass | Notices the hole | Spots the missing case in the spec without anyone pointing at it. Cheap to test, hard to fake, and it is most of what a first year of usefulness consists of.
{{< /sequence >}}

{{< takeaway label="One question that does a lot of work" >}}

"What would have to be true for this to be wrong?" Ask it in the exercise and again about their own past project. It is the same question the mentor asks in reverse-review. A strong answer here forecasts a strong first quarter instead of just correlating with one.

{{< /takeaway >}}

## What you will measure by accident instead {#s-8}

- **Familiarity with your stack.** Offer two languages, keep the program self-contained, and state the business rule out loud. Anything the candidate has to already know about your domain is measuring prior access, not aptitude.
- **Thinking aloud.** Fluent narration is a separate skill from close reading, and it is unevenly distributed for reasons unrelated to engineering. Let people work in silence and ask at the end. Read the written verdict, not the monologue.
- **Surprise.** Send the format in advance. A candidate told what to expect shows you their judgment; one who was not shows you their startle response.
- **Your own defect.** If you wrote the planted defect and find it obvious, you have lost the ability to judge its difficulty. Have someone else on the team attempt it cold first, and time them.

{{< callout label="The one that will bite you" >}}

Interviewers who cannot themselves name the defect class will grade on whether the candidate reached their conclusion. Anyone running this exercise should have run the exercise, from the other chair, at least once.

{{< /callout >}}

## The interview is not where the accuracy comes from {#s-9}

Every organisation unhappy with its junior hiring lengthens the interview. That does not work, because the variable that decides the outcome is not in the room. How fast does this person improve when told something? No format resolves that from a single sitting, and a sixth round does not get you closer.

What does resolve it is a first month with a gate in it. If a new engineer is doing spoken claims from day one and a weekly rep from week three, day thirty tells you whether feedback lands. And it tells you from evidence rather than impression. That is a far better instrument than any interview, and it is available to anyone willing to run the first month on purpose.

```mermaid {caption="where to put the effort" tag="pass" tagtext="the conclusion"}
flowchart LR
%% declared bottom-up: the layout engine stacks the later subgraph first,
%% so BETTER is written first and renders under TYPICAL
  subgraph better["BETTER"]
    direction LR
    b1["2-stage loop, 90 minutes · low cost, honest resolution"] -- hire --> b2["a first month with a gate"]
    b2 ~~~ bwhen["problems surface at day 30, cheaply"]
  end
  subgraph typical["TYPICAL"]
    direction LR
    t1["6-stage loop, 6 hours · high cost, low resolution"] -- hire --> t2["unstructured first 90 days"]
    t2 ~~~ twhen["problems surface at month 7"]
  end
  class t2 warn
  class twhen block
  class b2,bwhen pass
```

None of this argues for a careless interview. It argues that the marginal hour is worth far more after the offer than before it. A team with a real [first ninety days](/first-ninety-days/) can afford a shorter loop. It is no longer asking the interview to do something interviews cannot do.

{{< takeaway label="Where to start" >}}

Replace the take-home with the forty-five minute exercise and change nothing else. It costs less of everyone's time than what it replaces, and it produces a scored artifact two people can argue over and get somewhere. In most loops it is also the only stage measuring the thing the job now consists of.

{{< /takeaway >}}
