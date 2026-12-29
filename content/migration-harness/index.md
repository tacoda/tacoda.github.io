---
title: The Migration Harness
seo_title: The Migration Harness · Harness Engineering · Ian Johnson
description: Ten thousand call sites, one semantic change. The census, the codemod that does the mechanical majority, the agent fan-out for the residue, and the differential oracle that proves it. By Ian Johnson.
social_title: The Migration Harness
social_description: Ten thousand files. Nine thousand of them are a codemod. The other thirteen hundred are the actual work.
twitter_description: Ten thousand files. Nine thousand of them are a codemod. The other thirteen hundred are the actual work.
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
- The Migration Harness
- worked example
headline: Ten thousand files. *Nine thousand are a codemod.*
standfirst: Large mechanical migrations are the best thing agents do. But the way most teams attempt them throws that advantage away. Pointing an agent at ten thousand call sites is slow, expensive and non-deterministic. It also spends the judgment-capable tool on work a syntax tree handles perfectly. So the design that works splits by determinism. A codemod takes the mechanical majority in one reviewable diff, and the agent gets only the residue that needed a decision.
provenance:
- who it's for · anyone facing a five-figure number of call sites and a deadline
- the migration below · float dollars to integer cents. The follow-on work from the rule in [the charter](/anatomy-of-a-charter/)
- pairs with · [The Factory](/factory/) (the queue) · [Five Guardrails](/guardrails/) (the gates) · [The Audit Trail](/audit-trail/)
- the honest limit · §8, including the case where you should not do this at all
signals:
- swatch: pass
  term: Mechanical
  desc: A deterministic transform with one correct output. Codemod. One diff, reviewed in bulk by shape.
- swatch: warn
  term: Residue
  desc: Needs a decision the syntax tree cannot make. One agent unit each, reviewed one by one.
- swatch: block
  term: Policy
  desc: A question for a human before any code runs. Not a coding task at all, and the thing that sinks migrations.
toc_label: Build sections
sections:
- id: s-0
  num: '0'
  meter:
  - 0
  - 0
  - 0
  - 0
  - 0
  meter_label: The trap
  aria_label: The trap
  title: The trap
  heading: The obvious approach is the expensive one
  thesis: '"Fan an agent out over the whole codebase" sounds like the thing agents are for. It is the one design that gets you the worst properties of both tools.'
  chips: []
- id: s-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: Census
  aria_label: Step one
  title: The census
  heading: Count the shapes before writing anything
  thesis: You do not have one migration. But you have four, and two of them are not migrations at all.
  chips: []
- id: s-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: 9,100
  aria_label: Step two
  title: The codemod
  heading: The codemod, and its refusal list
  thesis: The codemod's most important job is to refuse. It refuses anything it is not certain about, and it writes the refusal down.
  chips: []
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: The unit
  aria_label: Step three
  title: The unit
  heading: One file, one commit, one decision
  thesis: The unit of agent work is the smallest thing that can be correct, reviewed, and reverted on its own.
  chips: []
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: Fan-out
  aria_label: Step four
  title: Fan-out
  heading: A queue, and one writer per file
  thesis: The fan-out is [the factory](/factory/) pointed at a finite backlog. The only new problem is that the backlog is finite, which makes idempotence cheap and restarts routine.
  chips: []
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: The oracle
  aria_label: Step five
  title: The oracle
  heading: The old implementation is still there. Use it.
  thesis: In a migration, a perfect reference implementation of the correct behaviour already exists. But almost nobody uses it.
  chips: []
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: Landing
  aria_label: Step six
  title: Landing it
  heading: Never one pull request
  thesis: Nobody can revert a ten thousand file change, so nobody should merge one, however green it is.
  chips: []
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: The ledger
  aria_label: Step seven
  title: The ledger
  heading: What the split bought
  thesis: Where the human attention went is the interesting number, not the time saved.
  chips: []
- id: s-8
  num: '8'
  meter:
  - 1
  - 0
  - 1
  - 0
  - 1
  meter_label: Don't
  aria_label: Don't
  title: Don't
  heading: Four migrations that do not want a harness
  thesis: Reaching for agents on anything large is the same reflex as reaching for a gate when a sentence would do.
  chips: []
footer:
- '**The Migration Harness**, a worked example. **Ian Johnson**, *Harness Engineering*.'
- Pairs with · [The Factory](/factory/) (the queue and the one-writer rule) · [Five Guardrails](/guardrails/) · [The Audit Trail](/audit-trail/)
- The rule this migration serves · [Anatomy of a Charter](/anatomy-of-a-charter/) · [The Eval Loop](/eval-loop/)
- 'Colour encodes class: <span style="color:var(--forest)">mechanical</span> · <span style="color:var(--gold-ink)">residue</span> · <span style="color:var(--brick)">policy</span>.'
---

## The obvious approach is the expensive one {#s-0}

Run an agent over ten thousand files and every single one becomes non-deterministic. Two runs produce different diffs, so a file that was correct on Tuesday comes back changed on Thursday. Because no two changes match in text, nothing is reviewable in bulk, even where the transformation was the same. And you pay inference for nine thousand transformations that a syntax tree would do for free, in eleven seconds.

The opposite failure is just as common. A team writes a codemod, it handles eighty percent, and two thousand sites remain. Those sites become a spreadsheet that three engineers grind through for a quarter. But agents are good at that work. So the team does it by hand, because it framed the codemod as the whole solution, not the first stage.

```code {caption="three designs, one of them works" tag="warn" tagtext="split by determinism"}
⟦block⟧ALL AGENT⟦/block⟧      10,412 units · non-deterministic · unreviewable in bulk
                ⟦dim⟧pays inference for 9,100 transforms an AST does for free⟦/dim⟧

⟦block⟧ALL CODEMOD⟦/block⟧    9,100 done in one diff · 1,312 left in a spreadsheet
                ⟦dim⟧a quarter of three engineers grinding the tail by hand⟦/dim⟧

⟦pass⟧SPLIT⟦/pass⟧          codemod: 9,100 in one reviewable diff, deterministic
                agent:   1,312 units, one decision each, individually reviewed
                ⟦dim⟧the expensive tool only touches the expensive problem⟦/dim⟧
```

{{< takeaway label="The organising principle" >}}

Split the work by whether it has one correct answer, not by directory, team, or file count. A transformation with one correct output belongs in a codemod forever, however many of them there are. But a transformation that requires choosing belongs to an agent, however few.

{{< /takeaway >}}

## Count the shapes before writing anything {#s-1}

Before any transform, write a script that classifies every call site into a shape. Not a sample: all of them. That script costs an afternoon, and it is the difference between a plan and a hope.

{{< tablewrap caption="census · float dollars to integer cents · 10,412 sites" >}}
| Shape | Example | ⟦class='num'⟧Sites | Class |
| --- | --- | --- | --- |
| A · arithmetic | `total * qty`, `a + b` on money fields | ⟦class='num'⟧6,800 | mechanical |
| B · display | `f"${total:.2f}"`, division by 100 for output | ⟦class='num'⟧2,300 | mechanical |
| ⟦row class='flag'⟧C · boundary rounding | invoice totals, carrier settlement, tax lines | ⟦class='num'⟧890 | residue |
| ⟦row class='flag'⟧D · tolerance comparison | `abs(a - b) < 0.01` | ⟦class='num'⟧422 | residue |
| ⟦row class='total'⟧⟦colspan='2'⟧mechanical 9,100 (87%) · residue 1,312 (13%) | ⟦del⟧ | ⟦class='num'⟧10,412 | — |
{{< /tablewrap >}}

### What the census tells you

- **Shape D is not a migration.** Every one of those tolerance comparisons exists because somebody was papering over float error. But in integer cents the tolerance is meaningless, and each site is a question: was that comparison hiding a real discrepancy? Some of them were, which makes it a bug hunt wearing a migration's clothes.
- **Shape C is a policy question first.** Where exactly does rounding happen, and in whose favour? But until a human answers that question, no tool of any kind can do the work correctly. That is the brick-coloured category, and it is the thing that sinks migrations.
- **The ratio is the plan.** An 87/13 split says write the codemod. But a 40/60 split would mean the whole approach is wrong. So get that number before you build anything.

{{< callout label="Resolve the policy before the code" >}}

Until someone with authority writes down the rounding rule, do not start the 890 boundary sites. Start them first and you get 890 decisions, each one plausible and none of them consistent with the rest. That inconsistency is worse than the float problem you started with, and much harder to detect.

{{< /callout >}}

## The codemod, and its refusal list {#s-2}

```code {caption="the transform, with an explicit bail-out" tag="pass" tagtext="deterministic"}
def transform(node, ctx):
    if not is_money_expr(node):
        return None                      ⟦dim⟧# not ours⟦/dim⟧

    if has_tolerance_compare(node) or crosses_boundary(node, ctx):
        ⟦warn⟧ctx.refuse(node, reason="shape-C" if ... else "shape-D")⟦/warn⟧
        return None                      ⟦block⟧# hand to the agent, do not guess⟦/block⟧

    return to_cents(node)                ⟦pass⟧# one correct output⟦/pass⟧
```

A codemod that tries hard produces the worst outcome available. Most changes in the diff are correct, a few are wrong, and nothing marks which is which. So nobody can review a diff of that shape at ten thousand files. But a codemod that refuses produces two artifacts instead: one you can review in bulk, and one worklist.

```code {caption="refusals.jsonl · the agent's input queue" tag="warn" tagtext="the handoff"}
{"path":"billing/invoice.py","line":211,"reason":"shape-C",
 "expr":"round(subtotal * tax_rate, 2)","sha":"6c1a2e0"}
{"path":"billing/recon.py","line":88,"reason":"shape-D",
 "expr":"abs(paid - owed) < 0.01","sha":"91be004"}
```

{{< takeaway label="Review the mechanical diff by shape, not by file" >}}

Nine thousand changes are reviewable when every change has the same form. Read twenty of shape A, confirm they match, and the argument covers all 6,800. But an agent-produced diff destroys that uniformity, which is the biggest reason to keep this stage deterministic.

{{< /takeaway >}}

## One file, one commit, one decision {#s-3}

{{< sequence >}}
pass | Scope | One file. Not one module, not one "area". So a unit that touches four files is not a unit you can revert on its own.
pass | Input | The refusal record, the file, the policy decision from §1, and nothing else. And no repository-wide context: the unit does not need it, and wide context is where scope creep enters.
warn | Output | One commit, plus a one-line justification naming which policy branch it applied. That line is what makes 1,312 reviews survivable.
block | Escape hatch | The unit may return `UNCLEAR` with a question. And roughly one in twenty will come back that way, which makes them the interesting ones. That is why an agent that must always produce a change will produce a plausible wrong one.
{{< /sequence >}}

{{< callout label="The escape hatch is not optional" >}}

Without it, the agent answers every ambiguous site confidently. And in a diff, nothing separates a confident answer to an ambiguous question from a correct one. With it, you get a shortlist of sixty sites that need a human and eleven hundred that do not.

{{< /callout >}}

## A queue, and one writer per file {#s-4}

```code {caption="the worker loop" tag="pass" tagtext="restartable by construction"}
def work(item):
    ⟦dim⟧# idempotence key: path + the sha it was queued against⟦/dim⟧
    key = f"{item.path}@{item.sha}"
    if done.has(key):
        return SKIP                       ⟦pass⟧# re-runs are free⟦/pass⟧

    if head_sha(item.path) != item.sha:
        return REQUEUE                    ⟦warn⟧# file moved under us⟦/warn⟧

    result = agent_unit(item)
    if result.status == "UNCLEAR":
        dlq.put(item, result.question)    ⟦block⟧# human worklist⟦/block⟧
        return

    commit(result.diff, msg=f"cents: {item.path} ({result.branch})")
    done.put(key)
```

### Four properties that make the fan-out survivable

- **One writer per file.** Since two workers on one file is the only true race here, partition the queue by path. That removes the race without locks.
- **Idempotence on path plus sha.** A rerun is a no-op, so you can kill the whole fleet at any moment and start it again. And because migrations run for days, a restart will happen.
- **Requeue on drift.** The repository keeps moving while you work. So when a file's sha has changed, you requeue it instead of computing a diff against a stale reading.
- **The dead-letter queue is the deliverable.** Not a failure log. It is the ranked list of sites that need a person, and that list is the output you wanted.

{{< takeaway label="Bounded concurrency, and not for cost reasons" >}}

Twenty workers, not two hundred. Human review throughput is the limit that binds first, so fourteen hundred commits on Monday buy nothing if the team can review sixty a day. So match the fleet to the reviewers: the queue drains on exactly the same date, with less rework.

{{< /takeaway >}}

## The old implementation is still there. Use it. {#s-5}

Unit tests check the cases somebody thought of. But a differential test checks the cases that happen, which for a billing system means a year of real transactions. Replay them through both implementations and compare.

```code {caption="differential replay · the strongest check available here" tag="pass" tagtext="the real gate"}
for txn in replay(last_365_days):          ⟦dim⟧# 4.1M recorded inputs⟦/dim⟧
    old = legacy.total(txn)                ⟦dim⟧# float dollars⟦/dim⟧
    new = cents.total(txn) / 100           ⟦dim⟧# integer cents, for compare⟦/dim⟧

    if abs(old - new) > 0.005:
        report(txn, old, new)              ⟦block⟧# a real behaviour change⟦/block⟧

⟦dim⟧# Expected output is not "zero differences". It is a small set of⟦/dim⟧
⟦dim⟧# differences you can explain one by one, because the point of the⟦/dim⟧
⟦dim⟧# migration was that the old behaviour was wrong.⟦/dim⟧
```

{{< callout label="Zero differences means you have not migrated anything" >}}

Suppose the new implementation agrees with the old one everywhere. Then the migration is cosmetic, or the replay misses the paths that matter. Instead, the valuable output is a list of two hundred transactions where the answers differ. Explain each difference ("old code lost a cent on this rounding, that was the bug") or investigate it.

{{< /callout >}}

Where no recorded inputs exist, generate them: property-based testing over the input domain, comparing old and new. But generated inputs are weaker than real traffic and much stronger than your existing unit tests, because both implementations can disagree.

## Never one pull request {#s-6}

{{< sequence >}}
none | First | Add the new representation alongside the old. Then write a `total_cents` field alongside `total`, and maintain both. Nothing reads the new one yet.
pass | Then | Migrate leaves before callers. Modules nobody imports go first, so each merge touches the fewest dependents. The dependency order does the sequencing for you.
warn | Per merge | One shape, one module, differential replay attached to the pull request. That lets reviewers read twenty representative changes, then every residue commit one by one.
block | Last | Delete the old field. That deletion is the only irreversible step. It happens weeks after the code lands, once the parallel writes have agreed in production long enough to believe them.
{{< /sequence >}}

Running both representations in parallel feels wasteful and is the cheapest insurance available. It gives you a production differential test: every write compares the two answers, and a mismatch alerts. That test catches the paths your replay corpus missed, which are the paths nobody thought about.

{{< takeaway label="The migration is done when the old field is deleted" >}}

Not when the new one works. Teams reach ninety-five percent, declare victory, and leave both representations in place forever. That end state is worse than either representation alone. So put the deletion on the calendar at the start, with a name against it.

{{< /takeaway >}}

## What the split bought {#s-7}

{{< tablewrap caption="where the effort landed, 10,412 sites" >}}
| Stage | ⟦class='num'⟧Sites | Machine | Human |
| --- | --- | --- | --- |
| Census | ⟦class='num'⟧10,412 | 1 script, minutes | half a day reading the output |
| Policy decision | ⟦class='num'⟧890 | none | one meeting, one written rule |
| Codemod | ⟦class='num'⟧9,100 | seconds per run | 2 days to write, 1 day to review by shape |
| Agent residue | ⟦class='num'⟧1,252 | 1,252 units | ~5 days of individual review |
| ⟦row class='flag'⟧Escalated UNCLEAR | ⟦class='num'⟧60 | none | 2 days, and worth every hour |
| ⟦row class='total'⟧Total | ⟦class='num'⟧10,412 | — | ~11 working days |
{{< /tablewrap >}}

Two thirds of the human time went to the thirteen percent that needed judgment. The sixty escalations got two full days, and that distribution is the entire point. So compare this to the all-agent version, not to doing the work by hand. That version would cost eight times the inference and produce a diff nobody can review in bulk. It would answer those sixty questions instead of asking them.

## Four migrations that do not want a harness {#s-8}

{{< sequence >}}
block | All mechanical | If the census comes back 100% mechanical, you need a codemod and a reviewer, and nothing else. So building a fan-out for it is elaborate procrastination.
block | A rename | Your language server does the rename correctly and for free, with full type awareness. So no version of a rename needs an agent.
block | No oracle | No recorded inputs, no old implementation to compare against, no property you can state. Then nothing verifies the result at scale, and you ship ten thousand unreviewed changes with extra steps. Build the oracle first or do not start.
block | Unresolved policy | The 890-site question from §1, unanswered. No amount of tooling substitutes for somebody deciding where rounding happens. So start anyway and you get inconsistency far harder to find than the original problem.
{{< /sequence >}}

{{< takeaway label="Where to start" >}}

Write the census script and nothing else. One afternoon, no commitment. It answers the one question that shapes the whole project: what fraction of this migration has one correct answer? So everything on this page follows from that number. Teams that skip the census choose an architecture before they know the number that decides it.

{{< /takeaway >}}
