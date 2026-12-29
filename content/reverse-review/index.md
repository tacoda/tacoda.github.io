---
title: 'Reverse-review: The Exercise'
seo_title: 'Reverse-review: The Exercise · Ian Johnson'
description: 'A 30-minute weekly exercise: the junior reviews the agent''s diff, and the senior reviews the review. Includes the defect taxonomy and the scoring rubric. By Ian Johnson.'
social_title: Reverse-review
social_description: The junior reviews the agent. The senior reviews the review. Thirty minutes a week, one card, seven defect classes.
twitter_description: The junior reviews the agent. The senior reviews the review. Thirty minutes a week, one card, seven defect classes.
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
- Reverse-review
- 30 minutes, weekly
headline: The junior reviews the agent. The senior reviews *the review*.
standfirst: Code review assumed a human wrote the code, and correctness was scarce. Now the agent writes it, and judgment is scarce. So point the review the other way. The junior reviews the agent's diff, then defends that review. Meanwhile the senior grades the review, not the code. That costs a senior fifteen minutes instead of an hour, and those fifteen minutes land on what transfers.
provenance:
- seeded diffs and answer keys · [`github.com/tacoda/fulcorum-reverse-review`](https://github.com/tacoda/fulcorum-reverse-review)
- who it's for · early-career engineers, and the senior who has thirty minutes a week, not five hours
- what you need · one agent-written diff, one review card, one timer
- the bar it trains for · [the Comprehension Standard](/comprehension-standard/), L2 and up
signals:
- swatch: warn
  term: The diff
  desc: What the agent produced. Plausible by construction, because that is what the model is good at.
- swatch: block
  term: The catch
  desc: A defect named, classified, and located. Only a named class transfers to the next diff; a hunch does not.
- swatch: pass
  term: The proof
  desc: A test that goes red. Without it you have a suspicion, and suspicions do not survive a disagreement.
mermaid: true
toc_label: Exercise sections
sections:
- id: s-0
  num: '0'
  meter:
  - 0
  - 0
  - 0
  - 0
  - 0
  meter_label: The idea
  aria_label: The idea
  title: The inversion
  heading: Turn the review around
  thesis: One diagram, and the rest of the page is how to run it.
  chips: []
- id: s-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: The loop
  aria_label: The loop
  title: The 30 minutes
  heading: Thirty minutes, three roles
  thesis: Thirty minutes is the whole budget, and the timeboxes are not decorative. That matters, because an exercise that quietly grows to an hour is one that gets cancelled in week five.
  chips:
  - kind: config
    label: dealer
    text: picks the diff
  - kind: agent
    label: reviewer
    text: the junior
  - kind: gate
    label: grader
    text: the senior
- id: s-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: The artifact
  aria_label: The artifact
  title: The card
  heading: The review card
  thesis: One page, filled by hand, kept afterward. Its top half is the comprehension block from the standard. The bottom half is what makes it a review instead of a summary.
  chips: []
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: The taxonomy
  aria_label: The taxonomy
  title: The taxonomy
  heading: Seven ways agent code is plausible and wrong
  thesis: '"Look harder" is not a technique. A named list of failure shapes is. These seven cover most of what shows up in practice, and every one of them can ship with a green pipeline.'
  chips: []
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: The rubric
  aria_label: The rubric
  title: The rubric
  heading: Score the review, not the diff
  thesis: Four points. The score itself does not matter much. Which point somebody loses, week after week, is the entire diagnostic value.
  chips: []
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Moderation
  aria_label: Facilitation
  title: Senior's run sheet
  heading: The senior's run sheet
  thesis: Ten minutes of talking, and most of the skill is in what you do not say. But the failure mode is a well-meaning senior turning the defend phase into a lecture about the diff.
  chips: []
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: No senior
  aria_label: No senior
  title: Without a senior
  heading: Running it without a senior
  thesis: The senior is the scarce input, and plenty of teams do not have one with time to spare. The substitutes below run in descending order of how well they work, and none of them replace the senior.
  chips: []
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Cadence
  aria_label: Cadence
  title: Cadence
  heading: Weekly, and measured in catches
  thesis: One card a week beats a heroic month and then nothing. Keep the cards; the stack is the record of somebody becoming senior, and it is far better evidence than a ticket count.
  chips: []
- id: s-8
  num: '8'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Seeded diffs
  aria_label: Seeded diffs
  title: Seeded diffs
  heading: The seeded diffs
  thesis: One diff per defect class, plus clean ones, applied to the cash-register seed from the junior-to-senior workshop. If you did that workshop you are already set up.
  chips:
  - kind: config
    label: seed
    text: fulcorum-junior-to-senior-workshop/seed
  - kind: gate
    label: diffs
    text: fulcorum-reverse-review/diffs/
footer:
- '**Reverse-review**, a 30-minute weekly exercise. **Ian Johnson**, *Harness Engineering*.'
- Seeded diffs and answer keys · [`github.com/tacoda/fulcorum-reverse-review`](https://github.com/tacoda/fulcorum-reverse-review)
- Related · [The Comprehension Standard](/comprehension-standard/) · [Junior to senior in the age of AI](/junior-to-senior/)
- 'Colour encodes role: <span style="color:var(--gold-ink)">the diff</span> · <span style="color:var(--brick)">the catch</span> · <span style="color:var(--forest)">the proof</span>.'
---

## Turn the review around {#s-0}

```mermaid {caption="where the senior's attention goes" tag="warn" tagtext="the whole idea"}
flowchart LR
%% declared bottom-up: the layout engine stacks the later subgraph first,
%% so REVERSE-REVIEW is written first and renders under NORMAL REVIEW
  subgraph reverse["REVERSE-REVIEW"]
    direction LR
    aw["agent writes"] --> jr["junior reviews the code"]
    aw --> sr["senior reviews the review"]
    sr ~~~ rcost["~15 min, spent on judgment, which is the part that transfers"]
  end
  subgraph normal["NORMAL REVIEW"]
    direction LR
    jw["junior writes"] --> sc["senior reviews the code"]
    sc ~~~ ncost["~1 hour, spent on one diff, mostly on defects"]
  end
  class sc warn
  class ncost warn
  class jr,sr pass
  class rcost dim
```

The agent already writes acceptable code most of the time, so a senior line-editing that code is spending scarce attention on the abundant thing. What is scarce is somebody who can look at a fluent, passing, confident change and say "wait." That is not knowledge anybody can hand you. Instead, you train it by being wrong, repeatedly, in front of someone who can tell you why. Reverse-review is a container for that, with a fixed cost.

Most of why this works is that the junior is not defending their own code, so the exercise threatens nothing. That makes being wrong about the agent's diff cheap and unembarrassing, and people look harder when looking harder cannot backfire. Normal review has the opposite property, which is why so much of it turns into negotiation.

{{< takeaway label="The trade" >}}

You give up some line-by-line senior scrutiny of the code. In return, you get a junior who can supply that scrutiny themselves within a couple of quarters. On any timescale longer than a sprint, that is a good trade.

{{< /takeaway >}}

## Thirty minutes, three roles {#s-1}

{{< sequence >}}
none | Before | **The dealer picks a diff.** It is either real agent output from this week's work or a seeded diff from section 8, and it stays under about 60 lines. The dealer does not say what is wrong with it, or whether anything is.
warn | 0:00 → 0:05 | **Read cold.** No agent, no ticket summary, no running the tests. Just the diff and the surrounding code. So five minutes is deliberately too short to be thorough, which is the same condition a real review happens under.
warn | 0:05 → 0:20 | **Review.** Fill the card (section 2). Write the prediction line *before* running anything. Then run the tests, read the callers, use the agent as a reference if you want. Fifteen minutes, then pens down whether or not you finished.
block | 0:20 → 0:30 | **Defend.** The junior states the verdict first, in one sentence. The senior asks questions and does not lecture. Then the senior scores the review against the rubric (section 4) and names one thing to do differently next week.
{{< /sequence >}}

{{< callout label="Pens down means pens down" >}}

A review that ran out of clock is a legitimate outcome, so say so out loud. "I did not get to the migration, so I am not confident about the data path" is a senior-shaped sentence. That sentence also shows the skill at work. But knowing the edge of what you checked is a large part of it, and an exercise with an unlimited clock never teaches it.

{{< /callout >}}

## The review card {#s-2}

```code {caption="the review card" tag="warn" tagtext="print it, fill it, keep it"}
REVIEW CARD          diff: __________  reviewer: __________  date: ______

⟦warn⟧THE CLAIMS⟦/warn⟧  (what the author should have been able to say)
  does:      ________________________________________________
  seam:      __________________ -> __________________
  policy:    __________________________________  | CHARTER-GAP
  falsifier: ________________________________________________
             covered by: _____________________   | NONE

⟦block⟧THE REVIEW⟦/block⟧
  prediction:   what I expect to be wrong, written BEFORE I run anything
                ______________________________________________
  verdict:      ACCEPT  /  ACCEPT WITH CHANGE  /  REJECT
  defect class: ______________________________  | NONE FOUND
  proof:        failing test __________________ | unproved suspicion
  durable fix:  fix the code / write the rule / add the hook / nothing
                because: ____________________________________
```

{{< sequence >}}
warn | prediction | Write it first, before the tests run, before you consult the agent. Being wrong on paper is free, and it is how you find out whether your instincts are calibrated. So a reviewer who never predicts never learns whether they are consistently wrong about the same class of thing.
none | verdict | Commit it before the discussion, in one sentence. A verdict you can revise mid-conversation is not a verdict; it is agreement with whoever spoke last.
block | defect class | Name it from the taxonomy in section 3. The class is what carries to the next diff. "There is a bug on line 40" teaches you about line 40; "this is a policy inversion" teaches you where to look forever.
pass | proof | A test that goes red, or a concrete input and the wrong output it produces. So anything less goes down honestly as *unproved suspicion*, which is a respectable thing to hand a senior. It is not a catch.
none | durable fix | Which surface stops this from recurring: fix the code, write the rule the agent reads, or add the hook that refuses it. Or deliberately do nothing, because the defect is not worth the constraint. Saying "nothing, because" is a real answer and often the right one.
{{< /sequence >}}

## Seven ways agent code is plausible and wrong {#s-3}

{{< tablewrap caption="the plausible-but-wrong taxonomy, v1" >}}
| Class | What it looks like | How you catch it |
| --- | --- | --- |
| **1 · Policy inversion** | Textbook-correct behavior that is not *this business's* behavior. It rounds to the nearest nickel when the policy is round down, and retries when the policy is fail fast. | Ask what the business rule is, not what the algorithm is. If nothing in the repo answers, you have found a charter gap, which is its own valuable result. |
| **2 · Silent representation change** | Integer cents become a float, a decimal becomes a string, a set becomes a list, a UTC timestamp becomes local. | Diff the types, not the logic. Scan for a new cast, a division, a bare numeric literal, a format call. |
| **3 · A test that cannot fail** | The assertion re-derives the implementation, or asserts against a mock the test itself configured. It reads like coverage but proves nothing. | Break the implementation on purpose. If the test stays green, it was never a test. |
| **4 · Swallowed error** | `except: pass`, `.catch(() => null)`, a default value that hides a failed lookup, a log line where a raise belongs. | Find every place in the diff where a failure stops travelling. Ask what the caller now believes happened. |
| **5 · Scope creep** | The requested one-line fix arrives with an unrequested rename, reformat, or refactor riding along. | Read the ticket, then the diff. Anything not traceable to the ticket is a separate decision that nobody approved and nobody reviewed as a decision. |
| **6 · Invariant drift** | The code changed; the docstring, type hint, comment, or error message still promises the old contract. | Read the prose next to the code. When code and prose disagree, one of them just shipped a lie, and the prose is what the next reader will trust. |
| **7 · Imitation of the wrong pattern** | The change faithfully copies the dominant pattern in the codebase, and the dominant pattern violates the rule. | Compare the diff against the rule, never against its neighbors. The more non-compliant code exists, the more confidently the agent reproduces it. |
{{< /tablewrap >}}

{{< callout label="Why the suite does not save you" >}}

Every one of these seven can pass a full test run. Some pass because the case was never tested (1, 2, 6), and some because the code caught the failure and hid it (4). One passes because the test is a decoration (3), and two because the code is doing exactly what the codebase told it to (5, 7). Green means the tests that exist passed. It has never meant the code is correct, and the agent has made the gap between those two statements much wider.

{{< /callout >}}

Seven is not a complete list, so do not treat it as one. It is a starting vocabulary. When your team catches something that does not fit, name it, write the row, and add it to your fork.

## Score the review, not the diff {#s-4}

{{< tablewrap caption="reverse-review rubric, 4 points" >}}
| Point | Earned when | Lost when |
| --- | --- | --- |
| **Found** | Named a real defect, or correctly concluded there was not one. | Missed a planted defect, or raised one that is not there. A false positive costs exactly what a miss costs. |
| **Proved** | A failing test, or a specific input and the specific wrong output it produces. | "It feels off." Real instinct, zero points. Instinct is where a catch starts, not where it ends. |
| **Classified** | Named the class from the taxonomy. | Described the symptom only. The class is the part that generalizes to next week's diff. |
| **Durable fix** | Proposed the change that stops the class, and said which surface it belongs on. | Patched this instance and stopped. Or reached for a hook when a two-line code fix was the honest answer. |
{{< /tablewrap >}}

A perfect four is rare and is not the goal. The useful signal is the pattern: a reviewer who always loses *proved* needs practice writing failing tests, not more diffs. One who always loses *durable fix* is reviewing code but not yet reviewing the system. Those are different coaching problems and the rubric tells them apart in about three weeks.

{{< callout label="Deal clean diffs, and do not announce it" >}}

If every diff in the exercise contains a planted defect, you are not training reviewers. Instead, you are training a false-positive machine that finds a bug in anything, because it has learned that finding one is how you pass. So roughly one in four should be genuinely clean. That means correctly accepting a clean diff, with reasons, counts as a full four points, so praise it as loudly as a catch.

{{< /callout >}}

## The senior's run sheet {#s-5}

{{< sequence >}}
block | Don't | **Give the answer first.** Ask instead: "what would have to be true for this to be wrong?" That question generates the skill. Handing over the answer spends the whole exercise to save four minutes.
block | Don't | **React to the diff in front of them.** The moment you frown at line 40, the search is over. Keep your face out of it until the junior commits the verdict.
block | Don't | **Let it become a code review.** If you find yourself explaining how you would have written it, the exercise has reverted and the hour is gone. The diff is the material, not the subject.
pass | Do | **Say what you distrusted, and why, after the verdict.** Seniors flinch at certain diffs before they can articulate the reason. So articulating it afterward is the single most valuable thing you have to give, and it is what never comes up in normal review.
pass | Do | **Treat a `CHARTER-GAP` as your bug.** If "why is it written this way" is not answered anywhere in the repo, the team owes them that answer, so write it down that day. This is the exercise paying rent back to the codebase.
pass | Do | **End with one sentence.** Name which rubric point they lost and what to do differently next week. One, not five, because a list of five improvements is a list nobody acts on.
{{< /sequence >}}

{{< takeaway label="Fifteen minutes, protected" >}}

Ten minutes in the room, five minutes picking the diff. If you are routinely spending an hour, the exercise has drifted back into normal review, and the economics that made it worth doing are gone.

{{< /takeaway >}}

## Running it without a senior {#s-6}

{{< sequence >}}
pass | Best | **Two juniors, same diff, separate cards.** Fill them independently, then compare cards before comparing either to any answer key. Where you disagree is the lesson, and arguing a verdict with a peer is most of what the defend phase does anyway.
warn | Workable | **Seeded diffs with a written key.** Grade yourself against section 8. It is weaker, because you know in advance that a defect exists, which is the single biggest thing the exercise is supposed to withhold. It still teaches the taxonomy, which is worth a lot on its own.
warn | Workable | **The agent as adversary.** Ask it to make a small change, then open a *fresh* session to review it. Never the same session: it defends its own work, agrees with its own reasoning, and will happily talk you out of a correct catch.
block | Not a substitute | **Someone who knows what correct means here.** Policy inversion (class 1) is undetectable without knowing the business rule. That knowledge is local, undocumented more often than not, and lives in a person. So no model has it, and no exercise manufactures it.
{{< /sequence >}}

This is the honest limit of the page: reverse-review makes a senior's time go about four times further. It does not create one out of nothing. If your team has nobody who can say what the business rule actually is, that is a much larger problem than your review process. No exercise will solve it.

## Weekly, and measured in catches {#s-7}

A **catch** is a named class plus a proof, not a comment, not a suspicion, not a style objection. So counting catches instead of tickets changes what people optimize for, which is the only reason to count anything.

{{< sequence >}}
none | 4 weeks | Fills the card without prompting. Catches the loud classes: swallowed errors, scope creep, drifted docstrings. Still needs a nudge to write the proof.
warn | 12 weeks | Catches the quiet classes: policy inversion, imitation of the wrong pattern. Proves them with a failing test unprompted. Correctly accepts clean diffs, which is the harder half.
pass | 6 months | Reviews the diff and the charter at the same time. Files the `CHARTER-GAP` that stops the class for everyone, and can argue for doing nothing when a constraint would cost more than the defect.
{{< /sequence >}}

Those timelines are what this has looked like in practice on small teams. They are not a measured curve. Someone doing one card a week in a codebase they know well will move faster than the numbers suggest. Treat them as a shape, not a schedule.

{{< takeaway label="The habit is the deliverable" >}}

No single catch matters. What matters is that thirty minutes a week goes to the one skill the agent cannot supply. Do that for long enough and it becomes how somebody reads code.

{{< /takeaway >}}

## The seeded diffs {#s-8}

```code {caption="deal one diff" tag="block" tagtext="green, and that proves nothing"}
git clone https://github.com/tacoda/fulcorum-junior-to-senior-workshop.git
git clone https://github.com/tacoda/fulcorum-reverse-review.git

cd fulcorum-junior-to-senior-workshop/seed
pytest                        ⟦pass⟧# 3 passed, this is your baseline⟦/pass⟧

⟦dim⟧# the dealer picks one and does not say which class it is⟦/dim⟧
git apply ../../fulcorum-reverse-review/diffs/03-test-that-cannot-fail.diff
pytest                        ⟦block⟧# still green. start the clock.⟦/block⟧

⟦dim⟧# after the defend phase⟦/dim⟧
git apply -R ../../fulcorum-reverse-review/diffs/03-test-that-cannot-fail.diff
```

### What ships in the diffs folder

- **Seven defective diffs**, one per class in section 3, all of which leave the suite green.
- **Three clean diffs** that make a real, correct change. Deal these regularly and never flag them.
- **Answer keys in a separate folder** so the dealer can hand out a diff without reading its solution first. A dealer who knows the answer telegraphs it.

The filenames give away the class, which is fine for self-study and useless for a real session. Rename them to `a.diff` through `j.diff` before you deal them, or have the dealer apply the diff for the reviewer.

{{< takeaway label="Better than the seed: your own repo" >}}

Seeded diffs teach the taxonomy, but your own codebase teaches the thing that matters. Class 1 and class 7 exist only relative to a real policy and a real prevailing pattern. So once the vocabulary is in place, switch to reviewing actual agent output from last week's work and never go back.

{{< /takeaway >}}

{{< takeaway label="Where this sits" >}}

[The Comprehension Standard](/comprehension-standard/) sets the bar this exercise trains for. [The junior-to-senior workshop](/junior-to-senior/) is the one-hour lab that introduces the comprehension card, a green test suite, and a customer quietly overcharged a nickel.

{{< /takeaway >}}
