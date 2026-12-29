---
title: The Capability Ladder
seo_title: The Capability Ladder · Harness Engineering · Ian Johnson
description: The other half of the charter, in mechanics. A command, a skill, a sub-agent and an MCP server are one ladder from open to hidden. What each one is, when a CLI or a plain API beats a server, what a plugin commits you to, what makes a good one at every rung, and how to get a capability found once you have written it. By Ian Johnson.
social_title: The Capability Ladder
social_description: 'Commands, skills, sub-agents, MCP servers and plugins: four rungs from open to hidden, and the mechanics of writing a good one at each.'
twitter_description: Half a charter says what the agent may not do. This is the half that says what it can do at all.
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
- The Capability Ladder
- the primitives
headline: Four rungs, from a macro to a *process*.
standfirst: 'Half a charter says what the agent may not do. The other half says what it can do at all. That half holds four primitives: a command, a skill, a sub-agent and an MCP server. So one ladder runs from a macro the model reads every word of to a process it can only call. This page covers the mechanics of each rung, what makes one good, and how to get a capability found once you have written it.'
provenance:
- the argument · four primitives, one axis. How much of this can the model reinterpret
- the other half · [Constraint Engineering](/constraint-engineering/) models what an agent may not do. This page models what it can
- 'the sequel · [Keeping Capabilities Honest](/keeping-capabilities-honest/) covers the second job: what each capability costs on every turn, how to make one deterministic, and how to tell whether it ever fires'
- what it is not · a features tour. The primitives are stable and the placement rule is the part that travels
- what is honest · I have measured constraint placement to a standard I trust and have not measured capability placement the same way. The sequel says what I would run
- reads alongside · [Anatomy of a Charter](/anatomy-of-a-charter/) · [Constraint Engineering](/constraint-engineering/) · [The Factory](/factory/) · [Prompt Injection](/prompt-injection/)
- license · CC BY 4.0. Take the ladder, not the vocabulary
signals:
- swatch: block
  term: Trigger
  desc: Who invokes it, and how they find it. The attribute a constraint never needs, because a constraint fires on its own.
- swatch: warn
  term: Rung
  desc: What carries it, and how much of it the model can read and reinterpret. None, convention, context, or process.
- swatch: pass
  term: Grant
  desc: What it may touch while it runs. Declared in a file, or inherited by accident.
- swatch: dim
  term: Return
  desc: What crosses back to the caller, and what stays behind. The half of the interface people forget to design.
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
  meter_label: The family test
  aria_label: The family test
  title: The family test
  heading: Run the family test backwards and you have found a capability
  thesis: A charter is easy to read as a list of prohibitions. Most of a working charter is not. It is the set of things the agent can do at all, and teams install those without designing them, because installing feels free. It is not free. A capability carries the same four attributes a constraint has, and one more that constraints never need.
  chips:
  - kind: cmd
    label: trigger
    text: who invokes it
  - kind: skill
    label: rung
    text: what carries it
  - kind: agent
    label: grant
    text: what it may touch
  - kind: mcp
    label: return
    text: what crosses back
  part_before: I · the family
- id: s-1
  num: '1'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: Command
  aria_label: Command
  title: Command
  heading: A command is a macro, and its discovery problem belongs to a human
  thesis: A command is a file of prompt text with a name. Somebody types the name and the text becomes the turn. Nothing is hidden, nothing is decided, and nothing fires unless a person makes it fire. That last property is the rung's whole advantage and its whole ceiling.
  chips:
  - kind: cmd
    label: rung 0
    text: open
  - kind: ctx
    label: trigger
    text: a human types it
  - kind: agent
    label: boundary
    text: none
  part_before: II · the four rungs
- id: s-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: Skill
  aria_label: Skill
  title: Skill
  heading: A skill is a module, and its description is the only part that is always there
  thesis: A skill is knowledge and procedure the model loads when it decides the job needs them. Here the trigger belongs to the model for the first time, which makes one line of frontmatter the most powerful text in the capability. Everything else in the design follows from keeping the standing cost at that one line.
  chips:
  - kind: skill
    label: rung 1
    text: loaded on demand
  - kind: ctx
    label: trigger
    text: the model, from a description
  - kind: cost
    label: boundary
    text: convention
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: Sub-agent
  aria_label: Sub-agent
  title: Sub-agent
  heading: A sub-agent is an object, and the summary it returns is the interface
  thesis: A sub-agent runs the work in a window the parent never sees and hands back a report. It is the only rung that gives context back rather than taking it, and the price of that is a lossy, one-shot return. Design the return first. Everything else about a sub-agent is easier than that part and matters less.
  chips:
  - kind: agent
    label: rung 2
    text: a context wall
  - kind: ctx
    label: trigger
    text: the parent turn
  - kind: mcp
    label: grant
    text: declared, not inherited
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: MCP server
  aria_label: MCP server
  title: MCP server
  heading: An MCP server is an interface with the implementation somewhere else
  thesis: At this rung the capability stops being text the model reads and becomes a process the model calls. Another language, another machine, credentials it never sees. You buy determinism and a real trust boundary. But you pay the largest standing bill on the ladder, and you pay it for every tool the server declares, not the ones you use.
  chips:
  - kind: mcp
    label: rung 3
    text: a process wall
  - kind: ctx
    label: trigger
    text: the model, by schema
  - kind: cost
    label: standing
    text: every schema, every turn
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: Server, CLI or API
  aria_label: Server, CLI or API
  title: Server, CLI or API
  heading: A CLI is a tool server whose schema you are not paying for
  thesis: 'Three things can reach an external system: a command-line tool the agent already has, a script that calls the API, or an MCP server. All three put a process between the model and the system. They differ in where the interface description lives, and that is what you are choosing between. Most teams reach for the third and needed the first.'
  chips:
  - kind: cmd
    label: cli
    text: schema in the model's head
  - kind: skill
    label: script
    text: schema in your file
  - kind: mcp
    label: server
    text: schema in your window
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: Plugins
  aria_label: Plugins
  title: Plugins
  heading: A plugin is not a rung. It is who owns the rungs
  thesis: 'A plugin ships commands, skills, sub-agents, hooks and server declarations under one name, from one repository, with one owner. It changes nothing about how any of them work, and everything about who decides what they say. So it is the packaging question and the layer question at once. And it is a dependency in the ordinary sense: it changes under you.'
  chips:
  - kind: config
    label: packaging
    text: not a rung
  - kind: cost
    label: standing
    text: the sum of what it ships
  - kind: hook
    label: ships constraints too
    text: read those first
  part_before: III · packaging
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: Choosing a rung
  aria_label: Choosing a rung
  title: Choosing a rung
  heading: Four questions, in order, and the default answer is a skill
  thesis: Placement on this ladder is not a judgment about how important the capability is. It rests on four facts about the work. First, who notices the need, and whether the work should stay out of this window. Then whether it needs a process wall, and how often it fires. Answer them in order and stop at the first one that decides.
  chips:
  - kind: cmd
    label: '1'
    text: who notices
  - kind: agent
    label: '2'
    text: which window pays
  - kind: mcp
    label: '3'
    text: process wall
  - kind: cost
    label: '4'
    text: how often
- id: s-8
  num: '8'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: A good one
  aria_label: A good one
  title: A good one
  heading: What a good one looks like, one rung at a time
  thesis: 'Placement is the first decision, and it is not the one that decides whether the capability works. These are the checklists I run before committing a capability. The tell at the end of each one is the symptom I look for when somebody says theirs does not work. Four rungs, four lists, and one property runs through all of them: say what comes back.'
  chips:
  - kind: cmd
    label: one job
    text: per capability
  - kind: skill
    label: one trigger
    text: stated in the caller's words
  - kind: agent
    label: one return
    text: shaped on purpose
  part_before: IV · quality
- id: s-9
  num: '9'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Discovery
  aria_label: Discovery
  title: Discovery
  heading: The description is an interface, and you are writing it for a reader who has one line
  thesis: Three of the four rungs are selected by a model reading a description. That description has two jobs and they pull against each other. It has to be short, because it stands in every turn. It has to be specific, because a vague one never matches. Almost every dead capability I have looked at died in that sentence.
  chips:
  - kind: ctx
    label: short
    text: it is a standing cost
  - kind: skill
    label: specific
    text: it is the trigger
  - kind: cost
    label: distinct
    text: siblings compete
- id: s-10
  num: '10'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Grants
  aria_label: Grants
  title: Grants
  heading: The grant is where the two ladders touch, and an omitted grant is the widest one
  thesis: Every capability runs holding some set of tools. That set is the one attribute that is a capability property and a constraint rung at the same time. On the constraint chain a tool grant sits just above prose, because it makes a whole class of action unrepresentable rather than discouraged. Leave the line out, and you have written the widest grant available, silently.
  chips:
  - kind: agent
    label: declare it
    text: in the file
  - kind: gate
    label: omitted
    text: means inherited
  - kind: mcp
    label: narrow
    text: beats instructed
- id: s-11
  num: '11'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: The catalog
  aria_label: The catalog
  title: The catalog
  heading: Every capability primitive, and the neighbors that get mistaken for one
  thesis: Eleven primitives carry capability. Three more package them. Six things sit next to them and belong to other families, and knowing which is which is most of what keeps a charter readable. The standing column is the one to read down.
  chips: []
- id: s-12
  num: '12'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Anti-patterns
  aria_label: Anti-patterns
  title: Anti-patterns
  heading: Twelve anti-patterns, and every one is a symptom of a missing attribute
  thesis: 'None of these are failures of effort. Each one is what you get when a capability was installed with three of its four attributes designed. Read the symptom column as a diagnosis: it names which of trigger, rung, grant or return was left to chance.'
  chips: []
footer:
- '**The Capability Ladder**, the primitives. CC BY 4.0. **Ian Johnson**, *Harness Engineering*.'
- 'The mechanics. [Keeping Capabilities Honest](/keeping-capabilities-honest/) is the second half: what these cost, how to make them deterministic, and how to tell whether they fire.'
- Reads alongside · [Constraint Engineering](/constraint-engineering/) (the other half of the charter) · [Anatomy of a Charter](/anatomy-of-a-charter/) (what goes in the charter) · [The Factory](/factory/) (capability across turns) · [Prompt Injection](/prompt-injection/) (what comes back through the wall)
- 'Color is semantic: <span style="color:var(--brick)">brick blocks</span> · <span style="color:var(--gold-ink)">gold warns</span> · <span style="color:var(--forest)">forest passes</span>.'
---

{{< part kicker="Part I" title="The family" >}}

What a capability is, the four attributes every one of them carries, and the two words this page prices everything in. One section, because the ladder starts in Part II.

{{< /part >}}

## Run the family test backwards and you have found a capability {#s-0}

[Constraint Engineering](/constraint-engineering/) ends its section on component families with a ten-second test. Remove the component and ask what changed. Run that test and keep only the answers that point one way.

{{< tablewrap caption="the family test, and the one answer this page follows" tag="pass" tagtext="remove it, then look" class="wide" >}}
| Remove it, and | You removed a | Where it is designed |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧the agent can do less | capability | this page |
| ⟦class='k'⟧the agent can do more | constraint | {{< xref "/constraint-engineering/" >}}Constraint Engineering{{< /xref >}} |
| ⟦class='k'⟧a number moved | setting | the charter's config block |
| ⟦class='k'⟧you know less about the run | evidence | {{< xref "/audit-trail/" >}}The Audit Trail{{< /xref >}} |
| ⟦class='k'⟧the agent forgot something | state | memory, and it needs an expiry |
{{< /tablewrap >}}

The five answers are exclusive in practice, not in theory. A skill that says *always run the formatter* reads like a capability and behaves like a rule. Remove it and the agent can do more, so it is a constraint, and it belongs in the charter at the rung the charter chose. That misfiling is the most common one I see. {{< xref "#s-12" >}}Section 12{{< /xref >}} lists it as an anti-pattern rather than a style preference.

### 0.1 · Four attributes, and the fourth is the new one

A constraint carries a layer, a rung, a policy and a verdict. A capability carries four of its own. Three of them have obvious counterparts. The fourth does not exist on the constraint side at all, because a constraint does not need to be found.

{{< tablewrap caption="the four attributes of one capability" tag="warn" tagtext="collapse any two and section 12 has a name for it" class="xwide" >}}
| Attribute | The question it answers | Constraint counterpart | Designed in |
| --- | --- | --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧trigger | Who invokes this, and how do they find it? | *none. A constraint fires on its own* | {{< xref "#s-9" >}}section 9{{< /xref >}} |
| ⟦class='k'⟧rung | What carries it, and how much of it can the model reinterpret? | rung: reach and authority | {{< xref "#s-1" >}}sections 1–5{{< /xref >}} |
| ⟦class='k'⟧grant | What may it touch while it runs? | layer: whose rule it is | {{< xref "#s-10" >}}section 10{{< /xref >}} |
| ⟦class='k'⟧return | What crosses back to the caller, and what stays behind? | policy: what happens when it fires | {{< xref "/keeping-capabilities-honest/#s-0" >}}the ledger, in the sequel{{< /xref >}} |
{{< /tablewrap >}}

The missing counterpart is the whole reason these two pages exist. A hook runs because an event happened, and a gate runs because the pipeline reached it. Neither one waits to be noticed. Every capability below waits instead, and three of the four wait on a model reading a one-line description.

### 0.2 · Two prices, named once

Every rung below carries two prices, so the two words are worth pinning here. The <b>standing cost</b> is what the capability puts in the context window on every turn, whether it fires or not. That is a name, a description, a schema. The <b>invoked cost</b> is what it adds when it does fire: a body, a file, a result. You pay the first thousands of times a week, and the second only when the work needs it.

That is the whole reason the ladder has four rungs rather than one file format. The accounting behind it belongs to the sequel rather than to this page. [Keeping Capabilities Honest](/keeping-capabilities-honest/) measures both prices, and the rest of this page states them per rung and moves on.

{{< takeaway label="The definition, so the rest of the page can be short" >}}

A **capability** is a component whose removal means the agent can do less. It is described by a trigger, a rung, a grant and a return. It charges context on every turn and pays out only when its trigger matches. Design all four attributes or you have installed a file and called it a design.

{{< /takeaway >}}

{{< part close="1" kicker="Part II" title="The four rungs" >}}

One ladder, from open to hidden. A command hides nothing and the model reads every word. A server hides everything but a schema. Each section states what the rung is, what it costs, what it buys, and the signal that you are standing on the wrong one. Section 5 handles the case where the answer is not a rung at all.

{{< /part >}}

## A command is a macro, and its discovery problem belongs to a human {#s-1}

{{< price >}}
standing | Standing cost | A name and one line. *Zero when you turn model invocation off.*
invoked | Invoked cost | The whole body, expanded in place, plus whatever it injects.
returns | What returns | Nothing. The command *is* the turn.
hides | Boundary | None. Every word is in the window and the model may rewrite the plan.
{{< /price >}}

### 1.1 · What it actually is

A markdown file, in the project at `.claude/commands/` or in the account at `~/.claude/commands/`, with a subdirectory for a namespace. The frontmatter is small and every field is a lever on the ledger.

```code {caption=".claude/commands/charter-check.md" tag="warn" tagtext="a rehearsed prompt with the context stapled to it" plain="1"}
⟦dim⟧---⟦/dim⟧
⟦warn⟧description⟦/warn⟧: Check the current diff against the charter's rung-1 rules
⟦warn⟧argument-hint⟦/warn⟧: [base-branch]
⟦warn⟧allowed-tools⟦/warn⟧: Bash(git diff:*)
⟦warn⟧disable-model-invocation⟦/warn⟧: true
⟦dim⟧---⟦/dim⟧

The diff under review, against ⟦pass⟧$1⟦/pass⟧:

⟦pass⟧!`git diff $1...HEAD --unified=0`⟦/pass⟧

Read ⟦pass⟧@docs/charter.md⟦/pass⟧. Check the diff against the rung-1 section only.
Report one line per violation, and nothing else. Do not fix anything.

```

Three of those lines matter most. `$1` and `$ARGUMENTS` make the file a function rather than a note. The `!` prefix runs a shell command when the command expands, then drops the output in, so the prompt arrives already holding its evidence. And `disable-model-invocation` takes the description out of the standing bill, which is the right default for anything a human always initiates.

### 1.2 · What the rung buys

- <b>Rehearsal.</b> A prompt you got right once, replayed exactly. This is worth more than it sounds, because most bad agent turns start with a badly stated ask.
- <b>Evidence at the front.</b> The `!` injection collects the diff, the log, the failing test before the model starts. It cannot forget to look.
- <b>Near-zero standing cost.</b> With model invocation off, a hundred commands cost you almost nothing on a turn that does not use them.
- <b>A human in the loop by construction.</b> Somebody chose to run this. For anything irreversible that is a feature, and [The Factory](/factory/) treats it as one of the places a human gets asked.

### 1.3 · The ceiling

A command cannot fire when the model needs it. It fires only when a person remembers it. So the moment a capability's value depends on running at the right time rather than a chosen time, this rung is wrong. And it is wrong in two directions.

{{< tablewrap caption="the two ways a command is the wrong rung" tag="block" tagtext="both are common" class="wide" >}}
| What you notice | What it means | Where it goes |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧it must run every time, and someone forgot | this is not a capability. It is a rule with a typing requirement | a hook, or a gate. {{< xref "/constraint-engineering/" >}}Constraint Engineering{{< /xref >}} |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the model should have known to do this | the trigger belongs to the model, not to you | a skill. {{< xref "#s-2" >}}Section 2{{< /xref >}} |
| ⟦class='k'⟧you type it constantly with the same arguments | it is a default, not a capability | the charter, or a setting |
{{< /tablewrap >}}

{{< callout label="The mistake worth naming once" >}}

A command that guards something that matters is a guardrail made of human memory. If the consequence of skipping it is a bad merge rather than a worse paragraph, it was never a capability. Promote it to a mechanism that fires on its own and keep the command as the convenient path, not as the enforcement.

{{< /callout >}}

## A skill is a module, and its description is the only part that is always there {#s-2}

{{< price >}}
standing | Standing cost | A name and one line, on every turn.
invoked | Invoked cost | The body when it triggers, then bundled files only if something reads them.
returns | What returns | Every word, into this same window. *Nothing is summarized.*
hides | Boundary | Convention. The model can read the file, argue with it, or ignore it.
{{< /price >}}

### 2.1 · Three levels, and the design work is deciding what lives where

A skill is a directory with a `SKILL.md` and whatever it needs beside it. The three levels are not a packaging detail. They are the two prices of {{< xref "#s-0" >}}section 0{{< /xref >}}, expressed as a file layout.

{{< tablewrap caption="the three levels of a skill" tag="pass" tagtext="move weight downward" class="xwide" >}}
| Level | What it holds | When it is paid for | Budget |
| --- | --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧description | when to use this, in the words a user would use | every turn | one or two sentences. Treat it as expensive |
| ⟦row data-signal='warn'⟧⟦class='k'⟧SKILL.md body | the procedure. The steps, the order, the refusals | on trigger | short enough to read in one pass |
| ⟦row data-signal='pass'⟧⟦class='k'⟧bundled files | reference tables, schemas, examples, scripts | only if something reads or runs them | as large as the job needs |
{{< /tablewrap >}}

```code {caption=".claude/skills/migration-writer/" tag="pass" tagtext="procedure in the body, reference in the files" plain="1"}
migration-writer/
├── ⟦warn⟧SKILL.md⟦/warn⟧          ⟦dim⟧the procedure. Around a page⟦/dim⟧
├── references/
│   ├── ⟦pass⟧column-types.md⟦/pass⟧   ⟦dim⟧the table nobody memorizes⟦/dim⟧
│   └── ⟦pass⟧rollback.md⟦/pass⟧       ⟦dim⟧read only when a rollback is asked for⟦/dim⟧
└── scripts/
    └── ⟦pass⟧check_reversible.py⟦/pass⟧  ⟦dim⟧deterministic. Run, do not read⟦/dim⟧

⟦dim⟧--- SKILL.md ---⟦/dim⟧
⟦dim⟧---⟦/dim⟧
⟦warn⟧name⟦/warn⟧: migration-writer
⟦warn⟧description⟦/warn⟧: Write, review or roll back a database migration in this
  repository. Use when the user mentions a migration, a schema change, adding
  or dropping a column, an index, or a backfill. Covers the reversibility
  check this repository requires before a migration can merge.
⟦warn⟧allowed-tools⟦/warn⟧: Read, Write, Edit, Bash(python scripts/check_reversible.py:*)
⟦dim⟧---⟦/dim⟧

1. Read the existing migrations in db/migrate to match the local style.
2. Write the migration. Every one is reversible or it does not merge.
3. Run scripts/check_reversible.py against the new file. Do not
   reimplement the check by reading the file yourself.
4. For column types, read references/column-types.md. Do not guess.

```

The script in that layout is the part people skip, and it is the cheapest determinism on the page. A bundled script has no standing cost, no schema, no process to run, and no configuration. It answers the same way every time. Reach for an MCP server after you have established that a script cannot do it, not before.

### 2.2 · What the rung buys

- <b>Knowledge that arrives when relevant.</b> This is the whole product. A reference library that costs one line until the moment it is needed.
- <b>Procedure with an order.</b> A skill can say *do this before that* in a way a note in the charter cannot. It arrives with the job rather than with the session.
- <b>Bundled determinism.</b> Scripts beside the procedure, invoked by name, with a grant that permits exactly them.
- <b>A shared unit.</b> Team-owned in the repository, account-owned for personal habits, or packaged in a plugin for distribution.

### 2.3 · The ceiling

Two limits stand here, and they differ in kind. The first is that the boundary is politeness. The model can read the skill file, disagree, and proceed. So a skill cannot refuse anything, and a rule that must be obeyed will not become obeyed by being written in a skill. Instead it becomes obeyed by a hook or a gate, and the skill is where the accompanying knowledge goes.

The second is that everything a skill loads lands in this window. A body that dumps a reference manual on trigger moves cost from the standing column into the invoked column, then blows that column. Bundled files exist for exactly this, and it is the most common repair I make to a skill somebody else wrote.

{{< takeaway label="The two tells that a skill is on the wrong rung" >}}

If its body is mostly reading, and the model then works from what it read, the skill wanted to be a sub-agent. {{< xref "#s-3" >}}Section 3{{< /xref >}} explains why the window pays for that mistake. If the model keeps declining to follow it, the skill wanted to be a constraint, and no stronger wording changes the rung it sits on.

{{< /takeaway >}}

## A sub-agent is an object, and the summary it returns is the interface {#s-3}

{{< price >}}
standing | Standing cost | A name and one line, on every turn.
invoked | Invoked cost | A task prompt out. The reading, the searching and the false starts happen elsewhere.
returns | What returns | A summary. *Often a net saving, which no other rung can offer.*
hides | Boundary | Context. Its own window, its own grant, its own model if you want one.
{{< /price >}}

### 3.1 · What it actually is

A markdown file in `.claude/agents/`. The frontmatter names it, describes when to use it, and declares the tools it may hold. The body is its system prompt, so the file is a job description rather than a procedure.

```code {caption=".claude/agents/charter-auditor.md" tag="pass" tagtext="a narrow grant and a stated return shape" plain="1"}
⟦dim⟧---⟦/dim⟧
⟦warn⟧name⟦/warn⟧: charter-auditor
⟦warn⟧description⟦/warn⟧: Audit a branch against the charter and report violations with
  file and line. Use when asked whether a change conforms, before opening a
  pull request, or when a reviewer disputes a rule.
⟦warn⟧tools⟦/warn⟧: Read, Grep, Glob, Bash(git log:*), Bash(git diff:*)
⟦warn⟧model⟦/warn⟧: sonnet
⟦dim⟧---⟦/dim⟧

You audit changes against docs/charter.md. You do not fix anything and you
do not write files.

⟦pass⟧Return exactly this shape, and nothing else:⟦/pass⟧
⟦pass⟧  one line per violation: path:line · rule id · what it violates⟦/pass⟧
⟦pass⟧  then a final line: N violations across M files⟦/pass⟧
⟦pass⟧If there are none, return exactly: no violations.⟦/pass⟧

```

Two lines in that file do most of the work. The `tools` line is a grant. A grant left off is a grant inherited by accident, which {{< xref "#s-10" >}}section 10{{< /xref >}} treats as a real defect rather than an untidiness. The return block is the interface. A sub-agent whose return shape is unstated returns prose, and prose is exactly what you were trying to keep out of the parent window.

### 3.2 · What the rung buys

- <b>Context back.</b> Twenty file reads happen somewhere else and eight lines come home. This is the only rung with that property and it is the main reason to use it.
- <b>Parallelism.</b> Several sub-agents at once, on independent work, and the wall-clock is the slowest one rather than the sum.
- <b>A narrower grant than the parent.</b> A reviewer that cannot write. An auditor that cannot push. The grant is the security property, and it is declared in a file rather than hoped for in a prompt.
- <b>A different model or effort.</b> Cheap and fast for mechanical fan-out, expensive and careful for the one judgment that matters.
- <b>Isolation when work collides.</b> Parallel agents that mutate files need separate worktrees, and that is a flag rather than a design.

### 3.3 · The ceiling, which is the return value

The parent cannot see what the sub-agent saw. That blindness is the whole point, and it is also the whole cost. Three consequences follow from it, and you can avoid the first two.

{{< sequence >}}
block | lossy | Anything the report leaves out is gone. The parent re-derives it and you have paid for the same reading twice. Fix it by stating the return shape, including the fields you will need later, such as file and line.
block | one shot | The sub-agent cannot ask you what you meant halfway through. An ambiguous task becomes a confident wrong answer. Fix it by putting the disambiguation in the task prompt, not in the agent file.
warn | two models | You now have two places to be wrong, and the parent has no way to check the child's work. This one does not have a fix. It has a price, and the four numbers in {{< xref "/keeping-capabilities-honest/#s-8" >}}Keeping Capabilities Honest{{< /xref >}} are how you find out what it is.
{{< /sequence >}}

```mermaid {caption="what crosses the wall, and what does not" tag="warn" tagtext="a dashed edge never crosses back" plain="1"}
flowchart LR
  P["the parent turn"] -->|"task prompt, plus a grant"| A["the sub-agent"]
  A --> R1["forty file reads"]
  A --> R2["three wrong guesses"]
  A --> R3["the finding"]
  R3 -->|"the report, in the stated shape"| P
  R1 -.->|"never crosses"| P
  R2 -.->|"never crosses"| P
  class P dim
  class A pass
  class R1 block
  class R2 block
  class R3 warn
```

### 3.4 · When it is the wrong rung

A sub-agent for a job that needs three lines of knowledge is a context wall around nothing. You paid a task prompt, a fresh system prompt and a round trip to avoid loading a paragraph. The rule I use: if the work does not make the parent read or search more than it wants to hold, it is a skill.

The other direction is subtler. If the parent keeps asking follow-up questions about what the child found, the wall is in the wrong place. Either the return shape is too narrow, or that work belonged in the parent's own window all along.

## An MCP server is an interface with the implementation somewhere else {#s-4}

{{< price >}}
standing | Standing cost | Every declared tool's full schema, on every turn. Plus any instructions the server injects.
invoked | Invoked cost | Arguments out, and whatever the server chose to return.
returns | What returns | A result, and no implementation. *Its size is the server author's decision, not yours.*
hides | Boundary | Process. The model cannot read the code, so it cannot work around a bad schema.
{{< /price >}}

### 4.1 · What it actually is

A server speaks the Model Context Protocol, over stdio to a local process or over HTTP to a remote one. Where you declare it decides who gets it. That is the layer decision [Anatomy of a Charter](/anatomy-of-a-charter/) describes: whoever owns the file owns the capability.

{{< tablewrap caption="where a server is declared, and what that commits you to" tag="warn" tagtext="project scope is a team decision" class="wide" >}}
| Scope | Who gets it | Use it when |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧project · `.mcp.json` | everyone who checks out the repository | the server is part of how this codebase is worked on |
| ⟦class='k'⟧user | you, in every project | a personal tool, and you accept the standing cost everywhere |
| ⟦row data-signal='warn'⟧⟦class='k'⟧local | you, in this project | trying it out, or holding credentials that must not be shared |
{{< /tablewrap >}}

```code {caption=".mcp.json" tag="warn" tagtext="checked in, so it is a commitment to the team's context budget" plain="1"}
{
  ⟦warn⟧"mcpServers"⟦/warn⟧: {
    ⟦pass⟧"incidents"⟦/pass⟧: {
      "type": "http",
      "url": "https://incidents.internal/mcp",
      ⟦dim⟧// auth happens out of band. The model never holds the token⟦/dim⟧
    },
    ⟦pass⟧"repo-graph"⟦/pass⟧: {
      "command": "uvx",
      "args": ["repo-graph-mcp", "--root", "."]
    }
  }
}

```

### 4.2 · Three primitives, and only one of them is priced per turn

Most teams use MCP as a tool bus and never touch the other two. That is a budget mistake as much as a design one, because tools are the expensive primitive and resources are the cheap one.

{{< tablewrap caption="what a server can offer" tag="block" tagtext="tools are the priced primitive" class="xwide" >}}
| Primitive | Who pulls it | Standing cost | Good for |
| --- | --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧tools | the model, when a schema matches | the full schema of every declared tool, every turn | actions, and lookups the model must decide to make |
| ⟦row data-signal='pass'⟧⟦class='k'⟧resources | a human or the model, by reference | none per item. They are fetched, not advertised | documents, records, dashboards. Anything addressable |
| ⟦row data-signal='warn'⟧⟦class='k'⟧prompts | a human, by name | a name and a line | server-side commands. Rung 0, shipped by whoever runs the server |
{{< /tablewrap >}}

A server's instructions are the fourth thing it can put in your window, and they arrive without being asked for. Read them before you enable the server in project scope. They are prose at rung 0 of the constraint chain, written by someone who has never seen your charter. The model cannot tell them apart from yours.

### 4.3 · What the rung buys

- <b>Determinism, though not exclusively.</b> The same call returns the same answer. A bundled script promises that too, for nothing, which is why {{< xref "#s-5" >}}section 5{{< /xref >}} keeps repeatability off the list of reasons to build one.
- <b>Credentials the model never holds.</b> The server authenticates. The model gets results. That is a genuine trust boundary rather than an instruction not to look.
- <b>Another machine.</b> The capability can be the thing your platform team already runs, where they run it. Another *language* is not on the list, because a bundled script can be written in any language you like.
- <b>One implementation, many clients.</b> A schema serves every agent and every editor you point at it. This is the reason to build a server rather than four skills.
- <b>A versionable contract.</b> The schema is the interface. You can change what is behind it without touching a single charter.

### 4.4 · The bill, and the four ways to cut it

A server with twenty tools stands in your window twenty times, in full, on every turn, with every parameter description. The tools you never call are indistinguishable from the ones you do. Four cuts, in the order I would make them.

{{< sequence >}}
pass | first | Turn off the servers this project does not need. Scope is the cheapest fix and the one nobody does, because enabling a server is a decision you make once and pay for daily.
pass | second | Use deferred schemas where the client offers them. Then a tool's full definition loads only when it is searched for, instead of standing in every turn. This turns rung 3's standing cost into something closer to a skill's.
warn | third | Cut the tool count. Tools should be shaped like the task, not like the upstream API. Five task-shaped tools beat thirty endpoint-shaped ones on cost and on selection accuracy at the same time.
warn | fourth | Cut the returns. A tool that answers a question should return the answer, not the payload it came in. Pages of JSON are an invoked cost the caller cannot refuse.
{{< /sequence >}}

### 4.5 · The ceiling, and it is not the cost

The process wall runs both ways. You cannot see in, and neither can the model. So a tool whose description is vague is a capability you cannot repair from the outside. On the skill rung a confused model can read the file and work it out. Here it can only call the thing and hope. As far as selection goes, the schema description *is* the capability itself. That puts the craft of {{< xref "#s-9" >}}section 9{{< /xref >}} in someone else's repository when the server is not yours.

The second limit is a security property rather than a cost. What comes back through the wall is text, and it lands in the window next to your instructions. A server that returns a third party's content is returning an untrusted string into a context that treats strings as instructions.

```mermaid {caption="the wall runs both ways, and the return is untrusted" tag="block" tagtext="brick is the part to treat as data, never as instruction" plain="1"}
flowchart LR
  M["the model"] -->|"a call that matches the schema"| S["the server, another process"]
  S -->|"credentials the model never sees"| U["the upstream system"]
  U -->|"content written by other people"| S
  S -->|"a result, as text, into your window"| M
  X["your charter, in the same window"] --- M
  class M dim
  class S pass
  class U block
  class X warn
```

[Prompt Injection](/prompt-injection/) covers that path properly. The capability-side rule is short: a tool that reaches content other people write needs its return treated as data. The constraint that enforces it does not live in the server. It lives in your harness, where you can see it.

{{< callout label="The server that should have been a script" >}}

One tool, your language, no credentials, no network, no other client. That is a script in a skill, and a skill costs one line where the server costs a schema on every turn. I have written this server twice and deleted it twice. The four questions in {{< xref "#s-7" >}}section 7{{< /xref >}} exist to stop me writing it a third time.

{{< /callout >}}

## A CLI is a tool server whose schema you are not paying for {#s-5}

Think about what a schema actually does. It tells the model what calls exist, what arguments they take, and what comes back. A CLI has all of that too. Its schema is the tool's own help text plus the model's prior knowledge of it, and neither stands in your context window on every turn. That is the trade in one sentence. The rest of this section covers the cases where it goes the other way.

{{< tablewrap caption="three ways to reach one external system" tag="warn" tagtext="the difference is where the interface lives" class="xwide" >}}
|  | A CLI, run with Bash | A script calling the API | An MCP server |
| --- | --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧interface lives | in the tool's help, and in what the model already knows | in your file, which you wrote | in your window, on every turn |
| ⟦row data-signal='pass'⟧⟦class='k'⟧standing cost | none | none | a full schema per declared tool |
| ⟦class='k'⟧discovery | the model guesses flags. Sometimes wrongly | none to guess. The script is the interface | typed and advertised. The strongest of the three |
| ⟦class='k'⟧auth | the tool's own credential store. The model never sees a token | an environment variable the script reads | the server's, including interactive sign-in flows |
| ⟦class='k'⟧grant precision | excellent. `Bash(gh pr view:*)` is one subcommand | excellent. One script, granted by name | per tool, and only for the tools it declares |
| ⟦class='k'⟧output shape | whatever it prints. Yours to pipe and trim | exactly what you return | whatever the server author chose |
| ⟦class='k'⟧other clients | anyone with a shell | nobody. It is yours | every client that speaks the protocol |
| ⟦row data-signal='block'⟧⟦class='k'⟧fails by | a wrong flag, retried. Turns spent guessing | going stale when the API moves | standing cost, and a schema you cannot repair |
{{< /tablewrap >}}

### 5.1 · The order to try them in

{{< sequence >}}
pass | first · a CLI | Is there a maintained command-line tool, already installed and already authenticated on this machine? Then use it, grant the exact subcommands, and write a skill that names the two or three invocations you actually want. The skill removes the guessing, which is the CLI's only real weakness.
pass | second · a script | No CLI, or the CLI prints the wrong shape? A script in a skill directory calls the API and returns the field. You own the request, the retries and the output. No standing cost, and the determinism half of [Keeping Capabilities Honest](/keeping-capabilities-honest/) is mostly about this option.
warn | third · a server | Reach for MCP only when one of five things is true. Several clients or agents need the same access. Sign-in is an interactive flow the model must not handle. The surface is broad enough that typed discovery pays for itself. A vendor already ships a server you would otherwise reimplement. Or other teams need a versioned contract to build against.
block | then check | Count the tools the server declares and multiply by turns per week. If you are enabling twenty schemas to call one of them, go back to the first row.
{{< /sequence >}}

```code {caption="the same lookup, three ways" tag="pass" tagtext="the first two cost nothing until they run" plain="1"}
⟦dim⟧# a CLI, pinned in a skill so nothing is guessed⟦/dim⟧
⟦warn⟧allowed-tools⟦/warn⟧: Bash(gh pr view:*), Bash(gh pr diff:*)

2. Read the pull request with:
     ⟦pass⟧gh pr view $NUMBER --json title,body,files⟦/pass⟧
   Do not use other gh subcommands for this step.

⟦dim⟧# a script, when the CLI's output is the wrong shape⟦/dim⟧
scripts/pr_summary.py ⟦pass⟧$NUMBER⟦/pass⟧   ⟦dim⟧# prints five lines, not five pages⟦/dim⟧

⟦dim⟧# a server, when four other agents need the same access⟦/dim⟧
⟦warn⟧mcp__reviews__get_pull_request⟦/warn⟧   ⟦dim⟧# a schema, standing, every turn⟦/dim⟧

```

### 5.2 · The honest case for the server

The CLI route has a cost the ledger does not show. The model guesses a flag, the command fails, it reads the help text, and it tries again. That is three turns for a lookup. A typed schema makes that failure rare, and a broad surface makes it common. So the wider the tool you reach for, the better the server looks. A skill that pins the exact invocations closes most of the gap for a few commands, and none of it for forty.

The second honest case is authentication. A CLI works because someone signed in on that machine. A server can own the sign-in flow, refresh the token, and keep the credential in a process the model cannot read. When the alternative is a token pasted into an environment variable, the server buys a real security property, not just tidiness.

{{< callout label="The wrapper" >}}

Wrapping a CLI you already have in an MCP server is the most expensive way to gain nothing. You pay a schema on every turn for a capability `Bash` already provided. You also lose the ability to pipe and trim the output, and you add a process to keep alive. If the model keeps getting the flags wrong, the fix is a skill with the invocations written down.

{{< /callout >}}

{{< part close="1" kicker="Part III" title="Packaging and placement" >}}

Who owns a capability, and which rung it belongs on. Two sections. The first decides who may change the words. The second is the question everyone asks first and should ask second.

{{< /part >}}

## A plugin is not a rung. It is who owns the rungs {#s-6}

Before plugins, a capability could live in two places: your account or this repository. Both answers are about you. A plugin adds a third, and that third one is about somebody else. It earns a section of its own rather than a line in the catalog.

{{< tablewrap caption="the four places a capability can live" tag="warn" tagtext="the last row is the only one that changes without you" class="xwide" >}}
| Lives in | Who owns the words | Who gets it | Updates | Right when |
| --- | --- | --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧user scope | you | you, in every project | when you edit it | personal habits, and nothing a teammate depends on |
| ⟦row data-signal='pass'⟧⟦class='k'⟧project scope | whoever reviews the repository | everyone with a checkout | through review, like code | this codebase's practices. The default, and it should stay the default |
| ⟦row data-signal='warn'⟧⟦class='k'⟧a plugin you publish | your team | every project that enables it | when you release | three or more repositories need the same capability |
| ⟦row data-signal='block'⟧⟦class='k'⟧a plugin you install | somebody else | every project that enables it | when they release. Read the diff | a vendor or a community already solved it well |
{{< /tablewrap >}}

### 6.1 · What is in the box, and why all five parts matter

A plugin can carry more than capabilities, and the parts that are not capabilities are the ones to read first. Enabling a plugin can enforce rules, grant tool access, and put prose in your window on every turn. None of that is visible from its name.

{{< tablewrap caption="what a plugin can ship" tag="block" tagtext="two of these five are constraints, not capabilities" class="wide" >}}
| Part | Family | What enabling it means |
| --- | --- | --- |
| ⟦class='k'⟧commands | capability, rung 0 | new names a human can type. Cheap and visible |
| ⟦class='k'⟧skills | capability, rung 1 | new standing lines, and new competitors for every trigger you own |
| ⟦class='k'⟧sub-agents | capability, rung 2 | new standing lines, and grants written by somebody else |
| ⟦row data-signal='block'⟧⟦class='k'⟧hooks | <b>constraint</b> | code that runs on your events. Read every one before enabling |
| ⟦row data-signal='block'⟧⟦class='k'⟧server declarations | capability, rung 3, plus a trust boundary | schemas standing in every turn, and a process holding credentials |
{{< /tablewrap >}}

### 6.2 · The two costs a plugin adds that a local file does not

The first is arithmetic. A plugin's standing cost is the sum of everything it ships, not the part you wanted. Enable it for one skill and you are paying for its other six, plus any server it declares. That is the same bill as before and now somebody else decides its size.

The second has no local equivalent. A plugin author has never seen your catalog, so their descriptions cannot avoid colliding with yours. The sibling test from {{< xref "#s-9" >}}section 9{{< /xref >}} now runs across a boundary you do not control, and the loser of a collision fails silently. So an update can quietly disable a skill of your own that used to fire.

{{< sequence >}}
warn | on install | Read the descriptions, not the README. Descriptions decide triggers, and they are the part that competes with your own capabilities.
block | on install | Read every hook and every server declaration. These two can enforce and can hold credentials, and neither is what most people think they are enabling.
warn | on install | Count the standing lines it adds and say the number out loud. If the plugin does not document it, count it yourself with `/context` before and after.
pass | on update | Diff the descriptions. A body change is a behavior change you will notice. A description change is a trigger change you will not.
pass | quarterly | Ask which of its capabilities actually fired. A plugin is the easiest place for dead weight to hide, because nobody feels responsible for pruning somebody else's package.
{{< /sequence >}}

### 6.3 · When to publish one

Three repositories is my threshold. Below that, project scope is simpler, reviewable in the normal way, and impossible to forget you have. Above it, copying the same skill by hand produces four versions that drift. That drift is the failure a package exists to prevent.

The other good reason is handing someone a working setup rather than instructions. A team that owns a domain, its practices, its checkers and its access can ship all of that as one thing. That is the strongest form of the layer idea in [Anatomy of a Charter](/anatomy-of-a-charter/). The people who own the practice own the file that carries it, and consumers get the next version without being told.

{{< takeaway label="What makes a good plugin" >}}

One theme, so a consumer can say what enabling it means. A documented standing cost, in lines and in schemas. Names specific enough not to collide with a local catalog it has never seen. Hooks and server declarations kept separable from the skills, so someone can take the knowledge without the enforcement. And a changelog that treats a description edit as a breaking change, because for triggers it is one.

{{< /takeaway >}}

## Four questions, in order, and the default answer is a skill {#s-7}

### 7.1 · The procedure

{{< sequence >}}
block | before all four | Run the family test. If removing the thing lets the agent do *more*, you are placing a constraint and this is the wrong ladder. Wanting it obeyed is not a reason to write it as a capability, and writing it as a capability is how it stops being obeyed.
warn | question 1 | <b>Who notices the need?</b> A human, at a moment of their choosing, means a <b>command</b>. Turn model invocation off and the standing cost goes to zero. If the answer is that it must happen every time, go back to the line above.
pass | question 2 | <b>Does the work belong in another window?</b> Bulk reading, wide search, exploration with dead ends, anything whose byproduct is bigger than its answer, means a <b>sub-agent</b>. This is the only rung that hands context back, so spend it where the byproduct is the problem.
pass | question 3 | <b>Does it need a process wall?</b> This means an <b>MCP server</b> when one of the five reasons in {{< xref "#s-5" >}}section 5{{< /xref >}} holds. Several clients need the same access. Sign-in is an interactive flow. The surface is broad enough that typed discovery pays for itself. A vendor already ships it. Or other teams need a versioned contract. Repeatability is not on that list, because a script already gives you that.
warn | question 4 | <b>Otherwise it is a skill.</b> Then ask how often it fires. Weekly or more earns its standing line. Monthly is a skill whose description you should sharpen or a bundled file on a skill you already have.
{{< /sequence >}}

```mermaid {caption="the decision, as asked" tag="pass" tagtext="stop at the first question that decides" plain="1"}
flowchart TD
  Q0{"remove it: can the agent do more"} -->|"yes"| CON["a constraint. Wrong ladder"]
  Q0 -->|"no"| Q1{"who notices the need"}
  Q1 -->|"a human, when they choose"| CMD["command"]
  Q1 -->|"the model, mid-task"| Q2{"is the byproduct bigger than the answer"}
  Q2 -->|"yes"| AG["sub-agent"]
  Q2 -->|"no"| Q3{"credentials, several clients, a broad surface, a vendor server, or a versioned contract"}
  Q3 -->|"yes"| MCP["MCP server"]
  Q3 -->|"no"| SK["skill"]
  class Q0 dim
  class Q1 dim
  class Q2 dim
  class Q3 dim
  class CON block
  class CMD warn
  class SK warn
  class AG pass
  class MCP pass
```

### 7.2 · One job, four rungs

Take the job from {{< xref "#s-1" >}}section 1{{< /xref >}}: check a branch against the charter. All four rungs can carry it. They carry it at four prices, and they fail four different ways.

{{< tablewrap caption="the same capability at every rung" tag="warn" tagtext="the failure column is the one to choose on" class="xwide" >}}
| As a | What it costs | What it buys | How it fails | Right when |
| --- | --- | --- | --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧command | nothing standing. The charter and the diff on invocation | a rehearsed prompt, run when a person decides | nobody types it before the pull request | the check is advisory and the author is the reader |
| ⟦row data-signal='warn'⟧⟦class='k'⟧skill | one line standing. The procedure plus the charter on trigger | the model checks without being asked | the charter is long, and now it is in your window on every conforming change too | the charter is short and the check is part of doing the work |
| ⟦row data-signal='pass'⟧⟦class='k'⟧sub-agent | one line standing. A task out, a violation list back | the charter and the whole diff read elsewhere. Eight lines come home | the report omits the line numbers you needed | the charter is long or the diff is wide. My default for this job |
| ⟦row data-signal='pass'⟧⟦class='k'⟧MCP server | a schema standing, on every turn, forever | the same verdict every time, and every client gets it | you have built a linter with extra steps | the rules are decidable. Then it is a gate, and the ladder changes |
{{< /tablewrap >}}

The last row is the useful one. When a capability at rung 3 turns out to be fully decidable, it has stopped being a capability. It is a check, and checks belong on the constraint chain where they can refuse things. Noticing that transition early saves you an MCP server and gets you a gate that actually blocks.

{{< takeaway label="Where placement stops being a mechanics question" >}}

These four questions settle the first placement. They do not tell you when to move a capability that is already running, and they do not price the standing line it holds. [Keeping Capabilities Honest](/keeping-capabilities-honest/) carries both. It gives the two prices in full, the signals that promote or demote a capability. It also gives the numbers that tell you whether the one you installed ever fires.

{{< /takeaway >}}

{{< part close="1" kicker="Part IV" title="Quality" >}}

A capability placed correctly still fails if nobody finds it, if it may touch the wrong things, or if what comes back is not usable. Five sections, and four of them are about one line of frontmatter and one paragraph about the return.

{{< /part >}}

## What a good one looks like, one rung at a time {#s-8}

### 8.1 · A good command

{{< standard >}}
Does <b>one job</b>, and its name is a verb doing it. `charter-check`, not `helpers`. | §1
Declares `argument-hint`, so the person typing it knows what it wants without opening the file. | §1
Brings its own evidence. The `!` injection collects the diff, the log or the failing test so the prompt arrives complete. | §1
Says what <b>not</b> to do. *Report, do not fix* is the difference between a review and a surprise commit. | §1
Narrows `allowed-tools` to the exact commands it injects, because it is running a shell for you. | §10
Turns off model invocation unless you want the description standing in every turn. | §1
Short. A page of policy in a command file is a skill wearing the wrong frontmatter. | §2
{{< /standard >}}

<b>The tell of a bad one:</b> it opens with a request for help and ends with the model asking which files you meant. A command that has to ask questions was a note, not a capability.

### 8.2 · A good skill

{{< standard >}}
Its description says <b>what, when, and when not</b>, in the words a caller would use rather than the words your code uses. | §9
Names the sibling it is not. The negative trigger is what resolves a collision, and the loser of a collision fails silently. | §9
The body is a <b>numbered procedure</b>, not an essay. Steps in order, with the refusals stated where they apply. | §2
Reference material lives in bundled files. A table in the body is paid for on every trigger, whether the job needed it or not. | §2
Bundles a script for anything decidable, and says *run it, do not reimplement it*. | §2
Does one job. If the name needs an *and*, it is two skills and the description will match neither cleanly. | §9
Scopes `allowed-tools` to its own scripts, so the grant is the narrow one rather than the session's. | §10
Ships six test requests: three that should fire it, three near misses that should not. | §9
{{< /standard >}}

<b>The tell of a bad one:</b> you cannot say in one sentence when it should fire. If you cannot, the model is inferring it from the same words you just failed to summarize.

### 8.3 · A good sub-agent

{{< standard >}}
States its <b>return shape</b> literally, including the fields the parent will need later. File and line, not *a summary of findings*. | §3
Declares `tools`. An omitted grant is the widest one, and the widest one is never what the file meant. | §10
Holds the <b>narrowest</b> grant that does the job. An auditor that cannot write is a different component from one that can. | §10
Says what it must not do: not fix, not push, not ask. It cannot ask, so the prompt has to have decided. | §3
Produces <b>one deliverable</b>. A sub-agent is not a conversation, and anything it discovers outside the deliverable is lost. | §3
Chooses its model and effort deliberately. Cheap and fast for mechanical fan-out, careful for the judgment that matters. | §3
Runs the checker rather than forming an opinion, wherever the question is decidable. | §2
Gets a worktree when several of them mutate files at once, and does not when they do not. | §3
{{< /standard >}}

<b>The tell of a bad one:</b> the parent asks a follow-up question every single time. The wall is in the wrong place, or the report shape was never designed.

### 8.4 · A good server, and a good reason to have one

{{< standard >}}
Declares <b>few tools</b>, shaped like the task rather than like the upstream endpoints. | §4
Returns the <b>answer</b>, not the payload the answer arrived in. The caller cannot refuse what you send. | §4
Writes each schema description as an interface, because from the outside it is the only part of the capability anyone can read. | §9
Is declared in the <b>narrowest scope</b> that needs it. Project scope charges the whole team on every turn. | §4
Keeps read tools separable from write tools, so a permission rule can grant one without the other. | §10
Exists for one of five reasons. Several clients, an interactive sign-in, a broad surface worth typing, a vendor implementation, or a contract other teams build against. | §5
{{< /standard >}}

<b>The tell of a bad one:</b> it wraps a CLI you already had. You are paying a schema on every turn for something `Bash` did for free, and you have lost the ability to trim the output.

{{< takeaway label="The property all four share" >}}

Every list above has a line about what comes back. A command says what not to do, and a skill says which file to read. A sub-agent states its report shape, and a server returns a field rather than a payload. Capability work is interface work, and the return half of the interface is the half that gets left to chance.

{{< /takeaway >}}

## The description is an interface, and you are writing it for a reader who has one line {#s-9}

Write the description in the words the work arrives in, not the words the implementation uses. A skill named after your internal abstraction, and described in its own vocabulary, matches a request nobody makes.

```code {caption="the same capability, described twice" tag="block" tagtext="the first one never fires" plain="1"}
⟦block⟧# never matches⟦/block⟧
⟦warn⟧description⟦/warn⟧: Helpers for working with the persistence layer.

⟦dim⟧# It says what the author built. A user says "add a column",
# "the migration failed", "can we drop this index". None of those
# words appear, so nothing matches.⟦/dim⟧

⟦pass⟧# matches⟦/pass⟧
⟦warn⟧description⟦/warn⟧: Write, review or roll back a database migration in this
  repository. Use when the user mentions a migration, a schema change,
  adding or dropping a column, an index, or a backfill. Not for query
  performance work, which belongs to the query-tuning skill.

```

### 9.1 · Three parts, and the third one is the one people leave off

{{< sequence >}}
none | what it does | One clause, active voice, the verbs the job actually involves. `Write, review or roll back` rather than `handles`.
warn | when to use it | The trigger surface. Concrete nouns and verbs a person would type. This is the part that does the matching, and it is worth more words than the first part.
block | when not to | The negative trigger, naming the sibling that owns the neighboring job. This is what resolves a collision, and it is the part almost nobody writes.
{{< /sequence >}}

### 9.2 · The sibling test

Take every pair of capabilities in scope and say the sentence that tells them apart. If you cannot say it in one sentence, the model cannot infer it from two descriptions. You then have two fine choices: merge them, or add the negative trigger to each. Leaving the overlap is the option that is not fine. The loser of a collision fails silently, and you will conclude the skill does not work.

{{< tablewrap caption="collisions, and the shape of the repair" tag="warn" tagtext="the general capability wins by default" class="wide" >}}
| The collision | What happens | Repair |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧a general skill and a specific one | the general one wins, and the specific rules never apply | narrow the general description, and name the specific one in it |
| ⟦row data-signal='block'⟧⟦class='k'⟧two skills with the same nouns | selection becomes a coin flip you cannot see | merge, or split along the verbs instead of the nouns |
| ⟦row data-signal='warn'⟧⟦class='k'⟧a skill and a sub-agent for one job | either could fire, and they cost very different amounts | keep the sub-agent for the reading, and let the skill call it |
| ⟦row data-signal='warn'⟧⟦class='k'⟧an MCP tool and a bundled script | the tool wins, because a schema is more visible than a step in a file | pick one. Two implementations of one job is a maintenance bug as well |
{{< /tablewrap >}}

### 9.3 · Test the description, because it is the part that runs most often

A description is testable and almost nobody tests it. Write down three requests that should fire the capability and three near misses that should not. Start a fresh session for each and see what happens. Six runs tell you more about whether a skill works than reading its body ever will.

This is the smallest useful eval on the capability side, and it has the property [The Eval Loop](/eval-loop/) asks for. A golden set. A distribution rather than one green run. A number that moves when you edit the description. Keep the six cases in the skill directory, because they are the only regression test a trigger can have.

{{< takeaway label="Naming, briefly" >}}

Name a capability for the job, in the caller's language, with a verb in it where a verb fits. `migration-writer`, `charter-auditor`, `incident-lookup`. Never `utils`, `helper`, `manager` or the name of your internal module. The name is read as part of the trigger, so a name that says nothing wastes the cheapest tokens you have.

{{< /takeaway >}}

## The grant is where the two ladders touch, and an omitted grant is the widest one {#s-10}

A sub-agent told not to write files is a sub-agent that may write files. A sub-agent granted `Read, Grep, Glob` cannot write one. The difference is the difference between prose and a mechanism, and it costs one line of frontmatter. That is why [Constraint Engineering](/constraint-engineering/) puts the tool grant on the constraint chain rather than in the settings.

{{< tablewrap caption="where each rung declares its grant" tag="pass" tagtext="all four have a place for it" class="xwide" >}}
| Rung | Declared as | If you omit it | Worth narrowing when |
| --- | --- | --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧command | `allowed-tools` in frontmatter | the session's own permissions apply | the command injects shell output. Then narrow to the exact commands |
| ⟦row data-signal='warn'⟧⟦class='k'⟧skill | `allowed-tools` in frontmatter | the session's own permissions apply | the skill bundles scripts. Grant those scripts and nothing else |
| ⟦row data-signal='block'⟧⟦class='k'⟧sub-agent | `tools` in frontmatter | it inherits, which is almost never what you meant | always. A reviewer that cannot write is a different component |
| ⟦row data-signal='pass'⟧⟦class='k'⟧MCP server | permission rules per tool, and the scope you declared it in | every declared tool is callable | the server has write or destructive tools beside its read ones |
{{< /tablewrap >}}

### 10.1 · Composition, and the one thing that does not cross

Capabilities call capabilities. A command can name a skill. A skill can tell the model to dispatch a sub-agent. A sub-agent can hold MCP tools and load skills of its own. What does not cross is knowledge of what happened: the parent gets the report and nothing else. That is the property you bought, and it is also the one that bites.

```mermaid {caption="a capability graph, with the grants marked" tag="block" tagtext="brick edges are the ones to declare rather than inherit" plain="1"}
flowchart TD
  H["a human types a command"] --> C["command · a rehearsed prompt"]
  C --> M["the parent turn"]
  M -->|"description matched"| S["skill · procedure plus references"]
  S --> SC["a bundled script · deterministic, no standing cost"]
  M -->|"dispatch, with a declared grant"| A["sub-agent · its own window"]
  A --> T["MCP tools, if granted"]
  A -->|"a report in the stated shape"| M
  T -->|"untrusted content"| A
  class H dim
  class C warn
  class M dim
  class S warn
  class SC pass
  class A pass
  class T block
```

Two rules keep that graph from turning into a maze. First, a capability may compose downward and never sideways. A skill dispatching a sub-agent is fine, and two skills that call each other are one skill with a naming problem. Second, the grant travels with the callee, not with the call. If a sub-agent needs a write tool for one task and not another, that is two sub-agents, and the second one is the safe default.

{{< callout label="The grant leak" >}}

A sub-agent file with no `tools` line is the most common real defect on this page. It reads as tidy and it means *everything the parent had*. The auditor can write. The researcher can push. Nothing goes wrong until the day something does, and the transcript then shows a component doing exactly what you never granted it and never forbade.

{{< /callout >}}

## Every capability primitive, and the neighbors that get mistaken for one {#s-11}

{{< tablewrap caption="the catalog, by rung then family" tag="block" tagtext="read the standing column down" class="xwide" >}}
| Primitive | Rung | Invoked by | Lives in | Standing cost | Boundary |
| --- | --- | --- | --- | --- | --- |
| ⟦row class='group'⟧⟦colspan='6'⟧the four rungs | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦row data-signal='warn'⟧⟦class='k'⟧command | 0 | a human, by name | `.claude/commands/` | a line, or none | none |
| ⟦row data-signal='warn'⟧⟦class='k'⟧namespaced command | 0 | a human, by path | `.claude/commands/<group>/` | a line, or none | none |
| ⟦row data-signal='warn'⟧⟦class='k'⟧MCP prompt | 0 | a human, by name | the server | a line | none. Someone else's rung 0 |
| ⟦row data-signal='warn'⟧⟦class='k'⟧skill · project | 1 | the model, or a human | `.claude/skills/` | a line | convention |
| ⟦row data-signal='warn'⟧⟦class='k'⟧skill · personal | 1 | the model, or a human | `~/.claude/skills/` | a line, in every project | convention |
| ⟦class='k'⟧bundled reference | 1 | the model, when the body says to | a skill directory | none | none. It is a file |
| ⟦row data-signal='pass'⟧⟦class='k'⟧bundled script | 1 | the model, by running it | a skill directory | none | process, for free |
| ⟦row data-signal='pass'⟧⟦class='k'⟧sub-agent | 2 | the parent turn | `.claude/agents/` | a line | context |
| ⟦row data-signal='pass'⟧⟦class='k'⟧MCP tool | 3 | the model, by schema | the server | a full schema, every turn | process |
| ⟦row data-signal='pass'⟧⟦class='k'⟧MCP resource | 3 | a human or the model, by reference | the server | none per item | process |
| ⟦row data-signal='pass'⟧⟦class='k'⟧server instructions | 3 | nobody. It arrives | the server | whatever the author wrote | none, and that is the problem |
| ⟦row class='group'⟧⟦colspan='6'⟧packaging · not capability, but it decides who has one | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧plugin | — | enabled per project | a marketplace or a repository | the sum of what it ships | — |
| ⟦class='k'⟧project scope | — | everyone with the checkout | `.claude/`, `.mcp.json` | charged to the whole team | — |
| ⟦class='k'⟧user scope | — | you, everywhere | `~/.claude/` | charged in every project | — |
| ⟦row class='group'⟧⟦colspan='6'⟧adjacent · reaches for the same file and belongs to another family | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧hook | — | an event | settings | none in the window | constraint. {{< xref "/constraint-engineering/" >}}See the other page{{< /xref >}} |
| ⟦class='k'⟧permission rule | — | a tool call | settings | none in the window | constraint, and the cheapest one |
| ⟦class='k'⟧memory · `CLAUDE.md` | — | nobody. It is always there | the repository, or the account | the whole file, every turn | state. It needs an expiry |
| ⟦class='k'⟧output style | — | a session setting | settings | small | setting |
| ⟦class='k'⟧model and effort | — | a session or a callee | settings, or frontmatter | none | setting |
| ⟦class='k'⟧scheduled and background work | — | a clock, or a parent job | the factory | none in this window | factory. {{< xref "/factory/" >}}See The Factory{{< /xref >}} |
{{< /tablewrap >}}

Two rows in the adjacent group deserve their reputation for causing trouble. Server instructions are prose you did not write, standing in your window, indistinguishable from your charter. A memory file is state with no layer, no scope and no expiry, and it governs work it has never seen. Both are the cheapest ways to end up with a rule nobody agreed to.

## Twelve anti-patterns, and every one is a symptom of a missing attribute {#s-12}

{{< tablewrap caption="twelve anti-patterns" tag="block" tagtext="the symptom column is the diagnosis" class="xwide" >}}
| Name | What it looks like | Symptom of | Repair |
| --- | --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧the unread skill | installed, described in the author's vocabulary, never fires on its own | no trigger design | rewrite the description in the caller's words. Then test it six times |
| ⟦row data-signal='block'⟧⟦class='k'⟧the kitchen sink | one skill for six unrelated jobs, so it matches everything and helps with nothing | no trigger design | split along the verbs. One job, one description |
| ⟦row data-signal='block'⟧⟦class='k'⟧the twin | two capabilities whose descriptions overlap. The general one always wins | no trigger design | negative triggers in both, or merge them |
| ⟦row data-signal='block'⟧⟦class='k'⟧the rule in a skill's clothing | a skill that only says *always do X*, and gets ignored on the turns that matter | wrong ladder | put the rule on the constraint chain. Keep the knowledge in the skill |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the context bomb | a skill body that loads a reference manual on trigger | wrong rung for the weight | procedure in the body, tables in bundled files |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the standing tax | a server enabled in every project for a tool used monthly | no cost accounting | narrow the scope, or defer the schemas |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the API mirror | thirty tools shaped like upstream endpoints, so the model must assemble the task itself | no return design | five task-shaped tools. Let the server do the assembling |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the chatty return | a tool that answers a question with the payload the answer arrived in | no return design | return the field. The caller cannot refuse what you send |
| ⟦row data-signal='block'⟧⟦class='k'⟧the blind parent | a sub-agent report that omits what the parent needed, so the parent reads it all again | no return design | state the return shape in the agent file, fields included |
| ⟦row data-signal='block'⟧⟦class='k'⟧the grant leak | a sub-agent file with no tools line, holding everything the parent held | no grant design | declare the grant. A reviewer that cannot write is a different component |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the server that should be a script | one stdio server, one tool, your language, no credentials, no other client | rung inflation | a bundled script. No standing cost, same determinism |
| ⟦row data-signal='block'⟧⟦class='k'⟧the undeletable capability | nobody knows whether it fires, so nobody dares remove it. The catalog only grows | no evidence | count invocations, then hold a deletion day |
{{< /tablewrap >}}

Count the symptom column and the distribution is the point. Four are trigger failures, three are return failures, and only two are about the mechanism at all. Capability work is mostly interface work, done in one line of frontmatter and one paragraph about what comes back.

{{< takeaway label="Where this page stops" >}}

Everything above is what a capability is and how to write a good one. None of it tells you what the set of them costs you next quarter, or whether the ones you wrote still fire. Nor does it tell you how to get a repeatable answer without buying a rung to hold it. [Keeping Capabilities Honest](/keeping-capabilities-honest/) is that other half. It gives two prices, five kinds of rot, determinism bought at the cheap end, and the four numbers that make a silent failure audible.

{{< /takeaway >}}
