---
title: The Bisect Drill
seo_title: The Bisect Drill · Ian Johnson
description: 'A 30-minute monthly exercise: one regression, two hundred commits, no agent. The procedure, the prediction card, five ways a bisect lies, and a four-point rubric. By Ian Johnson.'
social_title: The Bisect Drill
social_description: Two hundred commits, one regression, thirty minutes, no agent. Trains the skill agent-heavy codebases erode fastest.
twitter_description: Two hundred commits, one regression, thirty minutes, no agent. Trains the skill agent-heavy codebases erode fastest.
og_type: article
author: Ian Johnson
voice_register: informational
voice_english: ste
voice_first_person: 'exempt: reviewed 2026-08-27, kept impersonal by author decision'
fonts: mono
styles:
- letterpress/core.css
- letterpress/links.css
layout: letterpress
eyebrow:
- Harness Engineering
- The Bisect Drill
- 30 minutes, monthly
headline: Two hundred commits. *One of them did it.*
standfirst: Reading a diff and hunting a regression are different skills, and only one of them gets a weekly exercise. Agents are worst at hunting, because a hunt searches over states you must observe, not over text. That skill also decays fastest in a codebase where nobody on the team typed most of the history. Which is why this drill is thirty minutes, one real regression, a known answer, and the agent closed.
provenance:
- who it's for · anyone who has never driven a bisect under time pressure, which is most people until the night it matters
- seeded drills and answer keys · [`github.com/tacoda/fulcorum-bisect-drill`](https://github.com/tacoda/fulcorum-bisect-drill)
- what you need · a repo with real history, one regression whose fix you can already point at, a timer
- cadence · monthly, thirty minutes. [Reverse-review](/reverse-review/) trains reading; this trains hunting
- the agent · closed for the drill, open for real incidents. §9 says why that is not a contradiction
signals:
- swatch: pass
  term: The bound
  desc: A verified good commit and a verified bad one. Everything downstream is worthless without both.
- swatch: warn
  term: The search
  desc: Mechanical, logarithmic, and boring on purpose. A thousand commits is just ten tests.
- swatch: block
  term: The lie
  desc: Where bisect returns a confident, precise, wrong answer. Five of these lies, and they are the point of the drill.
toc_label: Drill sections
sections:
- id: s-0
  num: '0'
  meter:
  - 0
  - 0
  - 0
  - 0
  meter_label: The premise
  aria_label: The premise
  title: Why this decays
  heading: The skill that gets rarer as it gets more necessary
  thesis: Three things happened at once, and they all push the same direction.
  chips: []
- id: s-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  meter_label: The loop
  aria_label: The loop
  title: The thirty minutes
  heading: Thirty minutes, five phases
  thesis: The timeboxes matter. Most failed hunts fail by spending twenty-five minutes on the first phase and calling it thinking.
  chips:
  - kind: config
    label: roles
    text: dealer, hunter
  - kind: gate
    label: closed
    text: the agent
- id: s-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: The dealer
  aria_label: The dealer
  title: Setting the hunt
  heading: Where the hunts come from
  thesis: Two methods. The first costs nothing and is better material; use the second only when you have to.
  chips: []
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: Before you search
  aria_label: The card
  title: The card
  heading: The prediction card
  thesis: Written at 0:13, before the first bisect step. Its whole value is that it can be wrong in public.
  chips: []
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: The bound
  aria_label: Bounding
  title: Bounding
  heading: Both ends verified, by hand, first
  thesis: The most common way a bisect wastes an hour is starting from a good commit that was never good.
  chips: []
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: Automate it
  aria_label: Running
  title: Running it
  heading: Let the machine do the boring part
  thesis: '`git bisect run` turns eight manual checkouts into one command, and its exit codes are the whole interface.'
  chips: []
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: By hand
  aria_label: Manual
  title: No clean test
  heading: When there is no clean test
  thesis: 'Plenty of real regressions are judgment calls: a layout looks wrong, a report is off by an amount nobody can specify, something got slow. Bisect still works. The predicate just lives in your head.'
  chips: []
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: The lies
  aria_label: Five lies
  title: Five lies
  heading: Five ways a bisect returns a confident wrong answer
  thesis: Bisect is a proof procedure with preconditions. When those preconditions do not hold, bisect does not fail. It hands you a specific commit hash and a plausible story.
  chips: []
- id: s-8
  num: '8'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Four points
  aria_label: The rubric
  title: The rubric
  heading: Score the hunt, not the answer
  thesis: The same shape as the [reverse-review](/reverse-review/) rubric, on purpose, so a team running both is not learning two grading systems.
  chips: []
- id: s-9
  num: '9'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Afterwards
  aria_label: The agent
  title: The agent, after
  heading: Why the drill bans the agent and the incident should not
  thesis: The ban is a training decision, not a position on tooling. Saying so matters, because the dogmatic version of this page would be wrong.
  chips: []
footer:
- '**The Bisect Drill**, a 30-minute monthly exercise. **Ian Johnson**, *Harness Engineering*.'
- Seeded drills and answer keys · [`github.com/tacoda/fulcorum-bisect-drill`](https://github.com/tacoda/fulcorum-bisect-drill)
- Pairs with · [Reverse-review](/reverse-review/) (reading) · [The Mentor's Playbook](/mentors-playbook/) (seeding and scoring)
- Related · [The First Ninety Days](/first-ninety-days/) · [The Seniority Ladder](/seniority-ladder/)
- 'Colour encodes phase: <span style="color:var(--forest)">the bound</span> · <span style="color:var(--gold-ink)">the search</span> · <span style="color:var(--brick)">the lie</span>.'
---

## The skill that gets rarer as it gets more necessary {#s-0}

First, history got faster and less familiar. A team shipping agent-assisted changes produces more commits. Fewer of those commits came from a person who still remembers writing them. So the old fallback for a regression, asking whoever wrote it, has a lower hit rate every quarter.

Second, debugging is the task language models are worst at, and the reason is structural rather than temporary. Writing code is generation. Finding a regression is a search over states you have to observe: run it, look, narrow, run it again. Ask a model where the defect is, and it produces a confident, well-argued, plausible location. That location is exactly the failure mode it has everywhere else, but here it can cost you an afternoon.

Third, and worst, the skill only gets practised during incidents. Nobody bisects for fun. So the reps arrive at the least convenient moment: under time pressure, in front of an audience. Under that pressure, nobody learns the procedure well.

{{< takeaway label="What the drill is for" >}}

Moving the reps off the incident. Thirty minutes a month, a real regression with a known answer, no stakes. Then the night it matters, the procedure already feels boring.

{{< /takeaway >}}

## Thirty minutes, five phases {#s-1}

{{< sequence >}}
none | Before | The dealer hands over one sentence of symptom and nothing else. Not the subsystem, not the suspected area, not the age of the defect.
pass | 0:00 → 0:08 | **Reproduce.** Get a command that fails reliably. People skip this phase, and it decides whether the rest is real.
pass | 0:08 → 0:13 | **Bound.** Find one commit that fails and one that passes. Verify both ends by hand, then write the card (§3) before you search.
warn | 0:13 → 0:22 | **Search.** Drive the bisect. The search should be mechanical and dull. If it is exciting, something has gone wrong.
block | 0:22 → 0:27 | **Confirm and classify.** Test the found commit's parent explicitly. Then answer the question the drill exists for: did this commit *introduce* the defect or only *reveal* it?
none | 0:27 → 0:30 | **Debrief.** Compare against the card. Which prediction was wrong, and score it (§8).
{{< /sequence >}}

{{< callout label="Eight minutes on the reproducer is a floor, not a budget" >}}

If there is no reliable reproducer at 0:08, stop the drill and build one with the time left. A hunt that starts from an unreliable reproducer converges on a random commit and reports it with total confidence. That outcome is worse than not finishing, so a hunter who stops here still produces a real result.

{{< /callout >}}

## Where the hunts come from {#s-2}

### Method one · your own fixed regressions

Find a commit in your history that fixed a real regression. Call it `F`. Then the hunt is the range ending at `F^`, the commit just before the fix. `F`'s own message, or its linked issue, already records the answer. Setup cost is close to zero, and the defect has the shape of your codebase's own defects. The debrief also comes with a story about what the defect cost the company.

```code {caption="dealing a hunt from a real fix" tag="pass" tagtext="preferred"}
⟦dim⟧# F is the commit that fixed it. Hand the hunter a clone at F^⟦/dim⟧
git clone . /tmp/hunt-2026-08
git -C /tmp/hunt-2026-08 checkout -B main F^

⟦dim⟧# the hunter gets exactly this and nothing else:⟦/dim⟧
⟦warn⟧"Discount codes stopped applying to orders over $100.⟦/warn⟧
⟦warn⟧ Worked in the 2.3 release. Find the commit."⟦/warn⟧
```

### Method two · plant one in the past

When you have no suitable history, insert a defect behind two hundred commits of real work. Branch at an old commit, add the defect, then replay every later commit onto that branch.

```code {caption="planting a regression 200 commits back" tag="warn" tagtext="fallback"}
OLD=$(git rev-parse main~200)

git checkout -b drill $OLD
⟦dim⟧# edit one file, one behavior, no new tests⟦/dim⟧
git commit -am "Adjust threshold handling"

⟦dim⟧# replay OLD..main on top of the planted commit⟦/dim⟧
git rebase --onto drill $OLD main
```

Pick a file that later commits almost never touch, or the rebase will fight you. The seeding rules from [the mentor's playbook](/mentors-playbook/) apply unchanged: one defect, and it must survive the suite. The correct version should also sit a line or two away from the wrong one.

{{< callout label="One dealer rule above all" >}}

Never say how far back it goes. A hunter who knows the range is two hundred commits, not two thousand, starts reasoning about which commits look suspicious. Which is why bisect exists: nobody has to do that reasoning.

{{< /callout >}}

## The prediction card {#s-3}

```code {caption="bisect drill card" tag="warn" tagtext="fill before searching"}
REPRODUCER   exact command, expected output, actual output
             verified: ⟦pass⟧5/5 fail on bad⟦/pass⟧ · ⟦pass⟧0/5 fail on good⟦/pass⟧

BOUNDS       bad  ________  (verified by hand)
             good ________  (verified by hand)
             range ______ commits  →  ⟦warn⟧predicted steps: ⌈log₂ n⌉ = ____⟦/warn⟧

GUESS        subsystem: ______________
             because: ________________

TRIPWIRES    if the answer is a merge commit, I will ______
             if the answer is a lockfile bump, I will ______
             if the answer is a formatting commit, I will ______
```

The verified line at the top is the one that does the work. Do five runs on the bad commit and five on the good one, before anything else. A reproducer that fails four times out of five still produces an answer. Nothing afterwards tells that answer apart from a real one.

The tripwires exist because all three of those results mean one thing: your bound or your reproducer is wrong. In the moment, a hunter rationalises every one of them instead. So write the response down in advance, which is what makes it survive contact with a plausible story.

{{< takeaway label="The step count is the honest bit" >}}

Two hundred commits is eight tests. A thousand is just ten. So write the number down before you start, and the search becomes an arithmetic fact instead of a feeling about progress. That fact is also the earliest warning that you have stopped bisecting and started guessing.

{{< /takeaway >}}

## Both ends verified, by hand, first {#s-4}

The bad end is usually easy: the code fails now, and that failure is why you are here. The good end is where people guess. "It worked in the 2.3 release" is a memory, and a memory about software behavior from three months ago is not evidence. So check out the tag, run the reproducer, and watch it pass. Only then is it a bound.

If the reproducer fails at the supposed good end too, that failure is not a setback. Instead, it is the most informative result of the session: the defect is older than you thought. Every theory anyone has offered so far was about the wrong window, so widen the bound and verify it again.

```code {caption="establishing and starting" tag="pass" tagtext="five commands"}
git bisect start
git bisect bad  HEAD          ⟦dim⟧# verified: reproducer fails⟦/dim⟧
git bisect good v2.3.0        ⟦dim⟧# verified: reproducer passes⟦/dim⟧

⟦dim⟧# git now checks out a midpoint and tells you the step count⟦/dim⟧
⟦dim⟧# Bisecting: 99 revisions left to test after this (roughly 7 steps)⟦/dim⟧

git bisect reset              ⟦dim⟧# when done, always⟦/dim⟧
```

Two commands worth knowing before you need them. `git bisect log` prints the session so far, and `git bisect replay <file>` re-runs a logged session. Together they turn a misclassified step at position four into a thirty-second recovery rather than a restart. Dump the log, edit out the bad line, then replay it.

## Let the machine do the boring part {#s-5}

```code {caption="/tmp/check.sh · kept outside the repo on purpose" tag="pass" tagtext="the test script"}
#!/bin/sh
⟦dim⟧# Build. If this revision can't even build, it is UNTESTABLE, not bad.⟦/dim⟧
make build >/dev/null 2>&1 || exit 125

out=$(./bin/app price --qty 3 --code SAVE20 2>/dev/null)
[ "$out" = "23.97" ] && exit 0      ⟦pass⟧# good⟦/pass⟧
exit 1                              ⟦block⟧# bad⟦/block⟧
```

{{< tablewrap caption="what git bisect run reads from your exit code" >}}
| Exit | Means | Use it when |
| --- | --- | --- |
| 0 | good | The reproducer passes at this commit. |
| 1 – 127, not 125 | bad | The reproducer fails at this commit. |
| ⟦row class='flag'⟧125 | skip | Bisect cannot test this commit: no build, missing dependency, unrelated breakage. |
| 128 and up | abort | Something is wrong with the harness itself. Stop the bisect. |
{{< /tablewrap >}}

Keeping the script outside the working tree is not fussiness. Bisect checks out old commits, so it replaces or deletes any script that lives in the repo. That script disappears the moment you cross the commit that introduced it. A bisect that dies halfway for no clear reason has often rediscovered that fact.

```code {caption="the whole search, one line" tag="pass" tagtext="run it"}
git bisect start && git bisect bad HEAD && git bisect good v2.3.0
git bisect run /tmp/check.sh
```

{{< callout label="The 125 discipline" >}}

Marking an unbuildable commit as bad produces a wrong answer that looks right. No other mistake in a bisect does it so often. The commit that fails to compile has nothing to do with your regression. Calling it bad tells git the transition happened before that commit. Mark it skip instead, because skip records the truth that bad would hide.

{{< /callout >}}

## When there is no clean test {#s-6}

Run the bisect by hand, and mark each checkout `git bisect good` or `git bisect bad` yourself. The risk shifts from automation to consistency, because step seven, twenty minutes in, needs the same judgment as step one. Write the criterion down before starting, in one sentence, and reread it at every step. "Total on the summary row differs from the sum of the line items" is a criterion. "Looks wrong" is not, and it will drift without you noticing.

### Three practical adjustments

- **Rename the terms.** When you hunt something that is not a defect, the good and bad vocabulary confuses you. Ask when did this get slow, or when did this start passing, and neither word fits. `git bisect start --term-old=fast --term-new=slow` lets you mark commits in words that match the question.
- **Threshold before you look.** For performance, pick the number first. "Over 400ms is slow", decided in advance, beats a judgment you make while watching. That judgment tracks your expectation of where the answer is.
- **Consider first-parent.** In a merge-heavy history, `git bisect start --first-parent` searches only the mainline. You land on a merge commit rather than on a commit inside a branch. Coarser and often faster, and you can bisect inside that merge afterwards.

## Five ways a bisect returns a confident wrong answer {#s-7}

{{< sequence >}}
block | Flaky | The reproducer is intermittent. Bisect converges on whichever commit the flaky run happened to fail at. That result looks exactly like a real one. **Counter:** the 5/5 and 0/5 check on the card, before step one.
block | Reveals ≠ introduces | The defect sat latent for a year; the commit bisect names is the one that started calling it. The answer is *correct* and points at an innocent change. **Counter:** read the found commit and ask whether it created the wrong behavior or exposed it. That question is the centre of the drill, and §8 scores it.
block | Poisoned by skip | Unbuildable or unrelated-broken commits marked bad instead of skipped. A lie then bounds the search, and it converges early. **Counter:** exit 125, always, no exceptions for "it's probably fine".
block | Non-monotone | Someone introduced the defect, fixed it, then reintroduced it. Bisect assumes exactly one transition and will return *a* transition, not the one you want. **Counter:** after converging, test the found commit's parent explicitly, and be suspicious when the found commit looks unrelated to the symptom.
block | Environment drift | Old commits fail for reasons that have nothing to do with the code. Three examples: an expired fixture, a dependency yanked from the registry, a lockfile your toolchain no longer accepts. **Counter:** notice that the failure mode at old commits differs from the symptom you are hunting. Different failure, different cause, skip it.
{{< /sequence >}}

{{< takeaway label="The one to internalise" >}}

Bisect answers "where did the behavior change", which is not the same question as "where is the defect". Most of the time the two coincide. But when they diverge, the hunt matters most. A hunter who cannot tell the two questions apart will fix the wrong file with great confidence.

{{< /takeaway >}}

## Score the hunt, not the answer {#s-8}

{{< tablewrap caption="bisect drill rubric, 4 points" >}}
| Point | Earned when | Lost when |
| --- | --- | --- |
| Bounded | Both ends verified by hand, reproducer checked 5/5 and 0/5, before searching. | The hunter assumed the good end. Costs the whole hunt roughly half the time. |
| Converged | Reached the transition in about ⌈log₂ n⌉ steps, using the bisect throughout. | Abandoned the search partway to check a commit that "looked suspicious". |
| Distinguished | Said whether the commit introduced the defect or revealed it, and gave the reason. | Stopped at "this commit is the defect". |
| ⟦row class='total'⟧Explained | Named the mechanism: which line, what behavior changed, and why the suite stayed green. | Named a commit but not a mechanism. The commit is the location; the mechanism is the finding. |
{{< /tablewrap >}}

As with reverse-review, the total is not the interesting number. Losing *bounded* repeatedly is a discipline problem, and an easy one to fix. By contrast, losing *distinguished* repeatedly is the deeper failure, because the hunter is treating a search result as a diagnosis. That habit survives into every incident they will ever run.

{{< callout label="Finding it fast is not the goal" >}}

A hunter who guesses right and converges in six minutes scores worse than one who takes twenty-five. The slower hunter can say why every step was where it was. Guessing works often enough to reinforce itself, and it does not scale to the hunt that matters.

{{< /callout >}}

## Why the drill bans the agent and the incident should not {#s-9}

You do arithmetic without a calculator while learning arithmetic, and with one for the rest of your life. The drill works the same way. It closes the agent for thirty minutes a month, because an agent will run the whole search and hand back an answer. Then the rep is one you never performed, and that does not train you. In a real incident, though, use everything you have.

{{< tablewrap caption="in a real hunt, the honest division of labour" >}}
| Hand to the agent | Keep |
| --- | --- |
| Writing the test script and its exit codes | Deciding what "bad" means |
| Summarising what an unfamiliar commit was trying to do | Judging whether it introduced or revealed |
| Explaining a subsystem you have never opened | Knowing whether the reproducer is trustworthy |
| ⟦row class='total'⟧Drafting the postmortem once you know the mechanism | The mechanism |
{{< /tablewrap >}}

Every item in the right-hand column is a judgment about evidence you observed yourself, and the drill trains every one of them. Yes, agents are bad at hunting. But the deeper reason for the exercise is that the parts you still supply are the parts nobody practises.

{{< takeaway label="Cadence, and where to start" >}}

Monthly is right. Good hunts are scarce, and unlike a diff you cannot generate more of them cheaply. Start by converting your last three postmortems into three dealt hunts. That is a year of drills from work you have already paid for.

{{< /takeaway >}}
