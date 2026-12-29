---
title: Building a Harness with pi
seo_title: Building a Harness with pi · Harness Engineering · Ian Johnson
description: A coding agent with the coding removed. Strip the builtin tools, replace the system prompt, register domain tools, and serve it at a URL. A worked non-coding harness built on pi's extension surfaces. By Ian Johnson.
social_title: Building a Harness with pi
social_description: A coding agent with the coding removed. Six extension surfaces turn a terminal coding agent into a read-only SQL analytics service for people who do not write SQL.
twitter_description: A coding agent with the coding removed. Six extension surfaces, one Docker belt, one URL.
og_type: article
author: Ian Johnson
voice_register: informational
voice_english: ste
fonts: mono
styles:
- letterpress/core.css
- letterpress/links.css
layout: letterpress
eyebrow:
- Harness Engineering
- Building a harness with pi
- A coding agent with the coding removed
headline: The harness was already there. Take the *coding* out.
standfirst: 'A terminal coding agent is a loop, a tool registry, a context assembler, a permission layer, and a renderer. Only one of those has anything to do with code. Strip the builtin tools. Replace the system prompt. Register tools for a different domain. Then you have a harness for something else entirely. This page carries that move to a URL: a read-only SQL analytics service for people who cannot write SQL. Built on pi''s extension surfaces, with no fork and no from-scratch agent loop.'
provenance:
- companion repo · [`github.com/tacoda/pi-harness-sql-analytics`](https://github.com/tacoda/pi-harness-sql-analytics)
- substrate · [pi](https://www.npmjs.com/package/@earendil-works/pi-coding-agent) · six extension surfaces, zero forks · `ANTHROPIC_API_KEY`
- the harness · plain-English question in, one sentence and a number out, every query audited
- the belts · Docker (read-only rootfs, dropped caps) · `--no-builtin-tools` · read-only SQLite · SELECT-only guard
- substitutions · SQLite = your read replica · `analytics.example.com` = wherever you put it
signals:
- swatch: warn
  term: Instruction
  desc: 'What the model reads: the replacement system prompt, the skill, the prompt template.'
- swatch: block
  term: Refused
  desc: 'What the harness will not do: dropped builtin tools, the SELECT guard, the container''s dropped capabilities.'
- swatch: pass
  term: Recorded
  desc: 'What survives the session: the audit log and the findings file, both outside the container''s control.'
toc_label: Building the harness
sections:
- id: rung-0
  num: '0'
  meter:
  - 0
  - 0
  - 0
  - 0
  - 0
  meter_label: The premise
  aria_label: The premise
  title: The premise
  heading: What is actually coding-specific about a coding agent?
  thesis: Almost nothing. The coding is a thin layer of tools and a system prompt. The machinery underneath does not care what domain it serves.
  chips: []
- id: rung-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: Strip & replace
  aria_label: Step 1 of 5
  title: Strip & replace
  heading: Remove the coding, then say what the job is instead
  thesis: One flag deletes the coding half. One file supplies the replacement. These two moves are the entire conversion, and everything after them is refinement.
  chips:
  - kind: gate
    label: flag
    text: --no-builtin-tools
  - kind: rule
    label: strategy A
    text: .pi/SYSTEM.md
  - kind: rule
    label: context
    text: AGENTS.md
- id: rung-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: Domain tools
  aria_label: Step 2 of 5
  title: Domain tools
  heading: Four verbs, and nothing else
  thesis: With the builtins gone, the tool registry *is* the harness's capability surface. Four tools is the whole vocabulary, and each one is narrow on purpose.
  chips:
  - kind: agent
    label: strategy E
    text: .pi/extensions/sql-analytics.ts
  - kind: cmd
    label: command
    text: /ask
- id: rung-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: The guard
  aria_label: Step 3 of 5
  title: The guard
  heading: Three belts, because network egress is not optional
  thesis: 'You can air-gap a file-only harness with `--network none`. This harness cannot: the model API is on the network. So the containment lives at the data layer, in three belts, arranged so no single mistake exposes a write.'
  chips:
  - kind: gate
    label: strategy D
    text: tool gate
  - kind: gate
    label: belt 1
    text: 'readOnly: true'
  - kind: gate
    label: belt 2
    text: checkReadOnly()
  - kind: gate
    label: belt 3
    text: schema whitelist
- id: rung-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: Teach the loop
  aria_label: Step 4 of 5
  title: Teach the loop
  heading: A skill for the method, a template for the kickoff
  thesis: Tools give the agent verbs. They do not give it a method. The answer loop is a skill the model loads when the question arrives. And `/ask` is the one-line entry point a non-engineer actually types.
  chips:
  - kind: skill
    label: strategy C
    text: skills/analytics-playbook/SKILL.md
  - kind: cmd
    label: strategy B
    text: prompts/ask.md
- id: rung-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Containerize
  aria_label: Step 5 of 5
  title: Containerize
  heading: One command, and an outer belt
  thesis: A harness a colleague cannot start is a demo. The launcher collapses build, seed, and run into one command. The container is the outer belt, outside everything the extension does.
  chips:
  - kind: cmd
    label: strategy F
    text: bin/pi-sql
  - kind: gate
    label: outer belt
    text: docker/
- id: front-door
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Front door
  aria_label: The front door
  title: Front door
  heading: Put a URL in front of it
  thesis: The user is not an engineer, so a terminal on their machine was never the delivery mechanism. Two adapters over the same harness process, behind TLS and basic auth.
  chips:
  - kind: config
    label: deploy
    text: compose.yml
  - kind: config
    label: ws
    text: ttyd
  - kind: config
    label: rest
    text: shell2http
  - kind: gate
    label: edge
    text: nginx · TLS · basic auth
footer:
- '**Building a Harness with pi**, a coding agent with the coding removed. **Ian Johnson**, *Harness Engineering*.'
- Companion repo · [`github.com/tacoda/pi-harness-sql-analytics`](https://github.com/tacoda/pi-harness-sql-analytics)
- Related · [Building a harness with iii](/iii-harness/) · [Promotion to the harness](/harness/) · [Five guardrails](/guardrails/)
- 'Colour encodes the surface: <span style="color:var(--gold-ink)">instruction</span> · <span style="color:var(--brick)">refused</span> · <span style="color:var(--forest)">recorded</span>.'
---

## What is actually coding-specific about a coding agent? {#rung-0}

{{< tablewrap caption="a terminal coding agent, part by part" >}}
| Part | Coding-specific? | What it actually is |
| --- | --- | --- |
| The agent loop | No | Sample, call tools, feed results back, repeat until done |
| Context assembly | No | System prompt, project files, skills, history, compaction |
| Permission layer | No | Which tools may run, and what has to be confirmed |
| Session and renderer | No | A terminal UI, a transcript, a resumable tree |
| ⟦row class='flag'⟧Builtin tools | **Yes** | read, write, edit, bash, glob, grep |
| ⟦row class='flag'⟧System prompt | **Yes** | "You are a coding agent working in a repository" |
{{< /tablewrap >}}

Two rows are domain-specific and the rest is general infrastructure that took real work to build. Writing an agent loop is a solved problem. The open question is whether you need a second one at all. If a coding agent exposes its extension surfaces, remove the two coding-specific parts and supply your own. That subtraction is the fastest path to a non-coding harness.

### The harness this builds

The user is a support lead, an ops person, or a PM. They have a question in plain English, *"how many accounts churned in June?"*, and no SQL. The harness inspects the schema and writes one guarded read-only `SELECT`. It runs the query against a replica, sanity-checks the result, and answers in a sentence with the number in it. The extension appends every question and every query that ran to an audit log.

```code {caption="the whole user experience" tag="pass" tagtext="no SQL involved"}
$ ./bin/pi-sql -- "how many accounts churned in June 2026?"

⟦dim⟧→ list_tables()          accounts, subscriptions, plans, events⟦/dim⟧
⟦dim⟧→ describe_table(events)  id, account_id, kind, occurred_at⟦/dim⟧
⟦dim⟧→ run_query(SELECT COUNT(DISTINCT account_id) FROM events⟦/dim⟧
⟦dim⟧             WHERE kind='churn' AND occurred_at >= '2026-06-01' …)⟦/dim⟧

⟦pass⟧142 accounts churned in June 2026.⟦/pass⟧
```

{{< callout label="Why this shape matters" >}}

Every organization has a queue of "could an AI just answer this" questions that are not coding questions: analytics, triage, log spelunking, document lookup. The instinct is to build a bespoke agent for each. A coding agent you have already paid for, adopted, and learned to operate is usually the better substrate. The work there is subtraction rather than construction.

{{< /callout >}}

## Remove the coding, then say what the job is instead {#rung-1}

`--no-builtin-tools` drops `read`, `write`, `edit`, and `bash` at the pi layer. That flag is not cosmetic. It leaves the agent no general-purpose way to touch the filesystem or shell out. So the only verbs it has are the ones you register. An agent whose entire vocabulary is four domain tools cannot wander, because there is nowhere to wander to.

The replacement system prompt lives in `.pi/SYSTEM.md`, and pi loads it from the project. The launcher therefore passes no system-prompt flag:

```code {caption="bin/pi-sql" tag="warn" tagtext="the prompt comes from the repo"}
⟦dim⟧# No --system-prompt here: pi loads the replacement prompt from⟦/dim⟧
⟦dim⟧# .pi/SYSTEM.md on the mounted repo (strategy A).⟦/dim⟧
```

That comment records a design decision. The prompt is a file in the project, not a flag in a launcher. So you can review it, diff it, and version it with the tools it describes. A system prompt passed as a command-line argument is a system prompt nobody reviews.

{{< takeaway label="The general move" >}}

Subtract the domain, then declare the new one. If your substrate has no equivalent of `--no-builtin-tools`, treat that absence as a warning. A harness you cannot narrow is a harness whose blast radius you do not control.

{{< /takeaway >}}

## Four verbs, and nothing else {#rung-2}

{{< sequence >}}
none | list_tables | Tables plus row counts. The agent has no `ls`, so this tool is how it finds out what exists at all.
none | describe_table | Columns and types for one table, and only for a name that appears in the live schema. Introspection without a path to arbitrary interpolation.
block | run_query | A single `SELECT`, capped in rows and bytes, audited on every call. The one tool with real power, and therefore the one with the guard on it (rung 3).
pass | save_finding | Append a record to `sql-output/findings.jsonl`. The only write in the whole harness, and it goes to a mounted output directory, not anywhere the data lives.
{{< /sequence >}}

Registration is ordinary, and the plainness is the point. `pi.registerTool` five times and `pi.registerCommand("ask", …)` once, in a single TypeScript file. There is no agent loop in that file, no retry logic, no context management, no renderer. All of it comes from pi.

{{< callout label="The design test for a tool set" >}}

Ask what the agent could do that you have not thought about. With four narrow tools the answer is short, and you can enumerate it. With `bash` in the registry the answer is "anything the container can do", and isolation becomes your only defense. Narrow tools are cheaper than sandboxes and easier to reason about.

{{< /callout >}}

## Three belts, because network egress is not optional {#rung-3}

{{< sequence >}}
block | Belt 1 | **The connection.** `node:sqlite` opened with `readOnly: true`. SQLite rejects every write at the engine level, so this belt holds even if the other two have a bug.
block | Belt 2 | **The statement guard.** A single `SELECT` or `WITH` only. Defense in depth: it gives the model a clean reason string instead of a raw SQLite error it cannot interpret.
block | Belt 3 | **The whitelist.** The extension checks table names against the live schema before it interpolates them. Schema introspection therefore cannot become a string-building primitive.
{{< /sequence >}}

The scrubbing is the part of the guard that matters, and it runs before the keyword checks.

```code {caption=".pi/extensions/sql-analytics.ts" tag="block" tagtext="defense in depth"}
function scrub(sql: string): string {
	⟦dim⟧// Neutralize comments and string/identifier literals so keywords or⟦/dim⟧
	⟦dim⟧// semicolons *inside* them don't trip the checks below.⟦/dim⟧
	return sql
		.replace(/--[^\n]*/g, " ")
		.replace(/\/\*[\s\S]*?\*\//g, " ")
		.replace(/'(?:''|[^'])*'/g, "''")
		.replace(/"(?:""|[^"])*"/g, '""');
}

function checkReadOnly(sql: string): { ok: boolean; reason?: string } {
	const raw = sql.trim().replace(/;+\s*$/, "");   ⟦dim⟧// allow one trailing ';'⟦/dim⟧
	if (!raw) return { ok: false, reason: "empty query" };
	const scrubbed = scrub(raw);
	if (scrubbed.includes(";"))
		return { ok: false, ⟦block⟧reason: "multiple statements are not allowed"⟦/block⟧ };
	const head = scrubbed.replace(/^[\s(]+/, "").toUpperCase();
	if (!/^(SELECT|WITH)\b/.test(head))
		return { ok: false, ⟦block⟧reason: "only SELECT / WITH queries are allowed"⟦/block⟧ };
	if (FORBIDDEN.test(scrubbed.toUpperCase()))
		return { ok: false, ⟦block⟧reason: "query contains a forbidden keyword"⟦/block⟧ };
	return { ok: true };
}
```

Without `scrub`, belt 2 rejects a legitimate query that contains the word "update" inside a string literal. It also reads a semicolon inside a literal as statement stacking. A guard that produces false refusals on valid work is a guard the operator eventually removes. The scrubbing is therefore what keeps the belt in place.

### The guard has a runnable spec

The repo duplicates the rules as plain JavaScript in `docker/sql-guard.test.mjs`. The source carries a comment saying so, and saying that changing one means changing the other. That duplication is a deliberate trade: the spec runs in the container. A security rule with a runnable spec beats a rule with a single definition and no test.

{{< takeaway label="Match the belt to the threat" >}}

The reflex answer for agent isolation is the network sandbox. It does not apply here, because the harness must reach the model API. So name the belts, and know which one is load-bearing: the read-only connection, not the container. That knowledge is the difference between security and the feeling of it.

{{< /takeaway >}}

## A skill for the method, a template for the kickoff {#rung-4}

Skills load on demand, so the method costs nothing on turns that do not need it. The description is the trigger, and it names a set of conditions rather than a topic:

```code {caption=".pi/skills/analytics-playbook/SKILL.md" tag="warn" tagtext="loaded on demand"}
name: analytics-playbook
description: Plain-English-to-SQL answer loop (understand the question →
  inspect schema with list_tables/describe_table → write one guarded SELECT →
  run_query capped → sanity-check → answer in one sentence and save_finding).
  ⟦warn⟧Load when the user asks a data/business question, asks for a⟦/warn⟧
  ⟦warn⟧count/total/breakdown, or invokes `/ask`.⟦/warn⟧
```

The description spells the loop out as an arrow chain, so the model has the method before the body. Its load condition also names three concrete triggers instead of "load when relevant". That vaguer instruction produces skills that never load or always do.

### Where the method lives, and why not in the system prompt

{{< sequence >}}
warn | System prompt | Who the agent is and what it must never do. Always resident, so it stays short.
warn | Skill | How to do the job, in detail, including the sanity-check step. Loaded only when a data question arrives.
warn | Prompt template | `/ask`. The user-facing surface. It exists so a non-engineer has one thing to type and does not have to phrase a good agent prompt.
{{< /sequence >}}

{{< callout label="The step people leave out" >}}

The playbook's loop includes *sanity-check* before *answer*. A query that runs is not a query that answers the question asked. This harness does not fail by crashing. It fails by returning a confident sentence with the wrong number in it. That step is cheap, and it is what stands between a fluent answer and a wrong one.

{{< /callout >}}

## One command, and an outer belt {#rung-5}

```code {caption="bin/pi-sql · the container flags" tag="block" tagtext="outer belt"}
docker_args=(
	run --rm -i
	⟦block⟧--read-only⟦/block⟧                       ⟦dim⟧# rootfs is immutable⟦/dim⟧
	--tmpfs /tmp:rw,size=64m           ⟦dim⟧# the only scratch space⟦/dim⟧
	⟦block⟧--cap-drop ALL⟦/block⟧
	⟦block⟧--security-opt no-new-privileges⟦/block⟧
	-v "$here":/work
	⟦block⟧-v "$db_path":/data/analytics.db:ro⟦/block⟧   ⟦dim⟧# the one host artifact, read-only⟦/dim⟧
	-e ANTHROPIC_API_KEY
	⟦dim⟧…runs as a non-root user⟦/dim⟧
)
```

The mount list carries the weight here. Exactly one host artifact reaches the harness: a database file, mounted read-only. Not a home directory, not a source tree, not an SSH agent socket. Most of what makes a container safe is what you decline to mount into it.

### Ergonomics that decide whether it gets used

- **Builds on first run.** No separate build step to forget.
- **Seeds the sample database on first run**, as the host user. You own the file, so you can mount it read-only.
- **Allocates a TTY only when stdout is one**, so the same launcher works interactively and in CI.
- **Takes a different database as an argument**, so a real replica is a path, not a rebuild.

{{< takeaway label="The launcher is part of the harness" >}}

Every one of those bullets keeps someone from running the harness unguarded on a laptop, "just this once". Convenience is a security property when the alternative to your safe path is a fast unsafe one.

{{< /takeaway >}}

## Put a URL in front of it {#front-door}

{{< sequence >}}
none | WebSocket | A live terminal in the browser. For the person who wants to ask follow-up questions and watch the agent work. `ttyd` in front of the same launcher.
none | REST | One question in, a text answer out, no session. For scripts, dashboards, and the Slack bot somebody will inevitably build. `shell2http` in front of the one-shot mode.
block | Edge | nginx terminates TLS, enforces basic auth, and routes both paths. The harness itself does not know that authentication exists, which is the correct division.
{{< /sequence >}}

Rung 5 built the one-shot mode for CI. That mode is what makes the REST adapter a configuration file rather than a service rewrite. Nobody planned that reuse: it happens when you write the launcher to work when stdout is not a terminal.

### The six surfaces, end to end

{{< tablewrap caption="every piece, and the pi surface it uses" >}}
| Piece | pi strategy | File |
| --- | --- | --- |
| Replacement system prompt | A · repo context | `.pi/SYSTEM.md`, `AGENTS.md` |
| Kickoff command | B · prompt template | `.pi/prompts/ask.md` |
| The answer loop | C · skill | `.pi/skills/analytics-playbook/SKILL.md` |
| SELECT guard and audit log | D · tool gate | `.pi/extensions/sql-analytics.ts` |
| Domain tools and `/ask` | E · custom tools/commands | `.pi/extensions/sql-analytics.ts` |
| Single-command launch | F · launch profile | `bin/pi-sql` |
| Isolation | outside pi | `docker/` |
| Service front door | outside pi | `deploy/` |
{{< /tablewrap >}}

### Where this sits

{{< sequence >}}
warn | Guardrails | [Five guardrails](/guardrails/) constrains a stock coding agent doing coding work. Same substrate, unchanged job.
block | This page | Same class of substrate, *different job*. These surfaces change what the agent is for, rather than fencing in what it already does.
pass | Neighbours | [Promotion to the harness](/harness/) builds an agent loop from parts instead of inheriting one. [Building a harness with iii](/iii-harness/) is the other direction again: many small durable nodes rather than one reshaped agent.
{{< /sequence >}}

{{< takeaway label="The one-sentence version" >}}

A coding agent with a system prompt, a tool registry, a way to drop the builtins, and a launch profile is already a general harness. The coding is only a costume, so take it off before you write a new one.

{{< /takeaway >}}
