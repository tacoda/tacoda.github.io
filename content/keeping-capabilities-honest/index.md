---
title: Keeping Capabilities Honest
seo_title: Keeping Capabilities Honest · Harness Engineering · Ian Johnson
description: Commands, skills, sub-agents and servers are easy to install and hard to keep good. The two prices every capability charges, the five ways a catalog rots, how to buy determinism with a script instead of a rung, the four numbers that show whether any of it fires, and the promotion, demotion and deletion loop that keeps the bill flat. By Ian Johnson.
social_title: Keeping Capabilities Honest
social_description: A constraint that fails to fire lets a violation through, and you find out. A capability that fails to fire produces work that is merely worse, and nobody measures that.
twitter_description: Two prices, five kinds of rot, one script instead of a rung, and four numbers.
og_type: article
author: Ian Johnson
voice_register: argument
voice_english: ste
fonts: mono
styles:
- letterpress/core-parts.css
- letterpress/parts-links.css
- letterpress/parts-extra.css
layout: letterpress
eyebrow:
- Harness Engineering
- Keeping Capabilities Honest
- design standard
headline: A capability is bought once and *paid for* every turn.
standfirst: Installing a command, a skill, a sub-agent or a server takes an afternoon. Keeping a catalog of them good is the standing job, and it is a different job. So every capability charges rent on every turn and pays out only when it fires. A constraint that fails to fire lets a violation through, and you find out. But a capability that fails to fire produces work that is merely worse, and nobody measures that. That is why this page is the ledger, the determinism, and the four numbers that make the silence audible.
provenance:
- the argument · a capability is a trade, not an install. You spend context to buy reach, and the spending never stops
- 'the first half · [The Capability Ladder](/capability-ladder/) covers the mechanics: what each primitive is, and what makes a good one'
- the other half of the charter · [Constraint Engineering](/constraint-engineering/) models what an agent may not do
- the numbers · standing cost is measurable on your own machine and {{< xref "#s-9" >}}section 9{{< /xref >}} gives the queries. I publish no token table, because mine would be wrong for your repository within a week
- what is honest · I have measured constraint placement to a standard I trust. I have not measured capability placement the same way, and {{< xref "#s-8" >}}section 8{{< /xref >}} says what I would run
- where I fail it · level 2 of my own standard, and {{< xref "#s-12" >}}section 12{{< /xref >}} names the rule I miss
- reads alongside · [The Capability Ladder](/capability-ladder/) · [Anatomy of a Charter](/anatomy-of-a-charter/) · [Layers and Promotion](/layers-and-promotion/) · [The Eval Loop](/eval-loop/)
- license · CC BY 4.0. Take the ledger, not the vocabulary
signals:
- swatch: block
  term: Standing cost
  desc: What the capability charges on every turn, whether or not it fires. Paid in context, multiplied by turns.
- swatch: warn
  term: Invoked cost
  desc: What it charges when it does fire. Paid once, and the rung decides which window pays.
- swatch: pass
  term: Variance
  desc: How much the answer moves between two identical asks. What determinism is for, and what a script removes.
- swatch: dim
  term: Evidence
  desc: Whether it fired, whether it was right, and whether anything used what came back.
mermaid: true
toc_label: Sections
sections:
- id: s-0
  num: '0'
  meter:
  - 1
  - 0
  - 0
  - 0
  meter_label: Two prices
  aria_label: Two prices
  title: Two prices
  heading: Two prices, and teams only ever look at one of them
  thesis: Every capability has a standing cost and an invoked cost. The standing cost is what it puts in the window on every turn, whether it fires or not. The invoked cost is what it puts there when it does. Teams size capabilities by the second number and pay the first one thousands of times a week.
  chips:
  - kind: cost
    label: standing
    text: every turn, forever
  - kind: ctx
    label: invoked
    text: once, when it fires
  - kind: agent
    label: returned
    text: the rung that pays you back
  part_before: I · what decays
- id: s-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  meter_label: The invocation gap
  aria_label: The invocation gap
  title: The invocation gap
  heading: A constraint fails loudly, and a capability fails by producing slightly worse work
  thesis: A rule that does not fire lets a violation through. The violation shows up in a diff, a review or an incident, and you learn that the rule was wrong. A capability that does not fire produces a turn that was merely worse than it could have been. No diff records that. No review catches it. This is the central failure mode of the whole family.
  chips:
  - kind: hook
    label: constraint
    text: fails into evidence
  - kind: cost
    label: capability
    text: fails into silence
- id: s-2
  num: '2'
  meter:
  - 1
  - 0
  - 0
  - 0
  meter_label: Five kinds of rot
  aria_label: Five kinds of rot
  title: Five kinds of rot
  heading: Five ways a working catalog goes stale, and only one of them is visible
  thesis: A capability that worked in March can be useless in September without anybody touching it. The repository moved, a plugin updated, a sibling arrived, the model changed. Four of the five failures below leave no trace in any diff. That is why maintenance here is a measurement problem before it is a writing problem.
  chips:
  - kind: cost
    label: bloat
    text: the bill grows
  - kind: skill
    label: drift
    text: the trigger stops matching
  - kind: agent
    label: staleness
    text: the body describes a repository that moved
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: What it buys
  aria_label: What it buys
  title: What it buys
  heading: One green run tells you nothing, and that is what you are paying to fix
  thesis: A model that reads a file and judges it returns a distribution. Ask twice and you may get two verdicts. That is tolerable for advice and intolerable for a check, because a check exists so that somebody downstream can stop paying attention. Determinism is the property that makes not paying attention safe.
  chips:
  - kind: cost
    label: variance
    text: the same input, two answers
  - kind: mcp
    label: decidable
    text: then code decides it
  part_before: II · determinism
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: Run, do not read
  aria_label: Run, do not read
  title: Run, do not read
  heading: Run the checker, do not read the file
  thesis: The pattern is one line in a skill body and it is the whole of practical determinism. A capability that says *read the migration and confirm it is reversible* has invited variance into a decidable question. One that says *run the checker and fix what it reports* has removed it, at the price of a file in a directory.
  chips:
  - kind: skill
    label: run
    text: do not read
  - kind: cost
    label: no standing cost
    text: a script is free until it runs
  - kind: mcp
    label: exit codes
    text: the contract
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: One predicate, many mounts
  aria_label: One predicate, many mounts
  title: One predicate, many mounts
  heading: Write the predicate once, then decide separately who may skip it
  thesis: The same script can sit in a skill, in a command, behind a context wall, or in a hook where the agent cannot decline it. Those are four mounts of one predicate, and choosing between them is a constraint decision rather than a capability one. Conflating the two is how a check ends up somewhere it can be argued with.
  chips:
  - kind: skill
    label: one predicate
    text: many mounts
  - kind: gate
    label: skippable
    text: is a separate decision
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: Verdicts and judgment
  aria_label: Verdicts and judgment
  title: Verdicts and judgment
  heading: Code for verdicts, models for judgment, and the line between them is the design
  thesis: 'A script decides. It does not judge. Whether a migration is reversible is decidable. Whether a name is clear, whether a test asserts the thing that matters, whether an abstraction earns its keep: none of those are predicates. A script that pretends otherwise returns a confident wrong answer, with no distribution left to warn you.'
  chips:
  - kind: mcp
    label: decidable
    text: code settles it
  - kind: ctx
    label: judgment
    text: needs an eval, not a script
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: What order to buy in
  aria_label: What order to buy in
  title: What order to buy in
  heading: Buy the cheapest determinism that answers the question
  thesis: Four ways to make an answer repeatable, and they are not equally priced. A script costs nothing standing. A CLI costs nothing standing. A hook costs nothing in the window and takes the choice away from the agent. A server costs a schema on every turn forever. Buy from the top of that list down.
  chips:
  - kind: skill
    label: script
    text: first
  - kind: cmd
    label: cli
    text: if one exists
  - kind: gate
    label: hook
    text: if it must not be skipped
  - kind: mcp
    label: server
    text: for five reasons only
- id: s-8
  num: '8'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: Four numbers
  aria_label: Four numbers
  title: Four numbers
  heading: Four numbers, and the transcript already has three of them
  thesis: Three of these come out of session transcripts with a query. The fourth needs a week where you turn something off, or a golden set you maintain. Nobody has the fourth, and it is the one this whole page is about.
  chips:
  - kind: cost
    label: fires
    text: per week
  - kind: ctx
    label: right
    text: when it fires
  - kind: agent
    label: used
    text: after it returns
  - kind: mcp
    label: missed
    text: when it should have
  part_before: III · observability
- id: s-9
  num: '9'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: Instrumenting it
  aria_label: Instrumenting it
  title: Instrumenting it
  heading: Count it from the record, not from memory
  thesis: Memory flatters the capabilities you were proud of. The record does not. Session transcripts hold every tool call, every skill load and every sub-agent dispatch. So the first three numbers are a query away, and the fourth is a habit.
  chips:
  - kind: agent
    label: transcripts
    text: line-delimited json
  - kind: skill
    label: golden set
    text: six requests per capability
  - kind: cost
    label: ablation
    text: a week with it off
- id: s-10
  num: '10'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Promotion
  aria_label: Promotion
  title: Promotion
  heading: Rungs are not ranks, and demotion is the direction nobody goes
  thesis: Climbing the ladder costs standing tokens and blindness. Descending costs nothing but pride. Move a capability on an observation and write down which one, because the argument six months later will be about whether it was ever justified.
  chips:
  - kind: agent
    label: promote
    text: on a signal
  - kind: cost
    label: demote
    text: on the same evidence
  part_before: IV · the loop
- id: s-11
  num: '11'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: The budget
  aria_label: The budget
  title: The budget
  heading: A fixed standing budget, and a deletion day to enforce it
  thesis: 'Teams hold constraint charters to a fixed size because everyone can feel the cost of a rule. Nobody feels the cost of a skill, so capability catalogs grow without opposition. The repair is the same one: a number decided in advance, and a day in the calendar where the counts decide.'
  chips:
  - kind: cost
    label: budget
    text: standing lines, fixed
  - kind: gate
    label: deletion day
    text: the count decides
- id: s-12
  num: '12'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Conformance
  aria_label: Conformance
  title: Conformance
  heading: Sixteen rules, three levels, a cadence, and the one I fail
  thesis: A standard that cannot be failed is a mood. These are checkable, mostly by looking at files and twice by running a query. The rules that describe a capability's shape belong to the first half of this pair. I restate them here, because a standard split across two pages is not a standard.
  chips: []
footer:
- '**Keeping Capabilities Honest**, a design standard. CC BY 4.0. **Ian Johnson**, *Harness Engineering*.'
- 'The second half. [The Capability Ladder](/capability-ladder/) is the first: what each primitive is, and what makes a good one.'
- Reads alongside · [Constraint Engineering](/constraint-engineering/) (the other half of the charter) · [Anatomy of a Charter](/anatomy-of-a-charter/) (the fixed budget, borrowed here) · [Layers and Promotion](/layers-and-promotion/) (the measured constraint side) · [The Eval Loop](/eval-loop/) (what no script can decide) · [The Audit Trail](/audit-trail/) (evidence as a family)
- 'Color is semantic: <span style="color:var(--brick)">brick blocks</span> · <span style="color:var(--gold-ink)">gold warns</span> · <span style="color:var(--forest)">forest passes</span>.'
---

{{< part kicker="Part I" title="What decays" >}}

A catalog does not stay good on its own. So three sections follow on what pulls it apart: a compounding bill, a silent failure, and five ways a working set goes quietly stale.

{{< /part >}}

## Two prices, and teams only ever look at one of them {#s-0}

You spend the context budget on every request. A rule you wrote crowds out a rule you need. A tool schema you never call crowds out both. This is the resource capabilities compete for, and it is the reason the four rungs exist as four rungs rather than as one file format.

### 0.1 · The ledger

Read the standing column first. It is the one that compounds.

{{< tablewrap caption="the capability ledger · four rungs, from open to hidden" tag="block" tagtext="the standing column compounds" class="xwide" >}}
| Rung | Who invokes it | Standing cost · every turn | Invoked cost · once | What returns | Boundary |
| --- | --- | --- | --- | --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧command | a human types it. A model may too, unless you turn that off | a name and one line, and nothing at all when model invocation is off | the whole body, expanded in place | nothing. It *is* the turn | *none. A macro* |
| ⟦row data-signal='warn'⟧⟦class='k'⟧skill | the model, from the description. Or a human, by name | a name and one line | the body, then bundled files on demand | text, into this same window | convention. The model can read the file |
| ⟦row data-signal='pass'⟧⟦class='k'⟧sub-agent | the parent turn | a name and one line | a task out, a summary back. The work never lands here | a summary, and the parent chose its shape | context. Its own window, its own grant |
| ⟦row data-signal='pass'⟧⟦class='k'⟧MCP server | the model, by schema | every tool's schema, on every turn. The largest bill on this page | arguments out, a result back | a result, and no implementation | process. Another language, another machine if you like |
{{< /tablewrap >}}

### 0.2 · Where the invoked tokens land, which is the actual trade

The four rungs split cleanly in two, and the split is about which window pays rather than which is powerful. A command and a skill put their work in front of you. A sub-agent and an MCP server put their work somewhere else and hand back a result.

```mermaid {caption="which window pays for the work" tag="pass" tagtext="the lower two rungs wall it off" plain="1"}
flowchart TD
  N["a need arises in this turn"] --> C{"which rung carries it"}
  C -->|"command"| A["the body lands in this window"]
  C -->|"skill"| B["the body lands in this window"]
  C -->|"sub-agent"| S["the reading happens in another window"]
  C -->|"MCP server"| T["the work happens in another process"]
  S --> SR["a summary lands in this window"]
  T --> TR["a result lands in this window"]
  A --> W["this window, now smaller"]
  B --> W
  SR --> W
  TR --> W
  class N dim
  class C dim
  class A warn
  class B warn
  class S pass
  class T pass
  class SR pass
  class TR pass
  class W block
```

So the sub-agent is the one rung that can hand context back. It spends a one-line description on every turn and saves you a thousand lines of reading when it fires. Nothing else on the ladder does that. That is why a research task that would fill your window belongs there rather than in a skill.

### 0.3 · The arithmetic, which you can run today

Standing cost is a file size multiplied by every turn of every session that has the capability in scope. So get the multiplier, and the choice usually makes itself.

{{< sequence >}}
none | count the bill | Run `/context` in a fresh session. It reports what is standing in the window before you have asked for anything. That covers the system prompt, memory files, tool schemas, and the descriptions of every command, skill and sub-agent in scope.
none | count the turns | Take a normal working session and count assistant turns. Twenty is a small one. You pay the standing bill once per turn, so multiply.
warn | count the fires | Count how many times the capability actually fired in that session. {{< xref "#s-9" >}}Section 9{{< /xref >}} gets this from the transcript rather than from memory, because memory flatters the capabilities you were proud of.
block | divide | Standing cost times turns, divided by fires, is what one invocation really cost. A capability that fires twice a month and stands in every turn is not cheap because its file is short.
{{< /sequence >}}

I am not publishing a token table for the four rungs. The honest ranges are wide, and mine would be wrong for your repository within a week. What holds across setups is the shape. A description is tens of tokens, and a skill body runs hundreds to thousands. A chatty MCP server can stand for more than every skill you own put together. Measure the last one first.

{{< callout label="The bill nobody itemizes" >}}

An MCP server does not charge for the tools you call. It charges for the tools it *declares*. Twelve tools you never touch stand in the window on every turn, in full schema, with every parameter description. Enable a server for one tool and you have bought all twelve. The four cuts in [The Capability Ladder](/capability-ladder/#s-4) are what to do about it.

{{< /callout >}}

{{< takeaway label="The design rule the ledger produces" >}}

Push cost from the standing column into the invoked column. That is the entire reason progressive disclosure exists, and it is the one rule that applies to all four rungs. Keep the trigger short and the body as long as the job needs. Then keep the body out of this window whenever the job is bulk reading.

{{< /takeaway >}}

## A constraint fails loudly, and a capability fails by producing slightly worse work {#s-1}

Watch the two failures side by side. A hook that should have blocked a migration and did not leaves a migration in the tree. A skill that should have been loaded and was not leaves a commit message in the wrong format. It can also leave a test written the way the model likes rather than the way your suite is written. The second one merges.

So a capability needs an instrument that a constraint does not. You audit a constraint by its violations. You have to audit a capability by its invocations, and the invocation is the thing nobody watches. Between installing a capability and it doing any good, there are five gates, and every one of them fails quietly.

```mermaid {caption="five gates between an install and a benefit" tag="block" tagtext="every failure here is silent" plain="1"}
flowchart TD
  I["you install the capability"] --> G1{"is it in scope for this session"}
  G1 -->|"no"| D1["dead: wrong scope"]
  G1 -->|"yes"| G2{"did the description match the need"}
  G2 -->|"no"| D2["dead: never matched"]
  G2 -->|"yes"| G3{"did a sibling match harder"}
  G3 -->|"yes"| D3["dead: lost a collision"]
  G3 -->|"no"| G4{"did the body carry what it assumed"}
  G4 -->|"no"| D4["dead: broken on load"]
  G4 -->|"yes"| G5{"did the return get used"}
  G5 -->|"no"| D5["dead: result ignored"]
  G5 -->|"yes"| OK["the turn is better than it was"]
  class I dim
  class G1 dim
  class G2 dim
  class G3 dim
  class G4 dim
  class G5 dim
  class D1 block
  class D2 block
  class D3 block
  class D4 block
  class D5 block
  class OK pass
```

### 1.1 · The five deaths, and what each one looks like from the outside

{{< sequence >}}
block | wrong scope | The capability exists in a personal directory and the work happens in a repository, or it lives in a plugin nobody enabled. From the outside the agent looks like it ignored a skill it never had. <b>Tell:</b> it works for the author and nobody else.
block | never matched | The description says what the capability *is*, and the model needs to know when to *use* it. `Helpers for database work` matches nothing a user actually types. <b>Tell:</b> invoking it by name works perfectly, and it never fires on its own.
block | lost a collision | Two capabilities overlap and the more general one keeps winning. <b>Tell:</b> the specific one fires only when the general one is disabled, which is how most people discover the collision.
block | broken on load | The body assumes a path, a tool, a credential or a convention that is not there. The capability fires and then flounders, and the model works around it silently. <b>Tell:</b> transcripts show it loaded, then show the model doing the job by hand.
block | result ignored | A sub-agent returned a summary that did not answer the question, or an MCP tool returned four pages of JSON where a field was needed. The parent re-derives the answer and pays twice. <b>Tell:</b> the same lookup happens after the tool call that the tool call was supposed to settle.
{{< /sequence >}}

Four of those five are description and interface problems rather than implementation problems. The capability worked. Nobody found it, or nobody could use what came back. That ratio is why [The Capability Ladder](/capability-ladder/) gives a whole section to one line of frontmatter, and another to what comes back.

{{< takeaway label="The instrument, stated early because the rest of the page assumes it" >}}

Count invocations per capability per week, from the transcript rather than from memory. A capability with a standing cost and no invocations is a tax with a good reputation. {{< xref "#s-8" >}}Section 8{{< /xref >}} names the four numbers worth having, and {{< xref "#s-9" >}}section 9{{< /xref >}} is the counting procedure.

{{< /takeaway >}}

## Five ways a working catalog goes stale, and only one of them is visible {#s-2}

{{< tablewrap caption="five kinds of capability rot" tag="block" tagtext="only the first one shows up in a review" class="xwide" >}}
| Rot | What happens | What you see | The number that catches it |
| --- | --- | --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧catalog bloat | the set grows because adding is easy and removing feels like a loss | the standing bill rises quarter over quarter | standing lines, counted. {{< xref "#s-11" >}}Section 11{{< /xref >}} |
| ⟦row data-signal='block'⟧⟦class='k'⟧trigger drift | the words people use change, or a new sibling starts winning the match | nothing. It quietly stops firing | fires per week. {{< xref "#s-8" >}}Section 8{{< /xref >}} |
| ⟦row data-signal='block'⟧⟦class='k'⟧body staleness | the procedure names a path, a script or a convention the repository has moved on from | it fires, then the model works around it by hand | used after it fires |
| ⟦row data-signal='block'⟧⟦class='k'⟧grant creep | a tool gets added to make one task work, and never gets removed | nothing, until the day something writes what it should not have | read the grants. There is no metric for this one |
| ⟦row data-signal='warn'⟧⟦class='k'⟧variance | a decidable question is left to a model, so the answer moves between runs | a check that passes on Tuesday and fails on Thursday with no change between | the same input, judged five times. {{< xref "#s-3" >}}Section 3{{< /xref >}} |
{{< /tablewrap >}}

The five share one property. Each is a change in the *relationship* between a capability and its surroundings rather than a change in the capability itself. The file is the same file. The repository, the catalog, the vocabulary and the model around it are not, and none of those movements sends you a notification.

Two of the five have a repair that removes the failure mode instead of detecting it. Variance goes away when code decides a decidable question, which is Part II. Bloat goes away when the catalog has a fixed budget, which is {{< xref "#s-11" >}}section 11{{< /xref >}}. The other three you have to watch for, and Part III is how.

{{< callout label="The one that gets people" >}}

Body staleness is the failure that looks like success. The capability fires, the transcript shows it loaded, and the invocation count looks healthy. But the model quietly ignores what it said, because the paths are wrong. A count of fires cannot see it. Only reading what happened after the fire can, which is why {{< xref "#s-8" >}}section 8{{< /xref >}} keeps a number that costs human attention rather than a query.

{{< /callout >}}

{{< part close="1" kicker="Part II" title="Determinism" >}}

One of the five rots has a real cure rather than a detector. Anything decidable is something code can decide, and the code is cheaper than the rung people buy to get it. Five sections follow. They cover what determinism is worth, the pattern that installs it, and the one predicate behind several mounts. Then come the questions no script can answer, and the order to spend in.

{{< /part >}}

## One green run tells you nothing, and that is what you are paying to fix {#s-3}

Measure it before you argue about it. Take a question a capability answers, run it five times on the same input, and count the distinct answers. One is determinism. Two is a coin flip wearing a procedure. The count takes ten minutes and it settles more arguments about agent reliability than any amount of prompt editing.

{{< tablewrap caption="what variance costs, by what the answer is used for" tag="block" tagtext="the last row is the one that hurts" class="wide" >}}
| The answer feeds | Variance costs | Acceptable? |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧a suggestion to a human | a second opinion, occasionally a worse one | yes. This is what models are for |
| ⟦row data-signal='warn'⟧⟦class='k'⟧a step the agent then takes | a different path through the same job. Sometimes a wrong one | sometimes, if the next check is deterministic |
| ⟦row data-signal='block'⟧⟦class='k'⟧a gate somebody trusts | a green run that means nothing, and a red one nobody believes | no. This is the case that must be code |
{{< /tablewrap >}}

So the design question is never *is the model good at this*. Ask instead *is this decidable*. If it is, code decides it, and the model's job becomes choosing when to run the code and fixing what it reports. That division survives model changes, which is the other thing determinism buys and the one that matters over a year.

{{< takeaway label="The distinction to hold" >}}

Decidable is not the same as important, and it is not the same as easy. Whether a migration is reversible is decidable. Whether a name is clear is not, however much you want it to be. {{< xref "#s-6" >}}Section 6{{< /xref >}} draws that line, because putting a judgment behind a script gives you a confident wrong answer with no distribution left to warn you.

{{< /takeaway >}}

## Run the checker, do not read the file {#s-4}

Section 3 said the answer has to stop moving. This is how you make it stop. The mechanism is a file in a directory plus one sentence that tells the model to run it rather than think about it. No new rung, no schema, no process to keep alive.

### 4.1 · The sentence that carries it

Two phrasings matter and one of them is load-bearing. Naming the script is not enough, because a model that has already read the file will often answer from what it read. The instruction has to say the script is the authority: *run it, do not reimplement it*. That clause is what turns a suggestion into a procedure with one answer.

```code {caption="a bundled script and its contract" tag="pass" tagtext="machine-shaped output, so nothing has to be interpreted" plain="1"}
⟦dim⟧# in SKILL.md, the step that matters⟦/dim⟧
3. Run scripts/check_reversible.py against the new file.
   ⟦pass⟧Do not reimplement this check by reading the file yourself.⟦/pass⟧
   Fix every line it prints, then run it again.

⟦dim⟧# the script's contract, written down where the caller can see it⟦/dim⟧
⟦warn⟧exit 0⟦/warn⟧  nothing to report
⟦warn⟧exit 1⟦/warn⟧  findings on stdout, one per line:
        ⟦pass⟧path:line · rule · what to change⟦/pass⟧
⟦warn⟧exit 2⟦/warn⟧  the script itself could not run. Say so, do not guess

```

The third exit code is the part people leave out and the one that keeps a script honest. A checker that cannot distinguish *nothing wrong* from *I could not look* will report clean on the day it breaks. Then the model believes it. That failure has an exact analogue on the constraint side. [Layers and Promotion](/layers-and-promotion/) found a pipeline reporting done over a tree with two violations in it.

### 4.2 · Where a script can live

{{< sequence >}}
pass | in a skill | Bundled beside the procedure, granted by `allowed-tools`, run by name. No standing cost, no schema, no process to manage. This is the default and it is where most determinism belongs.
pass | in a command | Injected with `!` at expansion, so the prompt arrives holding facts rather than asking for them. Determinism at rung 0, and it cannot be forgotten because it is part of the text.
warn | in a sub-agent | The same trick behind a context wall. A child that runs the checker and returns its findings is cheaper than a child that reads the tree and forms an opinion.
block | in a hook or a gate | The same script, mounted where the agent cannot decline it. Now it is a constraint, and the other page owns the design.
{{< /sequence >}}

## Write the predicate once, then decide separately who may skip it {#s-5}

### 5.1 · The same job, three ways

Take one decidable check and carry it three ways. The variance column is what you are buying. The skippable column is what you are not.

{{< tablewrap caption="three ways to answer one decidable question" tag="warn" tagtext="a script the model may skip is still a script" class="xwide" >}}
| Carried as | Variance | Standing cost | Can be skipped | Use when |
| --- | --- | --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧prose in a skill: *check that…* | high. The model judges | a line | yes, silently | the question needs taste and cannot be decided |
| ⟦row data-signal='warn'⟧⟦class='k'⟧a bundled script the skill runs | none, when it runs | none | yes, if the model skips the step | decidable, and the agent should fix what it finds |
| ⟦row data-signal='pass'⟧⟦class='k'⟧a hook that runs the same script | none | none in the window | no | the answer must hold whether the agent cooperates or not |
{{< /tablewrap >}}

The three rows are one script with three mounts. That is the property [Constraint Engineering](/constraint-engineering/) asks of a good constraint: one identity, one predicate, many mounts. Write the predicate once. Then decide separately whether the agent may skip it. That decision is a constraint decision, so it does not belong to this ladder at all.

## Code for verdicts, models for judgment, and the line between them is the design {#s-6}

### 6.1 · The word test for decidable

Try to write the failing condition down. If you can state it without a word that requires taste, it is decidable and a script should own it. If the sentence needs *clear*, *reasonable*, *appropriate*, *idiomatic* or *meaningful*, you are holding a judgment, and no amount of scripting turns it into a predicate.

### 6.2 · Most judgments have a decidable shadow, and it is worth finding

The useful move is to split the question rather than pick a side. Almost every judgment contains a smaller decidable claim, and the script takes that part while the model keeps the rest. You get one answer where one answer is possible and an opinion only where an opinion is unavoidable.

{{< tablewrap caption="splitting a judgment from its shadow" tag="pass" tagtext="the shadow goes in a script, the rest stays a judgment" class="xwide" >}}
| The question | The decidable shadow | What is left for judgment |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧is this test meaningful | does it fail when the behavior it names is reverted | whether the behavior was worth pinning |
| ⟦row data-signal='pass'⟧⟦class='k'⟧is this migration safe | is it reversible, and does it lock a table | whether the backfill window is acceptable to the business |
| ⟦row data-signal='pass'⟧⟦class='k'⟧does this follow our conventions | the conventions a linter can express | the ones that are actually taste, which is most of the interesting ones |
| ⟦row data-signal='warn'⟧⟦class='k'⟧is this abstraction earning its keep | how many callers it has, and how many it had last quarter | all of it. The count is evidence, not a verdict |
{{< /tablewrap >}}

The last column hides a trap, and I fell into it. [Layers and Promotion](/layers-and-promotion/) found that a gate enforcing the decidable shadow of a rule makes the judging rung *look* deletable. The counts go green, the shadow is covered, and the part that needed taste is quietly no longer being asked. Keep both, and keep them labeled.

### 6.3 · Judgment needs an eval, not a script

Those questions belong to a model, and a model's answers need the apparatus in [The Eval Loop](/eval-loop/). That calls for a golden set, a distribution rather than one run, and a number that moves. The division of labor is the useful part. <b>Code for verdicts, models for selection and repair.</b> A capability that mixes them into one prose instruction gets the variance of the model on the question the script could have settled.

## Buy the cheapest determinism that answers the question {#s-7}

### 7.1 · The price ladder for a repeatable answer

Determinism has a price ladder of its own, and it runs in the opposite direction to the capability ladder in [The Capability Ladder](/capability-ladder/). The cheapest option sits at the bottom, so start there and climb only when a rung above buys something the rung below cannot.

{{< tablewrap caption="four ways to buy the same repeatable answer" tag="pass" tagtext="buy from the top down" class="xwide" >}}
| Buy | Standing cost | What it adds over the row above | Take it when |
| --- | --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧a bundled script | none | the answer stops moving | always, first. This is the default and it is usually enough |
| ⟦row data-signal='pass'⟧⟦class='k'⟧a CLI the agent already has | none | somebody else maintains it, and it is already authenticated | a good tool exists. Pin the invocations in a skill so nothing is guessed |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the same script in a hook | none in the window | the agent can no longer skip it | the answer must hold whether the agent cooperates or not |
| ⟦row data-signal='block'⟧⟦class='k'⟧an MCP server | a schema per tool, every turn | a credential the model never holds, other clients, a versioned contract | one of the five reasons, and repeatability is not one of them |
{{< /tablewrap >}}

Be strict about the last row. Reaching for a server to get repeatable answers is paying a schema on every turn for something a fifty-line script does for nothing. The five reasons that do justify it are in [the first half of this pair](/capability-ladder/#s-5), and repeatability is deliberately absent from the list.

{{< takeaway label="If you keep one ordering" >}}

A bundled script first. Then the same script mounted in a hook, if the agent must not skip it. Then an MCP server, and only for one of the five reasons in [the first half of this pair](/capability-ladder/#s-5). Those are several clients, an interactive sign-in, a broad surface worth typing, a vendor implementation, or a contract other teams build against. Reaching for a server to get repeatable answers is paying a schema on every turn for something a fifty-line script does for free.

{{< /takeaway >}}

{{< part close="1" kicker="Part III" title="Observability" >}}

A capability that fails silently needs an instrument, and the instrument is not a feeling about which skills are useful. Two sections: the four numbers worth having, and how to get three of them out of transcripts you already have.

{{< /part >}}

## Four numbers, and the transcript already has three of them {#s-8}

{{< tablewrap caption="the four numbers" tag="pass" tagtext="three are free, one costs a week" class="xwide" >}}
| Number | What it tells you | Where it comes from | What a bad value means |
| --- | --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧fires per week | whether the trigger works at all | the transcript | zero means a dead capability paying rent. Fix the description or delete it |
| ⟦row data-signal='warn'⟧⟦class='k'⟧right when it fires | whether it is winning the collisions it should | the transcript, read by hand | a general capability is eating a specific one. [the discovery section of the first half](/capability-ladder/#s-9) |
| ⟦row data-signal='warn'⟧⟦class='k'⟧used after it returns | whether the return value was worth crossing the boundary | the transcript, read by hand | the model did the job by hand afterward. Your return shape is wrong |
| ⟦row data-signal='block'⟧⟦class='k'⟧missed when it should have fired | the invocation gap itself | a week with it disabled, or a golden set of six requests | this is the number nobody has, and it is the one the page is about |
{{< /tablewrap >}}

{{< takeaway label="What I have measured, and what I have not" >}}

I ran twelve experiments on constraint placement and wrote them up in [Layers and Promotion](/layers-and-promotion/), including the two bugs in my own measurement. I have not run the equivalent for capability placement. The experiment I would run is the same shape. It uses one task set and four arms, with the same job carried as a command, a skill, a sub-agent and a server. It measures task quality, tokens standing and tokens invoked. Until somebody runs it, treat this page's ranking as accounting plus opinion. The accounting is the part you can check today on your own machine.

{{< /takeaway >}}

## Count it from the record, not from memory {#s-9}

### 9.1 · Counting the fires

Session transcripts are line-delimited JSON under the project directory in `~/.claude/projects/`. Their shape is not a published contract, so look at one record before trusting a query. Then count tool calls by name.

```code {caption="counting invocations across every session in a project" tag="pass" tagtext="check one record first, then run it" plain="1"}
⟦dim⟧# every tool call, by name, most used first⟦/dim⟧
jq -r 'select(.type=="assistant")
       | .message.content[]?
       | select(.type=="tool_use")
       | .name' ~/.claude/projects/⟦warn⟧<project>⟦/warn⟧/*.jsonl \
  | sort | uniq -c | sort -rn

⟦dim⟧# which skills actually loaded⟦/dim⟧
jq -r 'select(.type=="assistant")
       | .message.content[]?
       | select(.type=="tool_use" and .name=="Skill")
       | .input.skill' ~/.claude/projects/⟦warn⟧<project>⟦/warn⟧/*.jsonl \
  | sort | uniq -c | sort -rn

⟦dim⟧# MCP tools carry their server in the name: mcp__server__tool⟦/dim⟧
⟦dim⟧# A server with one busy tool and nineteen silent ones shows up here⟦/dim⟧
⟦dim⟧# as one row, and it is billing you for twenty.⟦/dim⟧

```

Join that count to the standing bill from `/context`, and you have the cost ratio from {{< xref "#s-0" >}}section 0{{< /xref >}}. That ratio is per capability, from your own work rather than from a table on a web page. Every capability with a standing line and a zero in the count column is a decision waiting to be made.

### 9.2 · The week with it turned off

The fourth number resists transcripts, because a capability that never fired left no trace of what it would have improved. Two ways to get at it, and the second is cheaper.

{{< sequence >}}
warn | the ablation | Disable one capability for a week and read the work it should have touched. Slow, noisy, and the only method that measures the real thing rather than the trigger.
pass | the golden set | Six requests per capability: three that should fire it, three near misses that should not. Run them in fresh sessions after every description edit. This measures the trigger rather than the benefit, and the trigger is where four of the twelve anti-patterns live.
{{< /sequence >}}

{{< part close="1" kicker="Part IV" title="The loop" >}}

What to do with the numbers. Three sections follow. They cover when to move a capability up or down the ladder, and how to hold the standing bill flat. The last one carries the standard and its cadence.

{{< /part >}}

## Rungs are not ranks, and demotion is the direction nobody goes {#s-10}

### 10.1 · Move on an observation, and record which one

The signals below are the ones I trust, and each row is an observation rather than a feeling. Record the observation next to the change. The argument two quarters later is always about whether the move was ever justified. The answer is either in a commit message or it is gone.

{{< tablewrap caption="move on evidence" tag="block" tagtext="the demotion rows are the ones I use most" class="xwide" >}}
| What you observe | Move | Why |
| --- | --- | --- |
| ⟦row class='group'⟧⟦colspan='3'⟧promotion | ⟦del⟧ | ⟦del⟧ |
| ⟦row data-signal='pass'⟧⟦class='k'⟧a command gets typed on most tasks of a kind | command → skill | the trigger is predictable, so give it to the model |
| ⟦row data-signal='pass'⟧⟦class='k'⟧a skill's load fills the window with reading | skill → sub-agent | the byproduct is the cost. Wall it off |
| ⟦row data-signal='pass'⟧⟦class='k'⟧a sub-agent's job needs a credential or a second client | sub-agent → MCP server | the process wall is the only rung that holds a secret |
| ⟦row data-signal='pass'⟧⟦class='k'⟧a bundled script is being called by three skills | script → MCP server | one implementation, several callers, one schema |
| ⟦row class='group'⟧⟦colspan='3'⟧demotion | ⟦del⟧ | ⟦del⟧ |
| ⟦row data-signal='warn'⟧⟦class='k'⟧a server declares many tools and you call one | MCP server → skill with a script | you were paying for nineteen schemas to use one |
| ⟦row data-signal='warn'⟧⟦class='k'⟧a sub-agent gets asked follow-ups every time | sub-agent → skill | the wall is in the wrong place, or the job is small |
| ⟦row data-signal='warn'⟧⟦class='k'⟧a skill never triggers, and works when named | skill → command | the trigger belongs to a human. Stop paying for the description |
| ⟦row data-signal='block'⟧⟦class='k'⟧a capability fires and nothing in the output changes | delete it | a standing cost with no effect is the worst row in the ledger |
{{< /tablewrap >}}

## A fixed standing budget, and a deletion day to enforce it {#s-11}

### 11.1 · Deletion day, for capabilities

[Anatomy of a Charter](/anatomy-of-a-charter/) holds the constraint side to a fixed budget, because growth is the default. Capabilities need the same discipline and get it less often, because a skill nobody uses feels harmless. It is not harmless. It stands in every turn and it competes for selection with the capability you needed.

So: a fixed number of standing lines, decided in advance. Adding one means removing one or making the case that the budget should rise. On deletion day, the invocation count decides. The argument that it might be useful later does not. A bundled file or a command can hold it at no standing cost until later arrives.

### 11.2 · The trade, as five rules of thumb

These are the shortcuts I actually use, offered as opinion. They are the ledger applied, and each one is a way of not paying standing cost for something that could be paid for on demand.

{{< standard >}}
Pay standing cost for <b>triggers</b>, never for knowledge. A description is a trigger. A reference table is knowledge and belongs behind one. | §0
When two rungs both work, take the one with the <b>smaller standing cost</b>. When the standing costs match, take the one whose failure is <b>louder</b>. | §1
A capability that fires less than weekly does not earn a line in every turn. Fold it into a neighbor as a bundled file, or let a human invoke it by name. | {{< xref "/capability-ladder/#s-7" >}}ladder §7{{< /xref >}}
Reach for a sub-agent when the <b>byproduct</b> is the cost, not when the task feels big. Volume of reading is the signal. Importance is not. | {{< xref "/capability-ladder/#s-3" >}}ladder §3{{< /xref >}}
Reach for a process wall only for several clients, an interactive sign-in, or a broad surface worth typing. Add a vendor implementation, or a contract other teams build against. Repeatability is a script. Five reasons, and tidiness is not among them. | {{< xref "/capability-ladder/#s-5" >}}ladder §5{{< /xref >}}
{{< /standard >}}

{{< takeaway label="The compression, if you only keep one paragraph" >}}

You are trading window space for reach. Rungs 0 and 1 put text in front of the model, so buy them for knowledge that changes what it does. Keep the always-on part to a line. Rungs 2 and 3 put a wall between the model and the work, so buy them when the work would otherwise crowd out the job. Everything else on these two pages is the accounting behind that sentence.

{{< /takeaway >}}

## Sixteen rules, three levels, a cadence, and the one I fail {#s-12}

### 12.1 · The rules

{{< standard >}}
Every capability names its <b>four attributes</b>: trigger, rung, grant, return. | {{< xref "/capability-ladder/#s-0" >}}ladder §0{{< /xref >}}
Run the <b>family test</b> before choosing a rung. A component whose removal lets the agent do more is a constraint, whatever file it lives in. | {{< xref "/capability-ladder/#s-0" >}}ladder §0{{< /xref >}}
Pay standing cost for triggers and <b>never for knowledge</b>. | §0
Know the <b>standing bill</b>. Run `/context` in a fresh session and be able to say what stands there and why. | §0 · §9
Every description states <b>what, when, and when not</b>. The negative trigger is not optional where a sibling exists. | {{< xref "/capability-ladder/#s-9" >}}ladder §9{{< /xref >}}
Every pair of capabilities in scope has a <b>one-sentence distinction</b>. If you cannot say it, the model cannot infer it. | {{< xref "/capability-ladder/#s-9" >}}ladder §9{{< /xref >}}
Every capability has a <b>golden set</b> of six requests: three that fire it, three near misses. | §9
Re-run the golden set after <b>any description edit</b>, including one that arrived in a plugin update. A trigger change is a behavior change. | §2 · §9
Every sub-agent declares its <b>grant</b> and its <b>return shape</b>. An omitted grant is the widest one. | {{< xref "/capability-ladder/#s-10" >}}ladder §10{{< /xref >}}
Skills keep <b>procedure in the body</b> and reference in bundled files. A body that loads a manual is a defect. | {{< xref "/capability-ladder/#s-2" >}}ladder §2{{< /xref >}}
Code decides anything <b>decidable</b>. Measure variance on any answer a gate trusts, and move it to a script when the count is above one. | §3 · §6
Buy determinism from the cheap end: a <b>script</b>, then a CLI, then a hook, then a server. Repeatability is not one of the five reasons for a process wall. | §7
Tools are shaped like the <b>task</b>, not like the upstream API, and they return the answer rather than the payload. | {{< xref "/capability-ladder/#s-4" >}}ladder §4{{< /xref >}}
Anything crossing a process wall from outside is <b>data, not instruction</b>, and the constraint that enforces that lives in your harness. | {{< xref "/capability-ladder/#s-4" >}}ladder §4{{< /xref >}}
Count <b>invocations per capability per week</b> from the transcript. Zero with a standing line is a decision, not a neutral state. | §8
Hold a <b>fixed standing budget</b> and a deletion day. Adding a line means removing one or arguing for the budget. | §11
{{< /standard >}}

### 12.2 · Three levels, and a cadence for each

{{< tablewrap caption="conformance levels" tag="warn" tagtext="level 2 is where the silence stops" class="xwide" >}}
| Level | Rules | Cadence | What it gets you |
| --- | --- | --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧1 · declared | 1, 2, 5, 6, 9, 10 | at review time, like code | every capability has a designed trigger, grant and return. No dead files by accident |
| ⟦row data-signal='pass'⟧⟦class='k'⟧2 · measured | level 1, plus 4, 7, 8, 15 | monthly, and on every description edit | you know what stands in the window and what fires. The silent failure stops being silent |
| ⟦row data-signal='pass'⟧⟦class='k'⟧3 · budgeted | level 2, plus 3, 11, 12, 16 | quarterly, on a date in the calendar | the catalog stops growing on its own, and the ladder is climbed on evidence |
{{< /tablewrap >}}

The cadence column matters more than the rule list. Every rule here that has ever slipped for me slipped because it had no date attached. A maintenance standard without a date is a preference. Put the monthly count and the quarterly deletion day in the same calendar the rest of your engineering rituals live in.

### 12.3 · Where I fail it

I am at level 2 and not level 3. The rule I miss is the last one. I have the invocation counts, but I have never held a deletion day for capabilities. So my own catalog has grown for months, while the constraint side of the same charter stayed inside a fixed budget. That asymmetry is why I wrote this page, and it is exactly the bias the page describes. Removing a rule feels like accepting risk, so it gets argued. Removing a skill feels like losing something for nothing, so it never gets raised.

{{< takeaway label="The one paragraph to keep" >}}

Capabilities are the half of the charter that fails quietly. Spend standing cost on triggers and invoked cost on everything else. Decide anything decidable with a script, and buy a process wall only for the five reasons that justify one. Then count the fires. A capability you cannot show firing is indistinguishable from one you never wrote, except that you are paying for it on every turn.

{{< /takeaway >}}
