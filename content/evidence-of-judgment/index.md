---
title: Evidence of Judgment
seo_title: Evidence of Judgment · Ian Johnson
description: 'How to build a promotion case when the diff was agent-written: six classes of evidence, the rejection log, where to store it so it survives, and what managers should ask for instead. By Ian Johnson.'
social_title: Evidence of Judgment
social_description: The work that proves you're senior leaves no trace unless you leave one. Six classes of evidence and where to keep them.
twitter_description: The work that proves you're senior leaves no trace unless you leave one. Six classes of evidence and where to keep them.
og_type: article
author: Ian Johnson
voice_register: argument
fonts: mono
styles:
- letterpress/core.css
- letterpress/links.css
layout: letterpress
eyebrow:
- Harness Engineering
- Evidence of Judgment
- the promotion case
headline: The work that proves you're senior *leaves no trace*.
standfirst: 'A merged pull request is a record. A suggestion you turned down is not, and neither is the feature that shrank from six weeks to two days. The incident you prevented by refusing something in March leaves no trace either. So once the agent writes the code, "look at my commits" stops being an argument. Everything that replaces it is subtractive: what got rejected, what did not escape, what got smaller. No system records any of it by default, which is why you record it yourself without turning the job into bookkeeping.'
provenance:
- who it's for · the engineer assembling a case, and the manager who has to read forty of them
- time cost · about a minute a day, if it happens at the moment rather than in review season
- what counts · defined by [the Seniority Ladder](/seniority-ladder/). This page is about having it when asked
- what it is not · a way to look busy. §7 is the list of ways this goes wrong
signals:
- swatch: pass
  term: Leaves a trace
  desc: Merged code, closed tickets, shipped features. Abundant now, and therefore no longer discriminating.
- swatch: warn
  term: Traceable only on purpose
  desc: Rejections, scope reductions, catches before merge. Real work, invisible unless written down within the hour.
- swatch: block
  term: The absence
  desc: The incident that never happened. Your best work produces nothing observable, which is why it needs an argument rather than a link.
toc_label: Document sections
sections:
- id: s-0
  num: '0'
  meter:
  - 0
  - 0
  - 0
  - 0
  meter_label: The problem
  aria_label: The problem
  title: The problem
  heading: Your evidence used to be a side effect of working
  thesis: Nobody kept a portfolio. The commit history was the portfolio, and doing the job produced it for free.
  chips: []
- id: s-1
  num: '1'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: What counts
  aria_label: Six classes
  title: Six classes
  heading: Six classes, and the rung each one argues for
  thesis: Not a list of everything good you did. Six shapes of evidence, each of which supports a specific claim about what a reviewer can trust you with.
  chips: []
- id: s-2
  num: '2'
  meter:
  - 1
  - 0
  - 0
  - 0
  meter_label: 15 seconds
  aria_label: The log
  title: The rejection log
  heading: The rejection log
  thesis: 'One line, written in the moment. The moment is not negotiable: nobody has ever successfully remembered these on a Sunday in November.'
  chips:
  - kind: rule
    label: rate
    text: one to three a week
  - kind: gate
    label: field
    text: cost if wrong
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Durable
  aria_label: In the artifact
  title: Put it in the artifact
  heading: The strongest version is not a log at all
  thesis: Write the rejection into the pull request, at the time. Then the version control system dates the record, not you.
  chips: []
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: Salvage
  aria_label: Reconstructing
  title: Reconstructing
  heading: Reconstructing a year you did not record
  thesis: Most people read this in month eleven. Here is what archaeology recovers, and an honest estimate of how much.
  chips: []
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: One page
  aria_label: The packet
  title: The packet
  heading: 'The packet: six claims, one page'
  thesis: A packet that needs eight pages is a packet whose author could not identify the six things that mattered. That failure is itself evidence.
  chips: []
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: The reader
  aria_label: Managers
  title: The other side
  heading: If you are the one reading forty of these
  thesis: Two obligations, and the second is the one that gets skipped.
  chips: []
- id: s-7
  num: '7'
  meter:
  - 1
  - 0
  - 1
  - 0
  meter_label: Five ways
  aria_label: Anti-patterns
  title: Anti-patterns
  heading: Five ways this turns into theatre
  thesis: The last one is fatal, and a well-meaning process improvement usually introduces it.
  chips: []
- id: s-8
  num: '8'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Today
  aria_label: Start
  title: Minimum version
  heading: The version that takes a minute a day
  thesis: Two habits. Everything else on this page is elaboration on these.
  chips: []
footer:
- '**Evidence of Judgment**, building a case when the diff was agent-written. **Ian Johnson**, *Harness Engineering*.'
- Pairs with · [The Seniority Ladder](/seniority-ladder/) (what counts) · [Reverse-review](/reverse-review/) (where catches come from)
- Related · [The First Ninety Days](/first-ninety-days/) · [Who's going to be senior in 2031?](/senior-2031/)
- 'Colour encodes visibility: <span style="color:var(--forest)">leaves a trace</span> · <span style="color:var(--gold-ink)">only on purpose</span> · <span style="color:var(--brick)">the absence</span>.'
---

## Your evidence used to be a side effect of working {#s-0}

That worked because writing the code and showing you could write the code were the same motion. The artifact and the evidence were one object. Now something else writes most of the artifact, so what you contributed sits in the difference between what it proposed and what shipped. Nothing stores that difference.

```code {caption="where the evidence went" tag="warn" tagtext="the whole problem"}
⟦dim⟧WHAT THE SYSTEM RECORDS⟦/dim⟧
  the commit that shipped  ·  the ticket that closed  ·  the review you approved

⟦dim⟧WHAT IT DOESN'T⟦/dim⟧
  ⟦warn⟧the version you rejected, and why⟦/warn⟧
  ⟦warn⟧the six weeks of work you argued down to two days⟦/warn⟧
  ⟦warn⟧the thing you asked about that nobody had considered⟦/warn⟧
  ⟦block⟧the outage that therefore did not occur⟦/block⟧

⟦dim⟧The bottom line has no artifact at all. It is a counterfactual,⟦/dim⟧
⟦dim⟧and counterfactuals need an argument rather than a link.⟦/dim⟧
```

There is a second-order effect worth naming, because it decides how urgent this is. Reviewers are already noticing that shipped volume has stopped correlating with quality, so the institution reaches for something else to count. If nobody supplies a better measure, they will settle on whatever is easiest to extract from the tooling. That metric will be worse than the one it replaced. So supplying the better measure is partly your job now.

## Six classes, and the rung each one argues for {#s-1}

{{< tablewrap caption="evidence classes, strongest first" >}}
| Class | The artifact | Argues for |
| --- | --- | --- |
| Rejections | Agent output you turned down, with the reason and the cost had you been wrong. | R2 · trusted to merge alone |
| Catches | Defects found before merge, with the class named, not just the instance. | R3 · trusted on others' work |
| Escapes owned | Something you approved that broke, and the specific thing you changed afterwards. | R3 · credibility |
| Constraints | A rule merged into the harness with the incident named. A rule deleted, with the reason. | R4 · trusted with the rules |
| Reductions | Work that got smaller or did not happen, with the before and after. | R5 · trusted with scope |
| ⟦row class='total'⟧Positions held | A correct call defended with evidence when someone senior disagreed. Or correctly abandoned. | All of them |
{{< /tablewrap >}}

{{< callout label="The counterintuitive one" >}}

Escapes owned belongs in the packet, near the top. Every other packet the reviewer reads that week contains no failures at all, which they know is false. A specific approval that went wrong, plus the specific thing you now check, is the cheapest credibility available. It also makes the five claims around it read as honest rather than curated.

{{< /callout >}}

Features delivered, tickets closed, lines written, and systems launched are all missing from the list. Those are not worthless, but they no longer distinguish anybody. So a packet built on them reads as a report on how much the agent produced while you were nearby.

## The rejection log {#s-2}

```code {caption="~/judgment.md · plain text, yours, portable" tag="warn" tagtext="one line each"}
2026-03-04  ⟦dim⟧#412⟦/dim⟧  agent used a float for the refund amount; switched to
                  integer cents. ⟦block⟧wrong → silent rounding loss on every refund⟦/block⟧

2026-03-11  ⟦dim⟧#418⟦/dim⟧  agent retried the payment call on timeout; we fail fast
                  here by policy. ⟦block⟧wrong → duplicate charges⟦/block⟧

2026-03-12  ⟦dim⟧—⟦/dim⟧     talked the export feature down from a scheduled pipeline
                  to a signed URL. ⟦warn⟧6 weeks → 2 days, no new infra⟦/warn⟧

2026-03-19  ⟦dim⟧#431⟦/dim⟧  approved the cache change; it broke stale reads in prod.
                  ⟦pass⟧now: any cache PR gets an explicit invalidation claim⟦/pass⟧
```

### The one field that matters

**Cost if wrong.** Without it a rejection log is a list of preferences and reads like fussiness. With it, each line becomes an argument. Turning down a suggestion that would have cost nothing is housekeeping and does not belong in the file. Turning down one that would have double-charged customers is the entire job. That difference is exactly what a reviewer is trying to establish.

### Two practical rules

- **Keep it somewhere you own.** A plain file in your own notes or a personal repo, not a company wiki you lose access to on your last day. The evidence should outlive the job, because the next conversation about your seniority may not be at this company.
- **One to three lines a week is the honest rate.** If you are writing twenty, you are logging keystrokes rather than judgment, and the file will be useless because nobody reads a log that long. If you are writing zero for a month, that is a genuine finding about the month and worth sitting with.

## The strongest version is not a log at all {#s-3}

A private log kept diligently all year and a private log written the week before review look identical on the page. That is a real problem and it is worth solving structurally rather than by asking people to trust you. A sentence in a pull request body from March is public, and its date is not yours to set. You also wrote it when you had nothing to gain.

```code {caption="three lines at the bottom of a PR description" tag="pass" tagtext="the durable record"}
## What the agent proposed, and what I did instead

- Proposed a retry with backoff on the charge call. Replaced with
  fail-fast: this path is not idempotent, so a retry risks a double
  charge. See CHARTER.md §payments.
- Proposed caching the tax lookup for 24h. Left uncached; rates
  change intraday during the state transition window in April.
```

This costs nothing extra, because you already made both decisions. It also does a second job immediately, because it is the most useful thing a reviewer can read. That paragraph tells them where you deviated from the obvious path, and why. Teams that adopt this as a norm find review gets faster, which is a better argument for adopting it than the promotion one.

{{< takeaway label="Then the private log is just an index" >}}

With the durable record living in pull requests, your own file shrinks to a list of pointers. The exception is everything with no pull request: scope conversations, meetings where you talked something down, questions you asked that changed a plan. Those still need writing down by hand, and they are frequently the most valuable entries in the file.

{{< /takeaway >}}

## Reconstructing a year you did not record {#s-4}

```code {caption="starting points, if you use GitHub" tag="warn" tagtext="archaeology"}
⟦dim⟧# your merged PRs with bodies, to find the ones where you explained a choice⟦/dim⟧
gh pr list --author "@me" --state merged --limit 200 \
  --json number,title,body,mergedAt

⟦dim⟧# PRs you reviewed: where your catches live⟦/dim⟧
gh search prs --reviewed-by "@me" --merged --merged-at ">2026-01-01"

⟦dim⟧# discussions you weighed into that were not yours⟦/dim⟧
gh search prs --commenter "@me" --merged-at ">2026-01-01"
```

### Then, in descending order of yield

{{< sequence >}}
pass | Best | Review comments the author acted on. A comment plus the commit that answered it is a documented catch, and the timestamps prove it happened before merge.
pass | Good | Design documents where the final scope differs from the first draft. The diff between versions is a reduction you can point at, and version history usually survives.
warn | Good | Incidents you were on. Look for what you changed afterwards, not for how fast the team resolved it.
warn | Underrated | Ask two colleagues: "what is something I stopped from happening?" People remember your refusals far better than you do, because they experienced them and you have moved on.
block | Lost | Nearly every rejection that never reached a pull request. This is the bulk of it, and it is gone.
{{< /sequence >}}

{{< callout label="Say which it is" >}}

Archaeology recovers maybe a third, and a label makes reconstructed evidence legitimate. "Reconstructed from PR history in October" is fine and honest. But presenting it as a log kept all year is a small lie about exactly the trait it claims. That is a bad trade at any odds.

{{< /callout >}}

## The packet: six claims, one page {#s-5}

One pattern, repeated six times: a claim in the vocabulary of the ladder, the evidence, and the consequence. Nothing else.

```code {caption="the shape of an entry" tag="pass" tagtext="claim · evidence · consequence"}
⟦pass⟧CLAIM⟦/pass⟧        I am the last check on payment-path changes.
⟦warn⟧EVIDENCE⟦/warn⟧     PR #418, #431, #447 — three agent-proposed retries
             rejected on the non-idempotent path, each with the
             policy cited in the PR body.
⟦block⟧CONSEQUENCE⟦/block⟧  A retry on that path double-charges. We have shipped
             none since March.

⟦pass⟧CLAIM⟦/pass⟧        I approved something that broke, and changed how I review.
⟦warn⟧EVIDENCE⟦/warn⟧     PR #431, incident 2026-03-19.
⟦block⟧CONSEQUENCE⟦/block⟧  Every cache change now needs an explicit invalidation
             claim. Two caught since, #455 and #470.
```

### Four rules for the page

- **Lead with the escape.** It buys the credibility that carries the other five.
- **No feature lists.** If anyone staffed on the same project could have written that line, cut it.
- **Consequence in the domain, not the codebase.** "Prevents duplicate charges" beats "improves correctness". The reader is deciding what to trust you with, not admiring the fix.
- **Link, do not paste.** Six links they can check beats six paragraphs they have to believe.

## If you are the one reading forty of these {#s-6}

### Ask for different things

- What did you turn down, and what would it have cost if you had been wrong?
- What got smaller because you were in the room?
- What did you approve that broke, and what do you check now that you did not check before?
- Which rule in our harness exists because of you? Which one did you remove?

And stop asking for impact denominated in shipped work. Volume now measures how fast somebody can drive a model. That is a real skill, and an easily acquired one, but it is not what a promotion should be recognising.

{{< callout label="The obligation that gets skipped" >}}

If you start asking for rejection logs without warning, you will not select for judgment. You will select for people who happened to keep notes, and you will disproportionately miss the people least likely to self-promote. And every review process already has that failure mode. So announce it a full cycle ahead, and put the pull request practice from §3 into the team's norms. Then the evidence accumulates for everyone by default, rather than for the diligent only.

{{< /callout >}}

The structural fix is worth more than the request. Once that section becomes standard in the template, every engineer produces this evidence as a byproduct of working. The old commit history had exactly that property, and it is the one worth getting back.

## Five ways this turns into theatre {#s-7}

{{< sequence >}}
block | Inflation | Logging every rejected autocomplete. Fifty entries of no consequence dilute four that mattered to zero, because the reader stops reading at entry six.
block | Borrowed credit | "I shipped forty pull requests" where the agent wrote them. Reviewers can tell, and the claim contaminates the true ones sitting next to it.
block | The wall of links | Thirty URLs and no claims. It asks the reader to do your synthesis. They will not, so they fall back on their prior impression of you.
block | Dressed-up archaeology | Reconstruction presented as a contemporaneous log. See §4: label it and it is fine, hide it and the packet misrepresents the exact trait under discussion.
block | Rejections as a metric | The moment somebody counts rejection *rate*, engineers manufacture rejections, and no dashboard can tell the manufactured ones from the real ones. Goodhart arrives here faster than almost anywhere else, because the supply costs nothing and never runs out.
{{< /sequence >}}

{{< callout label="Why the last one deserves a fight" >}}

Everything on this page works as evidence read by a human who can evaluate whether a specific refusal was wise. None of it works as a number on a dashboard. If someone proposes tracking rejections per engineer per sprint, say the proposal makes the signal worthless within one quarter. Offer the qualitative version instead.

{{< /callout >}}

## The version that takes a minute a day {#s-8}

{{< sequence >}}
pass | Habit one | On the next pull request, add one sentence: the agent proposed X, I did Y, because Z. Repeat on every pull request where that sentence is not trivial.
pass | Habit two | Keep one plain file. Add a line whenever you turn something down or talk something smaller, with the cost had you been wrong. One to three lines a week.
{{< /sequence >}}

In a year that is roughly a hundred and twenty lines, most of them timestamped by a system you do not control. They describe precisely the work that used to be invisible. Promotion aside, that file is also the most useful document you will own. It is the only honest record of what you were deciding while something else wrote the code.

{{< takeaway label="The real reason to keep it" >}}

Reviewing the file after six months tells you something no performance cycle will. If the entries are all small, the work is not exercising your judgment on anything that matters. That is a fact about the job rather than about you. Finding that out in month six is worth considerably more than winning the promotion in month twelve.

{{< /takeaway >}}
