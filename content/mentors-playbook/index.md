---
title: The Mentor's Playbook
seo_title: The Mentor's Playbook · Ian Johnson
description: 'The senior''s half of reverse-review: seeding a defect worth missing, calibrating two mentors, reading twelve weeks of scores, and catching a reviewer who has learned the rubric instead of the skill. By Ian Johnson.'
social_title: The Mentor's Playbook
social_description: Grading a review is a different skill from doing one. Seeding, calibration, trajectories, and the games a rubric invites.
twitter_description: Grading a review is a different skill from doing one. Seeding, calibration, trajectories, and the games a rubric invites.
og_type: article
author: Ian Johnson
voice_register: informational
fonts: mono
styles:
- letterpress/core.css
- letterpress/links.css
layout: letterpress
eyebrow:
- Harness Engineering
- The Mentor's Playbook
- the senior's half
headline: Grading a review is a different skill from *doing* one.
standfirst: '[Reverse-review](/reverse-review/) documents what the junior does and gives the senior ten minutes of advice on running the room. That advice is enough for week one. It runs out around week five, when the questions get harder. What makes a planted defect worth missing? Why do two mentors score one card two points apart? Hardest of all: what it means when someone earns the same three rubric points for eight weeks running. This is the other half.'
provenance:
- who it's for · the senior running reverse-review, and the lead running four of them at once
- prerequisite · [the exercise itself](/reverse-review/). Its §5 covers the ten minutes in the room; this page does not repeat it
- what you need · a diff pool the reviewer cannot see, a score sheet, and twelve weeks
- pairs with · [the Seniority Ladder](/seniority-ladder/), where this is most of the work of R3
signals:
- swatch: pass
  term: The job
  desc: 'Calibrating somebody else''s confidence. Not finding defects: you already can, and you are not transferring that.'
- swatch: warn
  term: The drift
  desc: Every failure mode here ends the same way, with the exercise reverting to a normal code review.
- swatch: block
  term: The stop
  desc: 'The point where you change something: the diffs, the cadence, the rubric, or the conversation.'
toc_label: Playbook sections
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
  title: What you're optimizing
  heading: You are not grading correctness
  thesis: You already know whether the diff is wrong. But the exercise measures whether their confidence tracked the evidence, and that is a separate question with a separate answer.
  chips: []
- id: s-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  meter_label: The dealer
  aria_label: Seeding
  title: Seeding
  heading: Seeding a defect worth missing
  thesis: A good planted defect is one a competent person misses for a reason. A bad one just hides something, and hiding things teaches nothing.
  chips:
  - kind: rule
    label: rule
    text: one defect per diff
  - kind: gate
    label: rule
    text: must survive the suite
  - kind: config
    label: size
    text: under 60 lines
- id: s-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: Calibration
  aria_label: Calibration
  title: Two mentors
  heading: Two mentors, one card, two scores
  thesis: If two seniors score the same review differently, the rubric is measuring the mentor. So find out once a quarter, in twenty minutes.
  chips: []
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: The trend
  aria_label: Trajectories
  title: Twelve weeks
  heading: Reading twelve weeks of scores
  thesis: One card tells you almost nothing. But twelve tell you which of six quite different coaching problems you have.
  chips: []
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Gaming
  aria_label: Gaming
  title: Gaming
  heading: Four ways a reviewer plays the rubric
  thesis: This is not cheating. It is ordinary, mostly unconscious optimisation toward the thing the rubric measures. It needs naming because it is invisible in the score.
  chips: []
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: Week 8+
  aria_label: Pushback
  title: The pushback drill
  heading: The pushback drill, run safely
  thesis: Arguing the wrong side on purpose is how you find out whether a correct finding survives disagreement. But run it badly, and it becomes the quickest way to damage the whole exercise.
  chips:
  - kind: gate
    label: never
    text: before week 8
  - kind: gate
    label: never
    text: on their own code
  - kind: rule
    label: always
    text: reveal, same session
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: 45 minutes
  aria_label: Group run
  title: Four at once
  heading: Four juniors, one senior, forty-five minutes
  thesis: The answer to "we have six early-career engineers and one person with time." So cost per reviewer drops to about eleven minutes.
  chips: []
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Exits
  aria_label: Graduation
  title: Graduation
  heading: Three exits, including the good one
  thesis: The exercise is supposed to end. But a weekly ritual that runs forever has become furniture.
  chips: []
- id: s-8
  num: '8'
  meter:
  - 1
  - 0
  - 0
  - 0
  meter_label: The hard one
  aria_label: Not working
  title: When it isn't working
  heading: Twelve weeks, no movement
  thesis: Audit your own inputs before you conclude anything about the person. And three of the four common causes are on the mentor's side of the table.
  chips: []
- id: s-9
  num: '9'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Your side
  aria_label: Mentor tells
  title: Your own tells
  heading: Five tells that the mentor is the problem
  thesis: Every one of them is comfortable, defensible in the moment, and ends with the exercise becoming a code review again.
  chips: []
footer:
- '**The Mentor''s Playbook**, the senior''s half of reverse-review. **Ian Johnson**, *Harness Engineering*.'
- Prerequisite · [Reverse-review](/reverse-review/), whose §5 covers the ten minutes in the room
- Pairs with · [The Seniority Ladder](/seniority-ladder/) · [The First Ninety Days](/first-ninety-days/) · [The Comprehension Standard](/comprehension-standard/)
- 'Colour encodes role: <span style="color:var(--forest)">the job</span> · <span style="color:var(--gold-ink)">the drift</span> · <span style="color:var(--brick)">the stop</span>.'
---

## You are not grading correctness {#s-0}

The natural instinct in the defend phase is to compare their verdict to yours and score the distance. That instinct is why most attempts at this drift back into normal review by week five. A reviewer can arrive at your exact verdict by luck, by pattern-matching the rubric, or by having seen the diff earlier in the week. None of those is the skill.

What you are watching is the relationship between two things: how sure they said they were, and how much they had. A confident catch backed by a red test and a confident catch backed by a feeling look identical on the card. But they are opposite results. That is why most of the technique on this page exists to pull those two apart.

```code {caption="the four cells you are sorting into" tag="warn" tagtext="what to praise, what to press"}
                    ⟦dim⟧HAD EVIDENCE⟦/dim⟧        ⟦dim⟧HAD NONE⟦/dim⟧

  ⟦dim⟧WAS SURE⟦/dim⟧        ⟦pass⟧the goal⟦/pass⟧            ⟦block⟧the dangerous cell⟦/block⟧
                    praise it            ⟦dim⟧press hardest here, even⟦/dim⟧
                                         ⟦dim⟧when the verdict is right⟦/dim⟧

  ⟦dim⟧WAS UNSURE⟦/dim⟧      ⟦warn⟧underclaiming⟦/warn⟧        ⟦dim⟧honest, and normal⟦/dim⟧
                    ⟦dim⟧teach them to⟦/dim⟧        ⟦dim⟧in weeks one to four⟦/dim⟧
                    ⟦dim⟧commit to what⟦/dim⟧
                    ⟦dim⟧they proved⟦/dim⟧
```

The top-right cell is the one that matters. It stays invisible to a correctness-focused mentor, because a right verdict leaves them nothing to correct. Press it anyway. A junior who is right for no reason will be wrong for no reason next month, with the same delivery.

## Seeding a defect worth missing {#s-1}

### Five conditions for a usable seed

{{< sequence >}}
pass | One only | Exactly one defect. Two in one diff means finding either can be reported as success, and neither miss can be diagnosed.
pass | Visible | Detectable from the diff plus the surrounding code, with no knowledge the reviewer could not have had. A defect requiring the ticket tests memory, not judgment.
pass | Survives green | The suite must pass. If your pipeline catches it, you have tested your CI and wasted the reviewer's thirty minutes.
pass | Well dressed | The surrounding code is clean and idiomatic. Defects nested in bad code teach "distrust bad code", which everyone already does.
pass | Near | The correct version should be a line or two different. The reviewer's near-miss (right line, wrong class) is the most useful thing the exercise produces. It only happens when correct and incorrect sit close together.
{{< /sequence >}}

### Seeds that waste a week

- **The trick question.** An off-by-one buried inside an unfamiliar API. It measures exposure to that API, which is not on the rubric and never will be.
- **The two-defect diff.** You usually write this one when the first defect felt too easy. So split it into two weeks instead.
- **The language edge case.** Mutable default arguments, integer caching, truthiness of an empty collection. Such defects are fun, memorable, and almost never the shape real agent defects take.
- **The one you find clever.** Cleverness in a seed correlates with unteachability. So if explaining the answer takes you four minutes, it was the wrong seed.

{{< takeaway label="The best source, by a wide margin" >}}

Last year's real incidents, re-planted. They are already the right shape, they already survived a real pipeline, and the debrief comes with a story about what it cost. A team that converts each postmortem into one seeded diff has a training set nobody can buy.

{{< /takeaway >}}

## Two mentors, one card, two scores {#s-2}

Any team with more than one mentor has this problem and almost none of them measure it. The junior experiences it as arbitrary: the same quality of work scores three one week and one the next. That difference comes down to who was in the room. And nothing convinces somebody faster that the whole exercise is theatre.

### The drill

{{< sequence >}}
none | Pick three | Three completed cards from previous weeks, ideally spanning a good one, a poor one, and a genuinely ambiguous one.
warn | Score blind | Both mentors score all three independently, in writing, before speaking. Same anchoring problem as any calibration: whoever talks first sets the number.
block | Compare | Target is agreement within one point on eight of ten cards over time. Wider than that and the rubric is not shared, whatever everyone believes.
pass | Localise | Find which rubric point the disagreement concentrates in. Write your team's local definition of that point into your fork, with an example on each side.
{{< /sequence >}}

{{< callout label="It is almost always ⟦q⟧durable fix⟦q⟧" >}}

One mentor accepts a regression test as a durable fix; another demands a lint rule or a gate. Both are defensible, and the reviewer cannot read minds. So do not argue it in the abstract. Write down your team's altitude rule instead. Which classes of defect earn a sentence in the charter, which earn a check, and which earn a gate that refuses? That document is useful far beyond this exercise.

{{< /callout >}}

Second most common is "proved". The disagreement there is whether a specific input plus its wrong output counts, or whether only a committed failing test does. Pick one, write it down, and stop relitigating it weekly.

## Reading twelve weeks of scores {#s-3}

Keep a four-column sheet, one row per week: found, proved, classified, durable fix. Do not total it. The total is the least informative number on the page, and writing it down invites everyone to optimise it. So what you want is which column is flat.

{{< tablewrap caption="trajectories and what each one is" >}}
| Pattern over 6+ weeks | What it usually is | The move |
| --- | --- | --- |
| Found rising, proved flat | Catching by instinct, cannot evidence it. Will fold under any pushback. | Failing test before they say a word, every week for a month. |
| Classified always earned, found often lost | Learned the vocabulary, not the search. Naming classes from memory. | Deal two clean diffs in a row. See §4. |
| Durable fix always lost | Reviewing the code, not the system. A very common ceiling. | Pair them on one charter rule. This is the on-ramp to R4. |
| All four earned by week six | Either exceptional, or your diffs are too easy. The second is more likely. | Raise difficulty once. If it holds, move to live diffs early. |
| ⟦row class='flag'⟧Found rising, false positives rising | They have learned to produce findings. Your clean-diff ratio is too low. | Go to one clean diff in three and say nothing about it. |
| ⟦row class='flag'⟧Everything flat for eight weeks | Not a rubric problem. See §8 before concluding anything about the person. | Audit your own inputs first. |
{{< /tablewrap >}}

Mentors misread the two flagged rows as effort problems. The mentor usually produces both. The first comes from a diff pool that is always defective. The second comes from material too hard, too easy, or too samey to generate any signal.

## Four ways a reviewer plays the rubric {#s-4}

{{< sequence >}}
block | Class-stuffing | They name a class for every finding, because naming one is worth a point. Each class is more decorative than the last. **Counter:** require the class to predict a second place in this repo where the same class could occur. Memorised vocabulary cannot do that; understood vocabulary can.
block | The hedge | "Possibly a policy inversion, or maybe invariant drift." Covering the space so that something lands. **Counter:** require one class per finding, in writing, before the defend phase opens. A hedge after commitment is fine and honest. A hedge instead of commitment is the game.
block | Test theatre | A failing test that fails for a different reason than the defect. Looks like proof, scores like proof. **Counter:** revert only the defective line and ask whether their test goes green. If it stays red, it was never testing the defect.
block | The pre-read | They saw the diff in the queue on Tuesday. Not dishonest, and it silently invalidates the rep. **Counter:** deal from a pool they have no access to. When that is impossible, ask up front, and discount the card rather than pretending.
{{< /sequence >}}

{{< callout label="Do not punish any of these" >}}

All four are evidence that the reviewer takes the rubric seriously, which is better than the alternative. Name the game, apply the counter, move on. But a mentor who treats optimisation as dishonesty gets a reviewer who optimises more carefully and stops telling you things.

{{< /callout >}}

## The pushback drill, run safely {#s-5}

Roughly one review in three, push back on a finding you know is correct. Calmly, with a plausible reason, no tell. So what you are measuring is whether their position rests on evidence or on your face.

### Rules for the mentor

{{< sequence >}}
warn | Reasons only | Argue with an actual argument. Never with authority, never with tenure, never with "I've seen this a hundred times." Authority tests compliance, and compliance is what you are trying to remove.
warn | Two rounds | Push twice, then stop. Beyond that you are no longer testing whether the position holds, you are testing whether they will endure you.
block | If they fold | Saying "actually you were right" ends the drill. Ask instead: "walk me back through why you wrote it down", and make them rebuild the reasoning under their own power before the reveal. The rebuild is the whole lesson.
pass | Always reveal | Every time, in the same session, before anyone leaves the room. A drill discovered later, secondhand, reads as a trick and costs you the next six months of honest answers.
{{< /sequence >}}

{{< callout label="Two hard boundaries" >}}

Never run this on a review of their own code, where the social cost of holding is real rather than simulated. And never run it before week eight. It requires an existing relationship to be a drill instead of an ambush, and there is no way to shortcut that.

{{< /callout >}}

Name the target failure mode, because it justifies the risk. An engineer who cannot find defects is early in their career. But an engineer who finds them and abandons them whenever a confident person disagrees will still do that at eight years in. By then nobody checks whether they were right.

## Four juniors, one senior, forty-five minutes {#s-6}

{{< sequence >}}
none | 0:00 → 0:05 | Same diff to everyone. Read cold, no agent, no ticket, no tests.
none | 0:05 → 0:20 | Independent cards. Silence in the room. No screen sharing, no thinking aloud.
warn | 0:20 | Simultaneous reveal. All cards visible at once. One confident person speaking first would erase three independent results, which is the only real risk of the group format.
pass | 0:20 → 0:40 | They compare cards to each other *before* anyone compares to the key. Disagreements between peers do most of the teaching, and the mentor stays quiet through this part.
block | 0:40 → 0:45 | Mentor adjudicates only what the group could not settle, then gives each person one sentence. Four sentences, not one lecture.
{{< /sequence >}}

The group format beats the one-to-one version in one specific way. Hearing three peers reach three different verdicts on the same lines argues for humility better than anything a senior says. It is worse in one way too, which is that quiet people can hide. So rotate who presents their card first, and read the written cards rather than trusting the discussion.

{{< takeaway label="Scaling honestly" >}}

Four is the working maximum. At six, the compare phase stops converging and the mentor reverts to lecturing to save time. So two groups of four beats one group of eight, even when the mentor is the same person on the same afternoon.

{{< /takeaway >}}

## Three exits, including the good one {#s-7}

{{< sequence >}}
warn | Seeded → live | Four reps completed with at least two correct classifications. Expect the miss rate to jump immediately, because live diffs mostly contain nothing wrong.
pass | Live → self-directed | Three catches in live diffs, and one correct position held under deliberate pushback with evidence. At this point they are the last check on someone else's change, which is R3 on [the ladder](/seniority-ladder/).
pass | The inversion | When they catch something you missed, twice running, swap the roles. They deal and grade; you review. It costs nothing to try and it is the most honest graduation ceremony available.
{{< /sequence >}}

That last exit deserves defending, because it feels uncomfortable and gets skipped. A mentor who has never been graded by the person they trained has no evidence the training worked, only an impression. The swap produces evidence in one session, and if the result is embarrassing, that is a fact you needed and did not have.

## Twelve weeks, no movement {#s-8}

### In this order

{{< sequence >}}
warn | The diffs | Were they all the same class? All too hard? All defective? A pool with no variance produces a flat sheet regardless of who is reading it.
warn | The cadence | Did it run twelve times, or six times with gaps? Fifteen minutes weekly beats an hour monthly by a wide margin, and a skipped week is usually the mentor's diary rather than the junior's.
warn | The load | Somebody delivering forty hours a week of feature work has no attention left for a training exercise, and will correctly deprioritise it. That is a staffing decision showing up in a score sheet.
block | Then, the person | Only after the first three are ruled out. And then be specific.
{{< /sequence >}}

{{< callout label="Say the specific thing" >}}

"You are not improving" is unusable and lands as a verdict on character. Try instead: "You have lost 'proved' eleven weeks running. We tried writing the test first and it did not move, and I do not have another idea yet". That version is usable, honest about your own uncertainty, and gives them something to push against.

{{< /callout >}}

Then distinguish three cases, because they need different responses. The first is **not yet**: the most common, and it deserves more time and a different approach. **Cannot** is rare, hard to establish, and you should never conclude it from one exercise in isolation. **Will not** is not a mentoring problem at all. It is a management conversation about whether the person wants this job, and more reps will not surface it faster.

## Five tells that the mentor is the problem {#s-9}

{{< sequence >}}
block | Grading the diff | Your feedback is mostly about the code. But Reverse-review §5 warns about this for a single session. The trend version is worse, because it is invisible week to week and total by week ten.
block | Never losing | You have never conceded a point in a defend phase. Either you are exceptional or you are using authority, and the base rate favours the second.
block | Clever seeds | Your planted defects are the kind you would tell a friend about. Cleverness and teachability are close to inversely correlated here.
block | Unarticulated taste | You cannot say why you distrusted a diff, only that you did. Fine as an instinct, useless as instruction, and it is the single most valuable thing you own. So getting it into words is what turns it into a charter rule.
block | Skipped weeks | The cadence is the intervention. An exercise that runs when the calendar is kind teaches that it is optional, which is the lesson you are trying not to teach.
{{< /sequence >}}

{{< takeaway label="Where to start" >}}

If you take one thing from this page, take the fourth tell. Spend the last two minutes of every session saying out loud what made you uneasy and why, including the times you were wrong. It is the part of your expertise that never surfaces in normal review, it costs nothing, and nothing else here transfers as directly.

{{< /takeaway >}}
