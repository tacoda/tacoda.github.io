---
title: Cold Codebase
seo_title: Cold Codebase · Ian Johnson
description: 'A one-week exercise for your first days in a system you didn''t write: one trace, a hand-drawn map, a budget of twenty agent questions, and a claim you defend. By Ian Johnson.'
social_title: Cold Codebase
social_description: You can now change code you cannot name. A one-week exercise that makes comprehension deliberate again.
twitter_description: You can now change code you cannot name. A one-week exercise that makes comprehension deliberate again.
og_type: article
author: Ian Johnson
voice_register: informational
voice_english: ste
voice_first_person: 'exempt: reviewed 2026-08-27, kept impersonal by author decision'
fonts: mono
styles:
- letterpress/core-diagrams.css
- letterpress/links.css
layout: letterpress
eyebrow:
- Harness Engineering
- Cold Codebase
- one week
headline: You can now change code you *cannot name*.
standfirst: 'Unfamiliarity used to be self-limiting. You could not produce a plausible change to a system you had not read, so reading happened whether or not anyone planned it. That step is gone now, because an agent removes it, and the first casualty is the week where a new engineer built a model. This exercise puts that week back, with four deliverables: one trace, a hand-drawn map, twenty questions, and a claim you defend on Friday.'
provenance:
- who it's for · anyone in their first week on an unfamiliar system, and the person hosting them
- what you need · the system, a host with forty-five minutes across the week, and paper
- the agent · open, and rationed. Twenty questions. §4 is about which twenty
- pairs with · [Reverse-review](/reverse-review/) (reading a change) · [the Bisect Drill](/bisect-drill/) (hunting through history)
signals:
- swatch: pass
  term: Where questions
  desc: '"Where is discount logic handled?" The agent is excellent at these. Spend most of the budget here.'
- swatch: warn
  term: What questions
  desc: '"What does this function do?" Right most of the time, and confident when wrong. Verify by reading after.'
- swatch: block
  term: Why questions
  desc: '"Why is it written this way?" You will get a fluent answer that is not evidence. The real answer is local, historical, and often in nobody''s head.'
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
  meter_label: The premise
  aria_label: The premise
  title: What changed
  heading: Comprehension used to be a byproduct
  thesis: Nobody designed the first week. It worked anyway, because producing anything required understanding something first.
  chips: []
- id: s-1
  num: '1'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Five days
  aria_label: The week
  title: The week
  heading: Three deliverables, one budget
  thesis: About ninety minutes a day. The rest of the week is whatever onboarding you already do.
  chips:
  - kind: make
    label: deliver
    text: one map
  - kind: make
    label: deliver
    text: one claim
  - kind: make
    label: deliver
    text: one gap list
  - kind: gate
    label: budget
    text: 20 questions
- id: s-2
  num: '2'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: Monday
  aria_label: Monday
  title: Seams, one trace
  heading: Seams first, then exactly one trace
  thesis: The instinct is to read the source tree. That tree serves the people who already have the model.
  chips: []
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: Tuesday
  aria_label: Tuesday
  title: The map
  heading: Draw it by hand, and draw it badly
  thesis: A generated diagram lists everything. A model is a decision about what to leave out, and that decision is yours to make.
  chips:
  - kind: gate
    label: rule
    text: one page, by hand
  - kind: rule
    label: rule
    text: boxes own state or decide
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: Wednesday
  aria_label: Wednesday
  title: The budget
  heading: Twenty questions, and three kinds of answer
  thesis: Unlimited questions produce a transcript. A budget produces a decision about what you actually do not know.
  chips: []
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: Thursday
  aria_label: Thursday
  title: The claim
  heading: One claim that could be wrong
  thesis: A model you cannot test is a feeling about a system. Thursday converts it into something with an outcome.
  chips: []
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Friday
  aria_label: Friday
  title: Defense & gaps
  heading: The defense, and the asset that expires
  thesis: Thirty minutes. Twenty of them are the map, and ten are the most valuable list nobody collects.
  chips: []
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: The check
  aria_label: The test
  title: The memory test
  heading: Cover it and redraw it
  thesis: One test, five minutes, and it is not negotiable with yourself.
  chips: []
- id: s-8
  num: '8'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: 45 min
  aria_label: Running it
  title: Running it
  heading: The host's forty-five minutes, and two variants
  thesis: The host's main job is resisting the urge to give a tour.
  chips: []
- id: s-9
  num: '9'
  meter:
  - 1
  - 0
  - 1
  - 0
  - 1
  meter_label: Where it breaks
  aria_label: Failure modes
  title: Failure modes
  heading: Six ways the week evaporates
  thesis: Every one of them is someone being helpful.
  chips: []
footer:
- '**Cold Codebase**, a one-week exercise. **Ian Johnson**, *Harness Engineering*.'
- Pairs with · [Reverse-review](/reverse-review/) · [The Bisect Drill](/bisect-drill/) · [The First Ninety Days](/first-ninety-days/)
- Related · [The Comprehension Standard](/comprehension-standard/) · [The Seniority Ladder](/seniority-ladder/)
- 'Colour encodes question type: <span style="color:var(--forest)">where</span> · <span style="color:var(--gold-ink)">what</span> · <span style="color:var(--brick)">why</span>.'
---

## Comprehension used to be a byproduct {#s-0}

Physics enforced the old sequence. To change a function you had to find it, and to find it you had to learn the layout. Then, to make the change compile, you had to learn the types. And to make it pass, you had to learn what the tests believed. None of that was a curriculum. It was the toll you paid on the way to your first merged change, and everybody paid it.

The toll is optional now, because an agent will locate the function, match the surrounding style, satisfy the types, and get the suite green. It does all of that work in a system the person driving it could not draw on a napkin. Then the change often works, but no model forms, so the second week starts where the first did.

```mermaid {caption="the sequence that stopped being mandatory" tag="warn" tagtext="what to restore on purpose"}
flowchart TB
  subgraph before["BEFORE"]
    direction LR
    b1["need to change X"] --> b2["find X"] --> b3["read around X"] --> b4["model forms"] --> b5["change X"]
    bnote["comprehension was the toll, and it was compulsory"]
  end
  subgraph now["NOW"]
    direction LR
    n1["need to change X"] --> n2["change X"]
    nnote["model never forms, and nothing reports its absence"]
  end
  before ~~~ now
  class b4 pass
  class n2 warn
  class bnote dim
  class nnote block
```

This is not an argument for working without the agent. The argument is narrower: comprehension used to be free, and now you have to buy it on purpose. For a system you will work in for two years, a week is a fair price.

{{< takeaway label="The inversion this exercise runs on" >}}

For one week the agent is a comprehension instrument, not a production instrument. You may ask it anything, and you may not ship anything.

{{< /takeaway >}}

## Three deliverables, one budget {#s-1}

{{< sequence >}}
none | Monday | Find the seams. Pick one trace with the host. Follow it end to end, by hand.
pass | Tuesday | Draw the map. On paper, one page, boxes for things that own state or make decisions.
warn | Wednesday | Spend the question budget on what the map cannot answer. Redraw it afterwards.
warn | Thursday | Write one falsifiable claim about the system's behavior. Then run it and find out.
block | Friday | Thirty minutes with the host: defend the map, report the claim, hand over the gap list.
{{< /sequence >}}

{{< callout label="The one prohibition" >}}

No production changes this week. Not a typo fix, not a dependency bump, not the small Wednesday ticket that makes you feel useful. The offer will come, and whoever makes it means well, but if you accept it the week becomes ordinary onboarding and no model forms.

{{< /callout >}}

## Seams first, then exactly one trace {#s-2}

The boundaries define a system's shape, not the middle. Before opening any business logic, answer two questions: where does data get in, and where does it get out. Everything between those is detail you can acquire later, and most of it you correctly never will.

### The seams, in about twenty minutes

- **In:** HTTP routes, queue consumers, scheduled jobs, CLI entry points, webhooks. Find the file that registers them: every system has one, and it is the most informative file in the repo.
- **Out:** the database client, the outbound HTTP client, the queue publisher, anything that sends mail or money. Grep for the client, not for the concept.
- **State:** the schema, or the migrations directory. Table names are the closest thing most systems have to an honest domain glossary.

{{< takeaway label="Then: one trace, all the way down" >}}

Pick one real request or job with the host. Then follow it from the entry point to the last write it causes, reading every layer it passes through. That beats a horizontal survey of any single layer. Only the trace shows how the layers relate, rather than what the directory names claim.

{{< /takeaway >}}

Choose the trace for centrality, not simplicity. The health check endpoint feels easy, which is exactly why it teaches nothing. Instead, pick the thing the business would notice within ten minutes if it stopped. The host chooses on that basis during their fifteen minutes on Monday.

## Draw it by hand, and draw it badly {#s-3}

You could ask the agent for an architecture diagram in ten seconds, and it would be accurate, comprehensive, and useless. Accurate because it can read every import. Useless because a map of everything has no viewpoint, and a viewpoint is what you are trying to acquire. Drawing it badly, by hand, forces the only question that matters: what is central here?

### Rules for the map

{{< sequence >}}
pass | One page | If it does not fit, you are drawing files. Zoom out until it fits, then stop.
pass | Boxes | A box owns state or makes a decision. Helpers, utils, formatters and adapters are not boxes. Most of the source tree is not on this map, and that is correct.
pass | Arrows | Label every arrow with *what flows*, not with "uses". "order id" and "signed token" are labels. An unlabeled arrow, by contrast, means you have not followed it.
block | Question marks | Anything you cannot name gets a box marked "?". These are the most valuable marks on the page and they drive Wednesday. Do not fill them in from a guess.
{{< /sequence >}}

Do not tidy it. A map with three crossings out and a question mark in the corner is doing its job. By contrast, a clean second draft has often had its uncertainty edited out. That uncertainty was the only thing on the page nobody else already had.

## Twenty questions, and three kinds of answer {#s-4}

Twenty is arbitrary and the arbitrariness is fine; scarcity is the mechanism, not the number. But the three kinds of question matter more than the count, because their reliability differs. Treat them as one kind, and you end the week misinformed and confident about it.

{{< tablewrap caption="what the agent is worth, by question type" >}}
| Kind | Example | Reliability | What to do with it |
| --- | --- | --- | --- |
| Where | "Where is the retry policy applied?" | High | Take it. Then open the file, because the answer is a pointer and not a fact. |
| What | "What does `reconcile()` do?" | Mostly | Use as a reading aid. Read the function afterwards and check the summary against it. |
| ⟦row class='flag'⟧Why | "Why does this bypass the queue?" | None | Never accept. Go looking in the repo. If the repo cannot answer, it is a gap (§6). |
{{< /tablewrap >}}

{{< callout label="Why the why questions are poison here" >}}

The agent will answer them, fluently, in the same register as the other two. But the reason for a particular design is local and historical: an incident in March, a contract clause, a database that moved. That information is in commit messages, issues, and people. When the model supplies a plausible reason, you have acquired a false belief that will feel like knowledge for months.

{{< /callout >}}

Spend the budget on the question marks from Tuesday, mostly on *where*. Then redraw the map. Keep it. On Friday you show the host both maps, and the first one records what you thought the system was on Tuesday.

## One claim that could be wrong {#s-5}

Before you run anything, write down one prediction about behavior, specific enough that the run can prove it wrong. Then run it.

```code {caption="the claim, written before it is tested" tag="warn" tagtext="falsifiable or it doesn't count"}
⟦dim⟧CLAIM⟦/dim⟧
  If I submit an order with two line items and a discount code
  that has already been redeemed, then:
    · the order is created                       ⟦dim⟧← I think⟦/dim⟧
    · no discount row is written                 ⟦dim⟧← I think⟦/dim⟧
    · the customer sees the full price           ⟦dim⟧← I think⟦/dim⟧
    · nothing is logged at warn or above         ⟦dim⟧← least sure⟦/dim⟧

⟦dim⟧RESULT⟦/dim⟧
  ⟦pass⟧✓⟦/pass⟧ order created
  ⟦pass⟧✓⟦/pass⟧ no discount row
  ⟦block⟧✗⟦/block⟧ customer saw the discounted price anyway  ⟦block⟧← model was wrong⟦/block⟧
  ⟦pass⟧✓⟦/pass⟧ nothing logged

⟦dim⟧WHAT I HAD WRONG⟦/dim⟧
  Price display reads a cached total written before validation.
  The cache is a box I did not have on my map at all.
```

Mark the line you are least sure about before running. That mark is the honest part of the exercise, and it makes the result informative either way. Being right about a line you flagged as shaky is worth something. Being wrong about a line you were confident in is worth a great deal more.

{{< takeaway label="Wrong is the good outcome" >}}

A claim that comes back correct on every line was most likely too safe. The purpose is to find the edge of the model on a Thursday in week one, in a scratch environment. The alternative is March, in production.

{{< /takeaway >}}

## The defense, and the asset that expires {#s-6}

### Twenty minutes on the map

Walk the host through it, then let them ask. So an arrow prompts one question: what flows across it, and a box prompts another: what happens when it fails. Circle anything you answer with "I think". Circles are a fine result, because the host grades the map on honesty, not on completeness.

### Ten minutes on the gaps

Hand over the list of every question the codebase could not answer. Every "why is this like this" with no answer in a comment, commit message, issue, or charter rule.

{{< callout label="This list is a depreciating asset" >}}

Only a new person can see what the documentation leaves out, and that ability lasts about three weeks. After that the gaps become invisible, not because anybody filled them but because the person stopped noticing. Every engineer who joins and does not write this list down has audited the codebase and then thrown the audit away.

{{< /callout >}}

The host owes an answer or an admission on each item, that day. "Nobody knows, it predates all of us" is a legitimate answer. Write it into the repo in exactly those words, or the next person spends the same afternoon on it. This is where the exercise pays rent back to the codebase rather than only consuming senior time.

## Cover it and redraw it {#s-7}

Put the map face down. Redraw it from memory on a blank sheet, five minutes, no looking. Then compare.

What survives the redraw is your model. What does not survive was a diagram you made, which is a different thing that feels identical while you hold it. Most people lose about a third on the first attempt, and the lost third is informative. In most cases they copied it from the agent instead of tracing it by hand.

{{< takeaway label="The bar for the week" >}}

Redraw the trace path and the boxes it touches, from memory, correctly. Not the whole system. The one path you followed on Monday, and what it touches, is a fair definition of having arrived.

{{< /takeaway >}}

## The host's forty-five minutes, and two variants {#s-8}

{{< sequence >}}
warn | Mon · 15 min | Pick the trace together. Name the entry point and the last write, and stop talking. Do not explain the middle: the middle is the exercise.
block | Fri · 30 min | Take the defense. Ask about arrows and failure modes, answer the gap list, and write the answers into the repo the same day.
{{< /sequence >}}

{{< callout label="Why not the tour" >}}

The two-hour whiteboard walkthrough is the default, and it feels generous. The listener keeps almost none of it, because it arrives before there are any hooks to hang it on. The same two hours on Friday, spent answering questions the person generated, stick instead.

{{< /callout >}}

### Two variants

- **No host.** Use an open source repo and let the issue tracker be the oracle. Pick a closed bug, predict from your map which files the fix touched, then open the pull request and see. It is a weaker exercise on gaps and a strong one on claims.
- **Two people, one system.** Two new engineers, same trace, separate maps, no comparing until Friday. Those two honest maps of one system differ a lot. Discovering that difference in week one is a durable lesson about what a map is.

## Six ways the week evaporates {#s-9}

{{< sequence >}}
block | The small ticket | Someone offers it on Wednesday so the new person feels productive. It converts the week into ordinary onboarding, and it is the single most common way this fails.
block | The tour | A generous senior explains the architecture on Monday morning. But nothing sticks, and worse, the person now has borrowed vocabulary that hides which parts they cannot name.
block | Breadth-first | Reading the source tree top to bottom. Produces familiarity with names and no model of behavior, and one trace, all the way down, beats it every time.
block | The generated diagram | Comprehensive, accurate, viewpointless. If it did not cost you a decision about what to omit, it is not your map.
block | Accepting a why | You take the agent's account of why something is the way it is. That confident false history is worse than a known gap, because gaps get filled and false history does not.
block | The gap list nobody reads | You collect it on Friday and file it nowhere. Ignore the list twice and people stop writing it, which is the correct response. You have lost the only free audit of your documentation.
{{< /sequence >}}

{{< takeaway label="Where to start" >}}

If you adopt one piece of the week, adopt Monday: one trace, entry point to last write, followed by hand. Monday takes ninety minutes and needs no host beyond picking the trace, yet it produces more usable model than the rest of the week combined.

{{< /takeaway >}}
