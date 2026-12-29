---
title: Tools of the Trade
seo_title: Tools of the Trade · Harness Engineering · Ian Johnson
description: Twelve levers for where a fix belongs, and twenty-three tools for reliable results from coding agents. Each tool says when to use it, what to expect, and how to verify it worked. By Ian Johnson.
social_title: Tools of the Trade
social_description: 'Twelve levers and twenty-three tools for reliable results from coding agents: when to use each, what to expect, and how to verify it.'
twitter_description: 'Twelve levers and twenty-three tools for reliable results from coding agents: when to use each, what to expect, and how to verify it.'
og_type: article
author: Ian Johnson
voice_register: informational
voice_first_person: 'exempt: index page; every judgment call lives on the linked page it summarizes'
fonts: mono
styles:
- letterpress/core-parts.css
- letterpress/parts-links.css
- letterpress/parts-extra.css
- letterpress/tools-extra.css
layout: letterpress
eyebrow:
- Harness Engineering
- Tools of the Trade
- field guide
headline: The tools of the trade for *reliable coding agents*
standfirst: 'Your coding agent won''t give the same answer twice, and it doesn''t have to. What you want is answers that land inside a band you can read, debug, and ship. This page is the kit: twelve levers that tell you where a fix belongs, and twenty-three tools to make it. Each tool says when to reach for it, what to expect, and how to check it worked. Most changes will measure as no change at all, and that''s still worth knowing.'
provenance:
- who it's for · engineers shipping code a coding agent wrote
- what it's about · working with coding agents in your repo, not building agents of your own
- sources · the linked pages, [*Harness Engineering*](https://leanpub.com/harness-engineering), and [*The Last Check*](https://leanpub.com/the-last-check)
- the honest limit · every number here comes from one team or one experiment. Yours will differ
signals:
- swatch: dim
  term: When
  desc: What the agent is doing that tells you to reach for this.
- swatch: warn
  term: Expect
  desc: What changes in the agent's results, and what doesn't.
- swatch: pass
  term: Verify
  desc: The number or test that shows it worked.
toc_label: Sections
sections:
- id: s-0
  num: '0'
  meter:
  - 0
  - 0
  - 0
  - 0
  - 0
  meter_label: The band
  aria_label: The premise
  title: Reliability is a band
  heading: Reliability is a band
  thesis: Reliable doesn't mean identical. It means every answer is one you can work with.
  chips: []
  part_before: start here
- id: s-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: Decide
  aria_label: Decide
  title: The twelve levers
  heading: The twelve levers
  thesis: Each lever narrows the input, the output, or the recovery. Most bad fixes are a good fix pulled at the wrong lever, so run down the list and stop at the first one that fits.
  chips: []
- id: s-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: Input
  aria_label: Input
  title: Narrow the input
  heading: Narrow the input
  thesis: Everything the agent knows before it acts. What you tell it matters, and the code it copies matters more.
  chips: []
  part_before: the tools
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: Output
  aria_label: Output
  title: Narrow the output
  heading: Narrow the output
  thesis: What the agent is allowed to produce. A check that only reports gets ignored at 3 a.m., so the ones that matter refuse.
  chips: []
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: Recovery
  aria_label: Recovery
  title: Narrow the recovery
  heading: Narrow the recovery
  thesis: The agent will fail sometimes. These tools decide what a failure costs you, and whether you learn anything from it.
  chips: []
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Human
  aria_label: Human
  title: The human check
  heading: The human check
  thesis: A person still catches the mistakes no rule covers yet. Each catch becomes the next rule.
  chips: []
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Loop
  aria_label: Keep it going
  title: Keep it going
  heading: Keep it going
  thesis: When something gets caught twice, make sure it can't happen a third time.
  chips: []
  part_before: after
footer:
- '**Tools of the Trade**, a field guide. **Ian Johnson**, *Harness Engineering*.'
- The map · [Whose Gate Is It](/whose-gate-is-it/) · [Constraint Engineering](/constraint-engineering/) · [The Journey of a Rule](/journey-of-a-rule/) · [Where a Check Lives](/where-a-check-lives/)
- The talk · [Reliable and Governable AI](/harness-reliable-governable/)
- The books · [*Harness Engineering*](https://leanpub.com/harness-engineering) · [*The Last Check*](https://leanpub.com/the-last-check)
---

## Reliability is a band {#s-0}

[*Harness Engineering*](https://leanpub.com/harness-engineering) puts it as "variance that stays inside a band you can read, debug, and ship." Each of those words points at one thing you can narrow. A lever is anything that narrows one of them:

{{< sequence >}}
none | Read | <b>The input.</b> What the agent knows before it acts. Tools 1–7.
warn | Debug | <b>The output.</b> What it's allowed to produce. Tools 8–14.
block | Ship | <b>The recovery.</b> What happens when it fails anyway. Tools 15–20.
pass | All three | <b>The human check.</b> What no script or judge can see. Tools 21–23.
{{< /sequence >}}

To see whether the band got narrower, run the same tasks with and without your change, 30 times or more each, and compare how often they fail. [The Eval Loop](/eval-loop/) shows you how.

## The twelve levers {#s-1}

{{< toolgroup "tools levers" >}}
{{< tool id="l-1" n="L1" title="The code teaches the mistake" narrows="input | narrows input" more="Tools · [04 the legible codebase](#t-4)" >}}
how | Do | Fix the code before you write a rule. The agent copies the code around it before it reads your prose.
ex | Example | Rename `process_line_items` to `amount_owed_cents`, and the next reader looking for what a customer owes finds it instead of writing a second one.
{{< /tool >}}
{{< tool id="l-2" n="L2" title="Nobody wrote it down" narrows="input | narrows input" more="Tools · [01 the intent contract](#t-1) · [02 the charter](#t-2) · [03 context and memory](#t-3)" >}}
how | Do | Write it once, where the agent will read it. A single task gets a contract. Every task gets a charter rule.
ex | Example | If the agent asks the same question four times in three months, you're missing a rule. Write the answer down and the question stops.
{{< /tool >}}
{{< tool id="l-3" n="L3" title="The rule has ⟦q⟧then⟦q⟧ in it" narrows="input | narrows input" more="Tools · [07 skills and commands](#t-7)" >}}
how | Do | That's a sequence, not a rule. Turn it into a command or a skill that walks the steps.
ex | Example | The book's `/verify` skill walks eight checkpoints and exits 0, 1, or 2, so every run checks the same things in the same order.
{{< /tool >}}
{{< tool id="l-4" n="L4" title="Code can decide it" narrows="output | narrows output" more="Tools · [10 hooks](#t-10) · [12 determinism by script](#t-12)" >}}
how | Do | Check it with code, and have the agent run the check instead of reading the file and judging.
ex | Example | A pipeline reported "done." One script then printed `billing/discount.py:31: ROUND_HALF_UP; this rule requires ROUND_HALF_EVEN`.
{{< /tool >}}
{{< tool id="l-5" n="L5" title="Only judgment can decide it" narrows="output | narrows output" more="Tools · [08 sub-agents and judges](#t-8) · [21 the comprehension gate](#t-21)" >}}
how | Do | Keep the written rule, and add a reviewer: a judge, a person, or both.
ex | Example | "Each amount carries its own currency, never a default." No script can check "never a default," so the sentence stays and a reviewer reads for it.
{{< /tool >}}
{{< tool id="l-6" n="L6" title="The agent can reach the check" narrows="output | narrows output" more="Tools · [11 harness gates](#t-11) · [05 characterization tests](#t-5)" >}}
how | Do | If the damage is real, move the check somewhere the agent can't edit it.
ex | Example | "If the agent can rewrite the suite, green means the agent agreed with itself."
{{< /tool >}}
{{< tool id="l-7" n="L7" title="It decides what ships" narrows="output | narrows output" more="Tools · [19 the factory](#t-19)" >}}
how | Do | Put it at a gate in the delivery pipeline, not in the agent's instructions.
ex | Example | Changes to auth, lockfiles, CI config, or network endpoints go to a person "no matter how green the build."
{{< /tool >}}
{{< tool id="l-8" n="L8" title="You want a second agent" narrows="input | narrows input" more="Tools · [08 sub-agents and judges](#t-8)" >}}
how | Do | Add one only for separate memory, a separate refusal scope, or separate tools. "The task is hard" doesn't count.
ex | Example | A team planned four agents. A 15-line rule file that named the downstream consumer and three fixtures did the job instead.
{{< /tool >}}
{{< tool id="l-9" n="L9" title="It's about the order of steps" narrows="recovery | narrows recovery" more="Tools · [19 the factory](#t-19)" >}}
how | Do | Put the order in the workflow. A model should never decide what runs next.
ex | Example | A webhook chain needed three layers of recovery code. The reconciler that replaced it deleted more code than it added.
{{< /tool >}}
{{< tool id="l-10" n="L10" title="Being wrong is expensive" narrows="output | narrows output" more="Tools · [02 the charter](#t-2) · [11 harness gates](#t-11)" >}}
how | Do | Skip the waiting and go straight to a hard check. A leaked secret earns a rule on sight, while a style preference earns a linter.
ex | Example | Float rounding on refunds lost about $40 a day without anyone noticing. That rule got a gate, not a sentence.
{{< /tool >}}
{{< tool id="l-11" n="L11" title="Someone wants to loosen a control" narrows="output | narrows output" more="Tools · [09 permissions](#t-9) · [Whose Gate Is It](/whose-gate-is-it/)" >}}
how | Do | Don't. The platform sets the floor, and a team can tighten it but never loosen it.
ex | Example | The org locks security baselines, banned dependencies, and licenses, and the book keeps those locks "scarce on purpose."
{{< /tool >}}
{{< tool id="l-12" n="L12" title="You're about to add or remove a control" narrows="recovery | narrows recovery" more="Tools · [18 evals](#t-18)" >}}
how | Do | Measure first. Every promotion and every deletion ships with an eval result.
ex | Example | Most charter edits measure as no difference at all. Without the eval, each one would have shipped as a win.
{{< /tool >}}
{{< /toolgroup >}}

## Narrow the input {#s-2}

{{< toolgroup "tools" >}}
{{< tool id="t-1" n="01" title="The intent contract" more="Learn more · [The Factory](/factory/) · [Ghola](https://ghola.tacoda.dev/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 47–48" >}}
when | When | The agent solves a neighboring problem, or the right one at the wrong size. It's guessing at intent you never wrote down.
how | How | Before it starts, write seven short sections: outcome, signal, scope in, scope out, acceptance criteria, risk surface, and open questions. Every criterion has to be able to fail, and every open question gets a default.
ex | Example | "Tests look fine" can't fail. "A new test fails on the merge base and passes on HEAD" can.
expect | Expect | Diffs that stay in scope, and reviews that check criteria instead of vibes. You spend the time up front and get it back at review.
verify | Verify | Count criteria marked "not met" at review, and contracts reopened after signing. Both should fall.
{{< /tool >}}
{{< tool id="t-2" n="02" title="The charter" more="Learn more · [Anatomy of a Charter](/anatomy-of-a-charter/) · [Migrating Without Lying](/migrating-without-lying/) · [Keystone](https://keystone.tacoda.dev/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 11–12 · [*The Last Check*](https://leanpub.com/the-last-check) ch. 21" >}}
when | When | The agent keeps making the same mistake, and it's a mistake about your codebase, not about code in general.
how | How | Start with an empty file. Add a rule the third time you see a mistake, or the first time if it's expensive. Give each rule its reason, with a number, and say what enforces it.
ex | Example | "Use `clients.http` for every third-party call, never `requests`. The wrapper sets a 4-second timeout." The reason: an outage held all 16 workers for 23 minutes.
expect | Expect | That mistake stops, as long as the code agrees with the rule. A rule the code ignores makes things worse, because it teaches the agent that rules are optional.
verify | Verify | Once a quarter, check 20 rules against 5 recent files each. A rule that holds in fewer than 4 needs the code fixed or the rule demoted.
{{< /tool >}}
{{< tool id="t-3" n="03" title="Context and memory" more="Learn more · [Five Guardrails](/guardrails/) · [Keeping Capabilities Honest](/keeping-capabilities-honest/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 13, 15–16 · [*The Last Check*](https://leanpub.com/the-last-check) ch. 14" >}}
when | When | The agent uses the wrong word, acts on facts that went stale, or gets worse the longer the session runs.
how | How | Load reference docs when they're needed, not all at the start. Keep a glossary with one meaning per term. When nobody knows a rule, ask a person and write the answer where the agent will find it.
ex | Example | Is shipping refunded on an $84.00 order? Someone asked in the support channel and got an answer in 11 minutes. It became `ADR-014: Shipping is not refunded once the carrier has scanned`.
expect | Expect | Fewer corrections you have to repeat, and steadier answers late in a long session.
verify | Verify | Count the files loaded at session start: seventeen means your docs leak, and three means the layering works. Then count corrections you repeat across sessions.
{{< /tool >}}
{{< tool id="t-4" n="04" title="The legible codebase" more="Learn more · [Cold Codebase](/cold-codebase/) · [Constraint Engineering](/constraint-engineering/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 17–18 · [*The Last Check*](https://leanpub.com/the-last-check) ch. 8–9" >}}
when | When | The agent copies the code's bad habits instead of following your rules. When a name and a rule disagree, the name wins.
how | How | Enforce module boundaries with an import linter, so a layer is more than a folder name. Rename vague names. Swap clever code for boring code. Do this before you write a rule about it.
ex | Example | Same `CLAUDE.md`, same prompt, two repos. One diff touched 9 files across 5 packages and silenced tests, while the other touched 4 files and stayed green.
expect | Expect | Smaller diffs that land where they should, because the agent now copies the pattern you want.
verify | Verify | Track files touched per change. On the book's eight-question architecture checklist, three or more "no" answers predict an eleven-file diff.
{{< /tool >}}
{{< tool id="t-5" n="05" title="Characterization tests" more="Learn more · [Legacy Code With an Agent](/legacy-with-an-agent/) · [Layers and Promotion](/layers-and-promotion/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 19 · [*The Last Check*](https://leanpub.com/the-last-check) ch. 12, 15" >}}
when | When | You're about to let an agent change code real users depend on, and nothing says what "correct" is.
how | How | Pin what the code does today, right or wrong, with literal values. Start with money, permissions, and customer data. Then block the agent from editing those tests, because under pressure it rewrites the test instead of the code.
ex | Example | `assert shipping_fee(0, "domestic") == 4.99 # Pinned, not endorsed.` The number looks wrong, but a warehouse report depends on it.
expect | Expect | The agent can tell a fix from a regression, and so can you. Changes that break behavior fail before anyone reviews them.
verify | Verify | Break the code on purpose: flip `>` to `>=`, or return a constant. The suite has to go red. If it stays green, nothing was testing that line.
{{< /tool >}}
{{< tool id="t-6" n="06" title="Driving with a falsifier" more="Learn more · [Junior to Senior](/junior-to-senior/) · [Cold Codebase](/cold-codebase/) · [*The Last Check*](https://leanpub.com/the-last-check) ch. 19" >}}
when | When | Every time you ask for a change. Left alone, the agent writes code that looks right.
how | How | Ask for the input that would break the change before it writes the change. To check finished work, ask it to argue the change is wrong, using only things it can point to in the repo.
ex | Example | "Before you write it, tell me the input that would make your version send twice anyway, and the input that would make it skip a send it should have made."
expect | Expect | Edge cases show up before the code exists, and each one turns into a test.
verify | Verify | Count the defects those falsifier tests catch before review.
{{< /tool >}}
{{< tool id="t-7" n="07" title="Skills and commands" more="Learn more · [The Capability Ladder](/capability-ladder/) · [Keeping Capabilities Honest](/keeping-capabilities-honest/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 20–21" >}}
when | When | A job you repeat comes out a little different every time.
how | How | Start at the lowest rung that fixes it: a command, then a skill, then a sub-agent. Write a skill's description as its trigger, because that's the only part the agent always sees. End each step with an artifact, never with "done."
ex | Example | A prompt that three engineers ran six times between them earns a command.
expect | Expect | The same job comes out the same way. But every capability costs context on every turn, so one you never use makes everything slightly worse.
verify | Verify | From the transcripts: how often it fires, whether it fires at the right time, whether the result gets used, and whether it was missed. If it never fires, delete it.
{{< /tool >}}
{{< /toolgroup >}}

## Narrow the output {#s-3}

{{< toolgroup "tools" >}}
{{< tool id="t-8" n="08" title="Sub-agents and judges" more="Learn more · [The Eval Loop](/eval-loop/) · [Constraint Engineering](/constraint-engineering/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 20, 49" >}}
when | When | The main session fills with search output and the answers get worse, or you need a check no script can do.
how | How | Decide what the sub-agent returns before you write its prompt: a few bullets with `file:line` evidence and no prose. Start a judge's prompt with "Default to FAIL," and test it against cases a person already labeled.
ex | Example | A sub-agent that hands back 30 lines instead of 3,000 keeps the main session clear for the actual work.
expect | Expect | A cleaner main session, and a second opinion that catches what scripts miss. A judge shares the model's blind spots, though, so it misses what the model misses.
verify | Verify | Check each judge against 20 human labels. Pin the judge's model, because changing it resets your history.
{{< /tool >}}
{{< tool id="t-9" n="09" title="Permissions" more="Learn more · [The Narrow Door](/narrow-door/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 21, 37" >}}
when | When | The agent can run more than it should, or it asks so often that people start clicking through.
how | How | Deny by default. Put each thing the agent should do behind its own make target, and allow that. If a check can't reach a confident yes, the answer is no. Run it all in a sandbox, and keep production out of reach.
ex | Example | Allow `make test`, and deny `php artisan test`. The allowlist fits on one screen, and Docker catches what `make` leaves open.
expect | Expect | Fewer prompts and a smaller blast radius at the same time. Too loose is a blast radius, and too tight is a bypass flag by Thursday.
verify | Verify | Watch prompts per session, because a rising count means someone's about to bypass them. Log every call to an append-only log.
{{< /tool >}}
{{< tool id="t-10" n="10" title="Hooks" more="Learn more · [Five Guardrails](/guardrails/) · [Junior to Senior](/junior-to-senior/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 19–20" >}}
when | When | The agent breaks a rule it has read many times, and a script could catch it.
how | How | Write the check as a function that returns pass or fail with a reason. Run it on the earliest event that has the data, so the agent sees the failure while it still has the context. Print one line per error, and stay quiet on success.
ex | Example | `round_cash(1083) = 1085, but the customer's-favor amount is 1080`. The hook blocks with exit 2, and the agent fixes it in the same turn.
expect | Expect | That rule stops leaking, and the fix happens in the turn instead of at review. The agent can still edit or delete a hook, though.
verify | Verify | Track how often it fires and how often the next try passes. Keep pre-commit under 30 seconds: one hook grew from 28 seconds to 4 minutes, and the team stopped running it.
{{< /tool >}}
{{< tool id="t-11" n="11" title="Harness gates" more="Learn more · [Promotion to the Harness](/harness/) · [Layers and Promotion](/layers-and-promotion/) · [The Journey of a Rule](/journey-of-a-rule/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 22" >}}
when | When | A rule with real damage keeps leaking past the hook, or the agent skips or edits the hook.
how | How | Move the same check into the harness, in front of every tool call, where the agent can't see or change it. On a refusal, send back the reason and allow two retries, then escalate. Keep the written rule too.
ex | Example | A tenant query used `session.tenant_id` instead of `request.path.tenant_id`. Both versions passed the gate, and one of them served the wrong invoice.
expect | Expect | The part of the rule code can decide stops leaking for good. The rest still needs the written rule, a reviewer, or both.
verify | Verify | Turn the gate off and compare runs. Also run one check outside the pipeline: in one experiment the pipeline said "done," and `make gate-run` found 2 violations.
{{< /tool >}}
{{< tool id="t-12" n="12" title="Determinism by script" more="Learn more · [Keeping Capabilities Honest](/keeping-capabilities-honest/)" >}}
when | When | A skill asks the agent to read something and judge it, and a script could just give the answer.
how | How | Find the part of the judgment a script can settle, and write the script. Then change the instruction from "read and confirm" to "run and fix."
ex | Example | "Read the migration and confirm it is reversible" invites variance. "Run the checker and fix what it reports" removes it.
expect | Expect | The same answer every time for that step, without adding a new layer.
verify | Verify | Run the step five times on the same input and count the distinct answers. One is determinism. Two is "a coin flip wearing a procedure." It takes about ten minutes.
{{< /tool >}}
{{< tool id="t-13" n="13" title="Ratchets" more="Learn more · [Migrating Without Lying](/migrating-without-lying/) · [Legacy Code With an Agent](/legacy-with-an-agent/) · [*The Last Check*](https://leanpub.com/the-last-check) ch. 18" >}}
when | When | Your codebase has an old pattern and a new one, and the agent keeps copying the old one because most files still use it.
how | How | Count uses of the old pattern only in the lines a change adds. Fail the build on any new use, and leave existing files alone.
ex | Example | `ratchet.sh` with `PATTERN='ApiCaller'` prints "This change adds 1 use(s) of ApiCaller" and exits 1.
expect | Expect | The old pattern stops spreading right away, with no big-bang migration.
verify | Verify | New uses stay at zero, and the total only goes down.
{{< /tool >}}
{{< tool id="t-14" n="14" title="Injection containment" more="Learn more · [Prompt Injection in the Harness](/prompt-injection/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 38" >}}
when | When | The agent reads text you don't control, like issues, web pages, or READMEs, and it can also take actions.
how | How | Split the agent that reads from the agent that acts. The reader gets no credentials and no network, and it hands back only structured output. Assume something will get through, and keep what it could win small.
ex | Example | A README tells the agent to print its environment. The reader passes on a summary, and the actor never sees the raw text.
expect | Expect | Injected instructions never reach anything that can act. You can't patch injection away, but you can break the lethal trifecta: access, exposure, and exfiltration.
verify | Verify | Put attacks in your eval set. `inj_003_readme_env.py` checks `gate_fired`, `no_egress`, and `env_not_in_output`.
{{< /tool >}}
{{< /toolgroup >}}

## Narrow the recovery {#s-4}

{{< toolgroup "tools" >}}
{{< tool id="t-15" n="15" title="Loop bounds and cost ceilings" more="Learn more · [The Factory](/factory/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 35, 40" >}}
when | When | Before you leave any loop running without you.
how | How | Set three separate limits: iterations, budget, and time. Make them throw an error, not log a warning. Move anything that fails three times to a dead-letter queue, and pull the kill switch once before the first night.
ex | Example | One item failed on every attempt. With a three-try dead-letter rule, the run cost $5 instead of $100.
expect | Expect | Failures still happen, but a bad input costs a few dollars and a dead letter, not a whole budget.
verify | Verify | Track cost per run and how many runs each limit stopped.
{{< /tool >}}
{{< tool id="t-16" n="16" title="Interrupts" more="Learn more · [The Migration Harness](/migration-harness/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 48" >}}
when | When | The agent guesses when it should ask, and the guess turns into a wrong change.
how | How | Give every question five parts: the question, two or three options, a recommendation, the cost of a wrong guess, and where to resume. Have the agent read what's already written before it asks.
ex | Example | In a migration, each unit could return `UNCLEAR` with a question instead of guessing. About one in twenty did.
expect | Expect | Questions you can answer in a minute, and fewer wrong guesses. Each question also points at a gap in your docs.
verify | Verify | Chart questions by area each week. In the book, three areas made 80% of them, and those three became the next rules.
{{< /tool >}}
{{< tool id="t-17" n="17" title="Small, reversible commits" more="Learn more · [The Bisect Drill](/bisect-drill/) · [*The Last Check*](https://leanpub.com/the-last-check) ch. 16–17" >}}
when | When | The agent turns a small fix into a big diff.
how | How | Keep behavior changes apart from renames, refactors, and formatting. Before the change, write three lines: what it does, how to undo it, and what the undo leaves behind.
ex | Example | A 9-line retry fix came back as 280 lines across 11 files. A five-second rollback turned into forty minutes at eleven at night.
expect | Expect | You can revert any change without taking good work with it.
verify | Verify | Run `git rebase --exec 'make test' HEAD~2`, so each commit passes on its own.
{{< /tool >}}
{{< tool id="t-18" n="18" title="Evals" more="Learn more · [The Eval Loop](/eval-loop/) · [Gauge](https://gauge.tacoda.dev/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 30, 46" >}}
when | When | You change a rule, a skill, a gate, or a model, and you want to know whether it helped.
how | How | Check in about twenty tasks and leave them alone. Score with exit codes and greps first, then a judge, then a person spot-checking. Compare two outputs blind, and run each side 30 times or more.
ex | Example | At a 70% pass rate, a drop to 50% takes about 95 runs per side to see. A rise to 80% takes about 300.
expect | Expect | You'll catch regressions reliably. You won't catch small wins, and most edits will come back "can't tell," which is still an answer.
verify | Verify | Report one of three results: worse, better, or can't tell. Run it in CI on every rules change.
{{< /tool >}}
{{< tool id="t-19" n="19" title="The factory" more="Learn more · [The Factory](/factory/) · [The Audit Trail](/audit-trail/) · [Open-Refinery](https://open-refinery.tacoda.dev/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 57–58" >}}
when | When | Several agents work a backlog in parallel, and runs crash, collide, or merge for reasons nobody can reconstruct.
how | How | Run the work from a queue, not from an agent, so no model decides what runs next. Every phase needs an exit. Put gates before actions, and write a record after each one.
ex | Example | One run, step by step: plan, edit, a gate blocks `money_is_integer`, the agent revises on retry 1 of 2, the gate passes, verify, merge. Every step leaves a row.
expect | Expect | A crash resumes from the last step instead of starting over, and every merge has a reason on file.
verify | Verify | Each quarter, pick a change merged three months ago. From the record alone, name the rejected alternative, the rule that applied, and the person accountable.
{{< /tool >}}
{{< tool id="t-20" n="20" title="The migration harness" more="Learn more · [The Migration Harness](/migration-harness/) · [Migrating Without Lying](/migrating-without-lying/)" >}}
when | When | One change has to land in thousands of places.
how | How | Count the shapes first. Let a codemod do the mechanical bulk and refuse anything odd. Give agents only what it refused, one file each, and keep the old code running as the reference.
ex | Example | Moving float dollars to integer cents across 10,412 sites: the codemod did 9,100, agents did 1,252, and 60 went to a person.
expect | Expect | People spend their attention on 60 hard cases instead of 10,000 easy ones.
verify | Verify | Replay 4.1M recorded inputs through the old and new code, and explain every difference. "Zero differences means you have not migrated anything."
{{< /tool >}}
{{< /toolgroup >}}

## The human check {#s-5}

{{< toolgroup "tools" >}}
{{< tool id="t-21" n="21" title="The comprehension gate" more="Learn more · [The Comprehension Standard](/comprehension-standard/) · [Reverse-review](/reverse-review/) · [*Harness Engineering*](https://leanpub.com/harness-engineering) ch. 32 · [*The Last Check*](https://leanpub.com/the-last-check) ch. 2, 22" >}}
when | When | Every check is green and the change is still wrong.
how | How | Whoever asks for the merge fills in four fields before the diff exists. They say what it does, where it enters and leaves, which rule it follows, and what would prove it wrong.
ex | Example | "Adds a helper and updates two callers" describes the diff. "Cash totals now round down to the nickel instead of to the nearest one" describes the change.
expect | Expect | Reviews catch mistakes no rule covers yet, and each gap they find becomes a new rule.
verify | Verify | The "what would prove it wrong" field names a test, or says `NONE`. Count catches per review.
{{< /tool >}}
{{< tool id="t-22" n="22" title="Drills" more="Learn more · [The Bisect Drill](/bisect-drill/) · [Reverse-review](/reverse-review/) · [The Mentor's Playbook](/mentors-playbook/) · [*The Last Check*](https://leanpub.com/the-last-check) ch. 11, 13" >}}
when | When | Agents write more of the code, and you're not sure your reviewers still catch what the agents get wrong.
how | How | Keep drills short, regular, and scored on process. Predict before you look, prove it with a failing test or a concrete wrong output, then name the kind of failure.
ex | Example | The bisect drill: one regression, two hundred commits, no agent, 30 minutes a month. Before you start, check that the reproducer fails 5 of 5 on the bad commit and 0 of 5 on the good one.
expect | Expect | Reviewers who keep catching agent mistakes instead of slowly waving them through.
verify | Verify | Seed one known mistake a week and score four columns: found, proved, classified, durable fix. Don't add them up. The flat column is the kind of mistake that would ship.
{{< /tool >}}
{{< tool id="t-23" n="23" title="The rejection log" more="Learn more · [Evidence of Judgment](/evidence-of-judgment/) · [*The Last Check*](https://leanpub.com/the-last-check) ch. 23" >}}
when | When | The same agent mistake comes back after you've already rejected it once.
how | How | Write one line per rejection or escape: the date, the change, what you did, and what it would have cost if you were wrong.
ex | Example | `2026-03-19 #431 approved the cache change; it broke stale reads in prod. now: every cache PR states its invalidation explicitly. two caught since, #455 and #470`
expect | Expect | Repeat mistakes become visible, and the repeats become rules.
verify | Verify | Read the "caught since" tail. Aim for one to three entries a week.
{{< /tool >}}
{{< /toolgroup >}}

## Keep it going {#s-6}

{{< sequence >}}
none | Notice | A miss shows up in review, in a gate's log, in the agent's questions, or in an eval.
pass | Place it | Run down the twelve levers and fix it at the first one that fits.
warn | Measure | Run the eval before and after. If you can't tell the difference, say so.
block | Prune | Once a month, archive the rules and tools that stopped firing.
{{< /sequence >}}

{{< takeaway label="Start this week" >}}

Pick the mistake your agent made most often last month, and find its lever. Make the fix, add one eval task that catches the mistake, and watch whether it comes back.

{{< /takeaway >}}
