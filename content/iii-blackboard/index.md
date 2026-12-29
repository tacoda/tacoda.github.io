---
title: The Blackboard Architecture for Agents
seo_title: The Blackboard Architecture for Agents · Harness Engineering · Ian Johnson
description: A 1975 architecture that fits agents better than pipelines do. Built twice, once as iii configuration and once from scratch, with the activation condition as the load-bearing idea. By Ian Johnson.
social_title: The Blackboard Architecture for Agents
social_description: No fixed control flow. Specialists contribute when they see something they can act on , which is how agents actually decide.
twitter_description: A 1975 architecture that fits agents better than pipelines do. Built twice.
og_type: article
author: Ian Johnson
voice_register: informational
voice_english: ste
fonts: mono
styles:
- letterpress/core-diagrams.css
- letterpress/links.css
- letterpress/iii-links.css
layout: letterpress
eyebrow:
- Harness Engineering
- One workflow, three architectures
- 2 of 3 · Blackboard
headline: The oldest multi-agent architecture is the *least used*
standfirst: 'Hearsay-II solved speech understanding in 1975 with a shape almost nobody reaches for now. It pairs a shared knowledge space with knowledge sources that each declare when they are worth waking. That shape has no control flow at all: nothing calls anything. So it fits agents better than the pipeline you probably drew instead. A pipeline commits to the order of operations at design time, but an agent''s whole value is deciding at runtime.'
provenance:
- companion repo · [`github.com/tacoda/iii-blackboard`](https://github.com/tacoda/iii-blackboard)
- built twice · once as [iii](https://iii.dev) configuration, once from scratch in stdlib Python
- 'the workload · the same incident analysis all three repos run: extract claims, propose an explanation, score it, accept'
- verification · I ran every iii command shown against a live engine (0.22.0) before writing it down
- tests · `6 passed`, offline and deterministic
signals:
- swatch: warn
  term: Blackboard
  desc: The shared knowledge space, partitioned into levels. Every contribution lands here and nowhere else.
- swatch: block
  term: Activation condition
  desc: A predicate over the blackboard deciding whether a knowledge source is worth waking. The load-bearing part.
- swatch: pass
  term: Control
  desc: Which eligible knowledge source runs next. An optimization with plain code; cost control with a model in the loop.
mermaid: true
toc_label: Contents
sections:
- id: rung-0
  num: '0'
  meter:
  - 0
  - 0
  - 0
  - 0
  - 0
  meter_label: The shape
  aria_label: The shape
  title: The shape
  heading: Nothing calls anything
  thesis: A pipeline is a graph you draw. A blackboard is a space you post into. But the difference shows up the moment the work stops matching the graph.
  chips: []
- id: rung-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: On iii
  aria_label: Step 1 of 5
  title: On iii
  heading: The activation condition is already a config field
  thesis: You would expect to write the predicate that wakes a knowledge source as code. On iii it is a declarative slot on a trigger binding.
  chips: []
- id: rung-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: The mapping
  aria_label: Step 2 of 5
  title: The mapping
  heading: Hearsay-II to iii, verified
  thesis: Most of it is a rename. Two rows are not, and they are the ones to plan around.
  chips: []
- id: rung-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: From scratch
  aria_label: Step 3 of 5
  title: From scratch
  heading: Two hundred lines, and most of it isn't the blackboard
  thesis: Building a blackboard with nothing underneath shows which parts iii was handling for you.
  chips: []
- id: rung-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: What it taught
  aria_label: Step 4 of 5
  title: What it taught
  heading: Four things that only showed up because we built it twice
  thesis: Each of these was invisible from one side or the other.
  chips: []
- id: takeaway
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Takeaway
  aria_label: Takeaway
  title: Takeaway
  heading: Fifty-year-old architecture, unusually good fit
  thesis: It works because it declines to decide, at design time, what agents need to decide at runtime.
  chips: []
footer:
- '**The Blackboard Architecture for Agents**, opportunistic control. **Ian Johnson**, *Harness Engineering*.'
- Companion repo · [`github.com/tacoda/iii-blackboard`](https://github.com/tacoda/iii-blackboard)
- One workflow, three architectures · [Actors & supervision](/iii-for-otp-practitioners/) · **Blackboard** · [Event sourcing](/iii-event-sourcing/)
- 'Colour encodes the part: <span style="color:var(--gold-ink)">blackboard</span> · <span style="color:var(--brick)">activation condition</span> · <span style="color:var(--forest)">control</span>.'
---

## Nothing calls anything {#rung-0}

The blackboard is a shared, structured store, partitioned into *levels*: raw input, derived evidence, candidate hypotheses, the solution. Independent **knowledge sources** watch it. Each one declares an **activation condition**, which is a predicate over the blackboard's contents. The predicate says when that knowledge source has something to contribute. When it matches, the knowledge source becomes eligible, and a control component picks which eligible one runs. It posts its contribution, and that contribution can make others eligible.

```mermaid {caption="the loop" tag="warn" tagtext="no arrows between knowledge sources"}
flowchart TD
  subgraph bb["blackboard"]
    raw["raw"]
    evidence["evidence"]
    hypotheses["hypotheses"]
    solution["solution"]
  end
  subgraph ks["knowledge sources"]
    extract["extract"]
    propose["propose"]
    score["score"]
    accept["accept"]
  end
  control["control: run the highest-priority eligible one"]
  raw -.- c1["condition?"] -.- extract
  evidence -.- c2["condition?"] -.- propose
  hypotheses -.- c3["condition?"] -.- score
  solution -.- c4["condition?"] -.- accept
  extract --- control
  propose --- control
  score --- control
  accept --- control
  class raw,evidence,hypotheses,solution dim
  class c1,c2,c3,c4 block
  class control pass
```

{{< tablewrap caption="where each shape puts the decision" >}}
|  | Pipeline / DAG | Blackboard |
| --- | --- | --- |
| Order of operations | Decided when you draw it | Decided per step, from current state |
| Adding a capability | Rewire the graph | Add a knowledge source; nothing else changes |
| A stage with nothing to do | Runs anyway, or you branch | Its condition doesn't match. It doesn't run |
| Partial results | Usually a failed run | **Quiescence: an honest outcome** |
| ⟦row class='flag'⟧Predictability | **You know what will happen** | You know what *can* happen, not what will |
{{< /tablewrap >}}

{{< callout label="The honest case against" >}}

That last row is the real cost. A blackboard run is harder to reason about before it happens, and harder to test exhaustively. If your stages never change (intake, validate, transform, emit), a pipeline is clearer, cheaper, and easier to debug. So build the pipeline instead. When the *set* of applicable steps varies per input, reach for a blackboard. A fixed graph handles that variation worst.

{{< /callout >}}

## The activation condition is already a config field {#rung-1}

Levels are `state` scopes, and nothing needs creating: they exist on first write. A knowledge source is any function you bind to a `state` trigger. The interesting piece is `conditions`: an array on the binding, where `fp::condition` expresses the precondition as data:

```code {caption="a knowledge source" tag="block" tagtext="the precondition, as config"}
iii trigger engine::register_trigger \
  trigger_type=state function_id=promote-hypothesis \
  config='{"scope":"bb:hypotheses"}' \
  conditions='[{
    "function_id": "fp::condition",
    "config": { ⟦block⟧"path": "/new_value/confidence"⟦/block⟧,
                ⟦block⟧"op": ">"⟦/block⟧, ⟦block⟧"to": 0.8⟦/block⟧ }
  }]'
```

Operators are `==` `!=` `>` `>=` `<` `<=` `exists` `not_empty`, plus `negate`. And the predicate returns more than a boolean:

```code {caption="evaluated" tag="pass" tagtext="a decision and a reason"}
$ iii trigger fp::condition \
    event='{"new_value":{"confidence":0.9}}' \
    condition_config='{"path":"/new_value/confidence","op":">","to":0.8}'
⟦pass⟧{"decision": "allow", "reason": "`/new_value/confidence` is 0.9, expected > 0.8"}⟦/pass⟧

$ ⟦dim⟧# same condition, weaker hypothesis⟦/dim⟧
⟦warn⟧{"decision": "skip",  "reason": "`/new_value/confidence` is 0.5, expected > 0.8"}⟦/warn⟧
```

That reason string is the detail to copy. Opportunistic control is the hardest kind to debug, because there is no call stack to read. So "why didn't anything happen?" is the characteristic failure. Here every scheduling decision explains itself, and you did not have to instrument anything to get it. Classic blackboard implementations built those explanations by hand.

{{< callout label="One typo builds a blackboard where nothing ever fires" >}}

Paths are **JSON pointer**: `/new_value/confidence`, not `new_value.confidence`. A dotted path is not an error. It resolves to "nothing", the condition evaluates to `skip`, and the knowledge source never wakes. You get no exception, no warning, and no failed binding, just a system that quietly does nothing. This typo cost me a confused ten minutes, and it will cost you the same.

{{< /callout >}}

## Hearsay-II to iii, verified {#rung-2}

{{< tablewrap caption="the blackboard architecture, mapped" >}}
| Hearsay-II | iii | Status |
| --- | --- | --- |
| Blackboard, in levels | `state` scopes | config |
| Knowledge source | any registered function | config |
| **Activation condition** | `fp::condition` in `conditions[]` | config |
| Opportunistic triggering | `state` trigger, scope/key filters | config |
| Competing writes to a slot | `state::compare-and-set` | config |
| Change notification | `state:created` / `updated` / `deleted` | config |
| Explaining a decision | the condition's `reason` string | **free** |
| ⟦row class='flag'⟧Agenda / priority scheduling | `priority_field`, RabbitMQ adapter only | **gap** |
| ⟦row class='flag'⟧Quiescence detection | — | **gap** |
{{< /tablewrap >}}

The agenda gap is a deployment detail with real consequences. The builtin and redis queue adapters ignore message priority, so a single-node blackboard has an *unordered* agenda. That still runs every eligible knowledge source: you only lose control over which one runs first. So the next rung shows why that ordering is the difference between an optimization and a bill.

## Two hundred lines, and most of it isn't the blackboard {#rung-3}

The store, the knowledge sources, and the control loop are small. Everything around them takes the space: content-hash compare-and-set, a change log so the loop can tell progress from stalling, and the termination logic.

```code {caption="scratch/blackboard.py" tag="pass" tagtext="the control loop"}
def run(self) -> str:
    for step in range(self.max_steps):
        if not self.bb.empty("solution"):
            return ⟦pass⟧"solved"⟦/pass⟧

        eligible = [ks for ks in self.sources if ks.eligible(self.bb)]
        if not eligible:
            return ⟦warn⟧"quiescent"⟦/warn⟧        ⟦dim⟧# nothing applies. a real answer.⟦/dim⟧

        ks = max(eligible, key=lambda k: k.priority)
        before = len(self.bb.log)
        ks.action(self.bb)
        if len(self.bb.log) == before:
            return ⟦block⟧"stalled"⟦/block⟧          ⟦dim⟧# eligible but contributed nothing⟦/dim⟧

    return "exhausted"
```

Four outcomes, and only one of them is "solved". Those four are the honest shape of opportunistic control: **nothing calls anything, so nothing ends on its own.** Termination is a thing you build, and it looks free in the diagram.

`stalled` is the one I did not anticipate. If a knowledge source keeps its condition true but contributes nothing, control selects it forever. That repeat selection is the single way this loop livelocks. The check is three lines, and it is not optional.

```code {caption="the same run, both implementations" tag="warn" tagtext="stub model, offline"}
[0] extract-evidence   (priority 10)
[1] propose-hypothesis (priority 20)
[2] score-hypothesis   (priority 30)
[3] accept-hypothesis  (priority 40)
[4] solution present — done

outcome: ⟦pass⟧solved⟦/pass⟧
answer:  The backlog is a throughput limit, not a failure: one consumer, flat errors.
conf:    0.86
```

## Four things that only showed up because we built it twice {#rung-4}

- **The activation condition is the whole architecture.** Everything else is bookkeeping. Get the predicates wrong and a blackboard is a hash map with extra steps. So build your tests around that failure: a wrong predicate fails *silently*, because nothing fires.
- **Opportunism needs a termination story, and it is yours.** Both implementations needed an explicit quiescence check. So iii's `state::barrier` answers "wait for N contributions". But it does not answer "nothing is eligible anymore", and that second question is the one that ends a run.
- **Agent knowledge sources make the priority function load-bearing.** With deterministic knowledge sources, running them in a poor order costs microseconds. With model-backed ones it costs a model call, in dollars and seconds. So the agenda stops being an optimization and becomes the cost control. That shift is why iii's priority gap matters more than it first appears.
- **Partial results are a first-class outcome.** A pipeline that can't finish has failed. But a blackboard that reaches quiescence has told you something true: given what it holds, no knowledge source can contribute further. Because agent systems often hit the edge of what they can determine, that partial answer beats an exception.

{{< callout label="The reframe" >}}

Most teams wire agents as pipelines because that is what the tooling suggests, not because the work is pipeline-shaped. If you have ever added a branch to skip a stage with nothing to do, you have started hand-rolling activation conditions. The blackboard is what those branches become when you commit to them.

{{< /callout >}}

## Fifty-year-old architecture, unusually good fit {#takeaway}

{{< takeaway >}}

**Use a blackboard when the set of applicable steps varies per input.** Do not use one when only the content varies, because a pipeline handles that fine. Use it when you cannot name in advance which knowledge sources apply: a fixed graph handles that case worst. Agent systems hit it often.

**On iii, most of the architecture is configuration.** Levels are state scopes, knowledge sources are bound functions, activation conditions are `fp::condition` entries, and contention is `compare-and-set`. So you get self-explaining scheduling decisions for free. But you do not get an ordered agenda without RabbitMQ, and you do not get quiescence detection at all.

**Build the termination logic first.** It looks free in the diagram, and it is absent from both substrates. It decides whether your system stops or spins. Everything else is as easy as it looks.

{{< /takeaway >}}

The companion repo has both implementations side by side. It also has a demo that walks the activation conditions flipping between `allow` and `skip` against a live engine. Those six tests are offline and deterministic. Read `test_quiescence_when_nothing_eligible` first, because that outcome is the whole architecture in one assertion.
