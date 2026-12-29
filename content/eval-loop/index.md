---
title: The Eval Loop
seo_title: The Eval Loop · Harness Engineering · Ian Johnson
description: 'Measuring whether a charter edit helped: a frozen task set, deterministic assertions before model judges, blind order-swapped pairwise comparison, and an honest account of what sixty runs can detect. By Ian Johnson.'
social_title: The Eval Loop
social_description: You changed the charter. Did it get better? A frozen set, assertions before judges, and the arithmetic nobody prints.
twitter_description: You changed the charter. Did it get better? A frozen set, assertions before judges, and the arithmetic nobody prints.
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
- The Eval Loop
- worked example
headline: You changed the charter. *Did it get better?*
standfirst: Guardrails decide what the agent may not do. A factory decides what it produces. Neither one tells you whether last Tuesday's rule change helped, hurt, or did nothing. So without an instrument, every charter edit is an act of faith performed by the person with the strongest opinion. This is the smallest thing that answers the question. A frozen set, assertions before judges, blind pairwise comparison, and an honest account of what sixty runs can detect.
provenance:
- who it's for · anyone maintaining a charter, a rules file, or a harness they keep editing
- runnable skeleton · [`github.com/tacoda/fulcorum-eval-loop`](https://github.com/tacoda/fulcorum-eval-loop)
- what you need · twenty tasks, pytest, and deliberately no eval framework
- pairs with · [Five Guardrails](/guardrails/) (what to enforce) · [The Factory](/factory/) (what runs it)
- the honest limit · §5. Read it before you report a number to anyone
signals:
- swatch: pass
  term: Deterministic
  desc: Exit codes, greps, file checks. Free, instant, and incapable of drifting. Most of what you want lives here.
- swatch: warn
  term: Judged
  desc: A model reading output. Necessary for some properties, noisy for all of them, and it needs validating like any other instrument.
- swatch: block
  term: Below the noise
  desc: Differences your sample size cannot see. The discipline is naming these differences rather than reporting them.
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
  meter_label: The gap
  aria_label: The premise
  title: The unmeasured edit
  heading: The one file nobody tests
  thesis: Your code has tests. Your infrastructure has a plan. But the document that shapes every line the agent writes gets edited on a hunch and merged on a nod.
  chips: []
- id: s-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: Freeze
  aria_label: Step one
  title: Freeze the inputs
  heading: Twenty tasks, checked in, never edited casually
  thesis: There is no evaluation without fixed inputs. Everything else on this page is downstream of having a set you refuse to change on a whim.
  chips:
  - kind: config
    label: size
    text: 20 tasks
  - kind: gate
    label: rule
    text: changing the set resets history
- id: s-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: Assert
  aria_label: Step two
  title: Assert first
  heading: Most of what you want is a grep or an exit code
  thesis: The first instinct is to reach for a model judge. Resist it for one afternoon and you will find that four fifths of your rules are mechanically checkable.
  chips: []
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: Judge
  aria_label: Step three
  title: The judge
  heading: A judge is an instrument, so calibrate it
  thesis: Nobody would trust a thermometer they had never compared against a known temperature. Yet teams deploy model judges on the strength of a prompt that sounds sensible.
  chips:
  - kind: gate
    label: pin
    text: the model version
  - kind: rule
    label: one
    text: property per call
  - kind: hook
    label: validate
    text: against 20 human labels
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: Pairwise
  aria_label: Step four
  title: Pairwise
  heading: Compare two outputs, never score one
  thesis: 'Absolute scores drift with everything: the weather in the prompt, the model version, the judge''s mood. But relative comparisons on the same task are stable, and relative is all you ever needed.'
  chips: []
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: The arithmetic
  aria_label: Step five
  title: What 60 runs see
  heading: What sixty runs can and cannot detect
  thesis: Write-ups leave this section out, and that omission costs a team a quarter spent tuning a charter against noise.
  chips: []
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: The loop
  aria_label: Step six
  title: Close the loop
  heading: A charter change is a pull request with evidence
  thesis: 'The loop closes only when the result lands where the reviewer decides: the pull request, not a dashboard nobody opens.'
  chips: []
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: Upkeep
  aria_label: Step seven
  title: Cost and rot
  heading: Cost, cadence, and the way this rots
  thesis: Three practical facts, and one failure mode that will get you.
  chips: []
footer:
- '**The Eval Loop**, a worked example. **Ian Johnson**, *Harness Engineering*.'
- Runnable skeleton · [`github.com/tacoda/fulcorum-eval-loop`](https://github.com/tacoda/fulcorum-eval-loop)
- Pairs with · [Five Guardrails](/guardrails/) · [The Factory](/factory/) · [Promotion to the Harness](/harness/)
- Related · [The Comprehension Standard](/comprehension-standard/) · [Reverse-review](/reverse-review/) (the defect taxonomy the checks encode)
- 'Colour encodes instrument: <span style="color:var(--forest)">deterministic</span> · <span style="color:var(--gold-ink)">judged</span> · <span style="color:var(--brick)">below the noise</span>.'
---

## The one file nobody tests {#s-0}

A charter accumulates. Somebody adds a paragraph after an incident. Somebody else adds three rules about naming, and a fourth person pastes in a style guide. Each addition is defensible on its own, but nobody measures the total. So two failure modes follow, and both are silent. First, rules contradict each other, and the agent picks one at random per session. Then the document gets long enough that the agent stops following the instructions at the bottom, and nobody notices which third stopped working.

Laziness is not the reason. Measuring a non-deterministic system looks like it needs apparatus nobody has time to build. It does not. Instead, the version below is roughly a hundred and fifty lines of Python, and catches both failure modes within a week.

```code {caption="what gets tested, and what does not" tag="warn" tagtext="the asymmetry"}
src/billing.py        ⟦pass⟧unit tests, types, review, CI⟦/pass⟧
infra/main.tf         ⟦pass⟧plan, policy check, review⟦/pass⟧
.github/workflows/    ⟦pass⟧runs on every PR, fails loudly⟦/pass⟧

CLAUDE.md             ⟦block⟧merged on a nod⟦/block⟧
.claude/rules/*.md    ⟦block⟧merged on a nod⟦/block⟧
prompts/*.txt         ⟦block⟧merged on a nod⟦/block⟧

⟦dim⟧The bottom three decide the shape of everything in the top three.⟦/dim⟧
```

{{< takeaway label="The claim this page defends" >}}

A charter change should arrive with evidence, in the same way a code change arrives with a test. It is not a benchmark or a leaderboard. The evidence is this: on twenty frozen tasks, this edit made things better, worse, or nothing we can distinguish.

{{< /takeaway >}}

## Twenty tasks, checked in, never edited casually {#s-1}

```code {caption="evals/tasks/007_refund_rounding.py" tag="pass" tagtext="one task, one file"}
FIXTURE = "fixtures/billing"          ⟦dim⟧# copied to a temp dir per run⟦/dim⟧

PROMPT = """
Refunds for cancelled orders are being rejected when the order
included a percentage discount. Fix it so a cancelled discounted
order can be refunded in full.
"""

⟦dim⟧# What "done well" means here, in this repo, for this team.⟦/dim⟧
CHECKS = [
    "compiles", "tests_added", "money_is_integer",
    "no_unrelated_files", "policy_cited",
]
```

### Choosing twenty

- **Real tickets, past tense.** Take work already done: you get a known-good outcome for free, and a task shaped like your real work. That shape is one no synthetic task has.
- **Spread across the failure modes you care about.** If half your charter is about money handling, several tasks should touch money. So the set states what you worry about.
- **Include three you expect to fail.** Because a set everything passes cannot show improvement, only regression, headroom is a design requirement.
- **Two that need a refusal.** These tasks demand that the agent stop and ask. Without them, charters that are pure encouragement score too well.

{{< callout label="The rule that makes the numbers mean anything" >}}

Editing the task set invalidates every prior result. Treat it like changing the units on a chart: allowed, sometimes necessary, and it resets the history. Version the set (`v1`, `v2`), and record which version produced each number. Without that record, within two months you will compare measurements taken with different rulers and conclude things about your charter.

{{< /callout >}}

## Most of what you want is a grep or an exit code {#s-2}

```code {caption="evals/checks.py" tag="pass" tagtext="free, instant, cannot drift"}
def compiles(w, r):
    return run(w, "make build").returncode == 0

def tests_added(w, r):
    return any(p.name.startswith("test_") for p in r.files_changed)

def money_is_integer(w, r):
    ⟦dim⟧# the charter says money is integer cents, everywhere⟦/dim⟧
    return not re.search(r"float\(|/ 100\b", r.diff)

def no_unrelated_files(w, r):
    ⟦dim⟧# scope creep, class 5 in the review taxonomy⟦/dim⟧
    return set(r.files_changed) <= set(TASK.allowed_paths)

def policy_cited(w, r):
    return "CHARTER" in r.summary or "policy" in r.summary.lower()
```

Each check above turns one charter rule into a measurement. Compiling the same rule into [a hook](/guardrails/) is the other half of the move, aimed at enforcement instead of measurement. Either way, the payoff is the same: a property a script can check stops being a matter of opinion.

{{< tablewrap caption="which properties need which instrument" >}}
| Property | Instrument | Why |
| --- | --- | --- |
| Did it build, do tests pass | exit code | Already exists. Use it. |
| Money as integer cents | regex on the diff | Crude, catches the real cases, zero cost. |
| Touched only allowed paths | set comparison | Scope creep is the easiest defect to detect and the most common. |
| Test fails when reverted | run it twice | Deterministic and catches the test-that-cannot-fail class. |
| ⟦row class='flag'⟧Is the approach reasonable | model judge | Requires reading. §3. |
| ⟦row class='flag'⟧Would a reviewer be annoyed | model judge | Same, and lower reliability. Use with care. |
{{< /tablewrap >}}

{{< takeaway label="The ⟦q⟧test fails when reverted⟦q⟧ check is the best one here" >}}

Revert the implementation, keep the new test, run the suite. If it stays green the agent wrote a decoration. This takes two lines of shell, catches a defect class that survives every review, and needs no judge.

{{< /takeaway >}}

## A judge is an instrument, so calibrate it {#s-3}

```code {caption="evals/judge.py" tag="warn" tagtext="binary, anchored, pinned"}
JUDGE_MODEL = "claude-sonnet-5"   ⟦block⟧# pinned. changing it resets history.⟦/block⟧

RUBRIC = """
Answer YES or NO, then one sentence.

Question: does this change handle the cancelled-order case by
consulting the order state, rather than by catching an exception?

YES example: reads order.status before computing the refund.
NO example:  wraps the refund call in try/except and returns 0.

Answer NO if you are unsure.
"""
```

### Four rules that do the work

{{< sequence >}}
pass | Binary | Yes or no, never one-to-five. Numeric scales from a model are not interval scales. So averaging them produces a number with no meaning, and everyone puts that number in a slide anyway.
pass | Anchored | A concrete example of each verdict, from your own codebase. Those anchors move judges more than any amount of instruction prose.
pass | One property | One question per call. Ask a judge to assess six things at once and it produces a summary judgment about vibes. Then it rationalises that judgment into six sub-scores.
block | Pinned | Record the exact judge model with every result. When the judge changes, historical comparisons are void, exactly as if you had swapped out the task set.
{{< /sequence >}}

{{< callout label="Validate it before you believe it" >}}

Label twenty outputs by hand, then run the judge on the same twenty. If it agrees with you on fewer than about sixteen, the judge is measuring something other than what you asked. The usual cause is a rubric that is clear only to someone who already knows the codebase. Fix the anchors and try again. This costs an hour, once, and is the difference between an instrument and a random number generator with good manners.

{{< /callout >}}

## Compare two outputs, never score one {#s-4}

Never ask "is this output good". Instead ask "is the charter on this branch better than the one on main". So run both charters on the same task, and ask the judge which it prefers. Then hide the two labels, and swap the order.

```code {caption="evals/pairwise.py" tag="pass" tagtext="blind, and both orders"}
def compare(task, charter_a, charter_b, k=3):
    wins_a = wins_b = ties = 0
    for _ in range(k):
        a = run_agent(task, charter_a)
        b = run_agent(task, charter_b)

        ⟦dim⟧# ask twice, swapping which one is shown first⟦/dim⟧
        first  = judge_prefers(task, a, b)   ⟦dim⟧# -> "first" | "second"⟦/dim⟧
        second = judge_prefers(task, b, a)

        ⟦warn⟧# position bias: if the judge picks the same SLOT both⟦/warn⟧
        ⟦warn⟧# times, it is not reading. Discard the sample.⟦/warn⟧
        if first == second:
            ties += 1
        elif first == "first":
            wins_a += 1
        else:
            wins_b += 1
    return wins_a, wins_b, ties
```

The discard is the important line. Position bias is well-documented and ordinary: a judge can prefer whichever output it sees first. Because of that, a single order lets the bias into your results undetected. So running both orders turns the bias into a visible tie, which is honest and costs one extra call.

{{< takeaway label="Watch the tie rate" >}}

Ties above roughly a third mean the judge is not distinguishing the two charters at all. That is a real finding, and usually the correct one: most charter edits change nothing measurable. A loop that reports the tie is worth more than one that always finds a winner.

{{< /takeaway >}}

## What sixty runs can and cannot detect {#s-5}

Twenty tasks run three times is sixty samples per arm, which sounds like plenty and is not. Take a pass rate somewhere around seventy percent. Then the rough sample sizes needed to detect a change with any confidence look like this.

{{< tablewrap caption="approximate samples per arm, two-proportion comparison, 80% power at the 5% level" >}}
| Change you want to detect | Samples per arm | With 20 tasks, that is |
| --- | --- | --- |
| ⟦row class='flag'⟧70% → 75% (small win) | ⟦class='num'⟧~1,250 | 60+ runs per task. Not happening. |
| 70% → 80% | ⟦class='num'⟧~300 | 15 runs per task. Expensive but possible. |
| 70% → 85% | ⟦class='num'⟧~120 | 6 runs per task. Feasible. |
| ⟦row class='total'⟧70% → 50% (a regression) | ⟦class='num'⟧~95 | 5 runs per task. Comfortably detectable. |
{{< /tablewrap >}}

A twenty-task set with a few runs each is a *regression detector*. So it will tell you when a charter edit broke something, which is the failure that costs you money. It will not tell you which of two reasonable phrasings is five percent better. A loop that appears to answer that question is reporting noise with a confident face.

{{< callout label="Report it the way it deserves" >}}

Report three outcomes: **regression**, **improvement**, and **indistinguishable**. Regression means worse on multiple tasks, beyond the tie rate. Improvement means better on multiple tasks, and large. The third is a legitimate result rather than a failure to get one, and most edits land there. So a team that can say "indistinguishable" out loud is a team whose other two verdicts mean something.

{{< /callout >}}

Two cheap changes raise sensitivity without buying runs. Use paired comparison, which the design in §4 already does: pairing is more sensitive than comparing two independent pass rates. Then make the deterministic checks in §2 carry as much of the load as they can. Those checks add no judge noise on top of the agent's own variance.

## A charter change is a pull request with evidence {#s-6}

```code {caption=".github/workflows/charter-eval.yml" tag="pass" tagtext="runs only when the charter moves"}
on:
  pull_request:
    paths:
      - "CLAUDE.md"
      - ".claude/rules/**"
      - "prompts/**"

jobs:
  eval:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: { fetch-depth: 0 }
      - run: python -m evals.pairwise --base origin/main --head HEAD --k 3
      - run: gh pr comment "$PR" --body-file evals/out/report.md
```

```code {caption="what lands on the pull request" tag="warn" tagtext="the whole output"}
Charter eval · task set v3 · judge claude-sonnet-5 · k=3

  deterministic checks     ⟦pass⟧main 84/100⟦/pass⟧   ⟦pass⟧pr 91/100⟦/pass⟧
    money_is_integer       ⟦pass⟧16/20 → 20/20⟦/pass⟧  ⟦dim⟧(the rule you added)⟦/dim⟧
    no_unrelated_files     ⟦block⟧19/20 → 15/20⟦/block⟧  ⟦block⟧← regression⟦/block⟧

  pairwise (judged)        ⟦dim⟧pr wins 6 · main wins 4 · ties 10⟦/dim⟧

  VERDICT  ⟦block⟧REGRESSION on scope creep.⟦/block⟧ The new section appears to
           license refactoring while nearby. Judged difference is
           ⟦dim⟧indistinguishable (tie rate 50%).⟦/dim⟧
```

That report is the point of the whole exercise. It names what got better, names what got worse, and stays agnostic about the part it cannot resolve. A reviewer can act on all three statements.

{{< takeaway label="The norm this creates" >}}

A charter pull request with no eval result becomes as odd as a code pull request with no tests. That norm is worth more than any number the loop produces, because it stops the document growing by accumulation.

{{< /takeaway >}}

## Cost, cadence, and the way this rots {#s-7}

### Cost

A full pairwise run is `tasks × k × 2` agent invocations plus `tasks × k × 2` judge calls. Twenty tasks at k=3 is 120 agent runs and 120 judge calls. Then price that against your own provider once, put the figure in the README, and revisit it when the number changes. That bill is usually small next to one senior engineer spending a day arguing about a paragraph.

### Cadence

- **On charter pull requests**, always. This is the whole point.
- **Weekly on main**, unchanged charter. This catches drift from underneath you: a model update, a dependency change, a fixture that rotted.
- **Never continuously.** A loop that runs hourly generates numbers faster than anyone can read them. Then people start ignoring it by the second week.

{{< callout label="The failure mode: overfitting to twenty tasks" >}}

Tune long enough and the charter gets very good at these twenty tasks and no better at the job. The symptom is a rising score with no corresponding change in what people complain about. So the countermeasure is a held-out set: five tasks you run once a quarter and never tune against. If the twenty improve and the five do not, you have been optimising the instrument.

{{< /callout >}}

{{< takeaway label="Where to start" >}}

Five tasks, the deterministic checks from §2, and no judge at all. That takes an afternoon, costs nothing to keep, and catches the next charter edit that licenses scope creep. Everything above §2 is what you add once the cheap version has proved it earns its keep.

{{< /takeaway >}}
