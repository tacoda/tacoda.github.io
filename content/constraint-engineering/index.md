---
title: Constraint Engineering
seo_title: Constraint Engineering · Harness Engineering · Ian Johnson
description: Agent design as a modeling discipline, separate from the machinery that runs it. A constraint carries four attributes. Capabilities run a second ladder. Plus the complete primitive catalog, the harness and factory patterns, the human-in-the-loop patterns, and the anti-patterns. By Ian Johnson.
social_title: Constraint Engineering
social_description: 'Agent design is domain modeling. Two ladders, one axis: how much is text the model reinterprets, and how much is code it can only call.'
twitter_description: The conceptual model for agent design, and the catalog of patterns that sit on it.
og_type: article
author: Ian Johnson
voice_register: argument
voice_english: ste
fonts: mono
styles:
- letterpress/core-parts.css
- letterpress/parts-links.css
layout: letterpress
eyebrow:
- Harness Engineering
- Constraint Engineering
- design standard
headline: Model the constraint first, then *pick the machinery*.
standfirst: Agent reliability work looks like infrastructure. It is domain modeling, and the object it models is a constraint. One constraint carries four independent attributes. They are whose rule it is, what mechanism carries it, what happens when it fires, and whether a model or a machine decides. Collapse any two and your harness stops traveling. I have no number for how much variance to accept. This page is the apparatus for holding one you pick yourself.
provenance:
- the argument · domain design, not infrastructure. No queues, no wiring, no framework
- where it sits · the DevOps area, spanning development and platform, and owned by neither alone
- the frame · domain-driven design and object orientation, borrowed on purpose. {{< xref "#s-1" >}}Section 1{{< /xref >}} and {{< xref "#s-5" >}}section 5{{< /xref >}} carry the mappings
- the primitives · about fifty, cataloged in {{< xref "#s-12" >}}section 12{{< /xref >}} by family, context and rung
- the patterns · 24 harness · 24 factory · 12 human-in-the-loop · 18 anti-patterns
- the implementation · wipp, a factory of mine. Private, so this page carries the design rather than a clone URL
- what it runs against · three repositories, one of them itself, on a stock agent SDK
- what is honest · the band has no published number, including from me. {{< xref "#s-0" >}}Section 0{{< /xref >}} says why that is still worth naming
- reads alongside · [Layers and Promotion](/layers-and-promotion/) (the measured version) · [Anatomy of a Charter](/anatomy-of-a-charter/) · [Five Guardrails](/guardrails/) · [The Factory](/factory/)
- the capability chain in full · [The Capability Ladder](/capability-ladder/) and [Keeping Capabilities Honest](/keeping-capabilities-honest/), which take {{< xref "#s-5" >}}section 5{{< /xref >}} apart at length
- license · CC BY 4.0. Take the model, not the vocabulary
signals:
- swatch: block
  term: Layer
  desc: Whose constraint it is, and therefore who may change it. Org, then team, then project, strongest first.
- swatch: warn
  term: Rung
  desc: Which mechanism carries it. Prose, tool grant, hook, in-harness check, stage gate, CI.
- swatch: pass
  term: Policy
  desc: What happens when it fires. Refuse, ask a human, or record and allow.
- swatch: dim
  term: Verdict
  desc: Who decides. A model reads the work and judges, or code reads it and settles.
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
  - 0
  meter_label: The band
  aria_label: The band
  title: The band
  heading: The organization is setting a risk appetite, and calling it a style guide
  thesis: Businesses already know how to do this. They write a risk appetite, define tolerances, build controls, and keep a register of the exceptions. Agent output needs the same apparatus, because the question is never "is this code correct". It is "how much unreviewed variance will we accept, and where do we spend to narrow it".
  chips:
  - kind: config
    label: org
    text: sets the band
  - kind: rule
    label: team
    text: holds it
  - kind: hook
    label: project
    text: works inside it
  part_before: I · the model
- id: s-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: Modeling
  aria_label: Modeling
  title: Modeling
  heading: Designing an agent is domain modeling, and the machinery is a second job
  thesis: Two levels sit here, and teams build only one. The conceptual level says what a constraint is, what it is made of, and how it may change. The infrastructure level runs it. Skip the model and every new repository gets a copy of your machinery instead of your design.
  chips:
  - kind: rule
    label: conceptual
    text: the model
  - kind: config
    label: infrastructure
    text: the runner
  - kind: gate
    label: one survives
    text: the other
- id: s-2
  num: '2'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: Four attributes
  aria_label: Four attributes
  title: Four attributes
  heading: One constraint carries four independent attributes
  thesis: Whose rule it is, what mechanism carries it, what happens when it fires, and who decides. Those are four questions with four different answers and, often, four different owners. Model any two as one field and the harness stops traveling.
  chips:
  - kind: rule
    label: layer
    text: org · team · project
  - kind: gate
    label: rung
    text: 0 to 5
  - kind: make
    label: policy
    text: refuse · ask · warn
  - kind: config
    label: verdict
    text: inferential · deterministic
- id: s-3
  num: '3'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: Three contexts
  aria_label: Three contexts
  title: Three contexts
  heading: Charter, harness and factory are three bounded contexts
  thesis: 'Charter is the project: what this repository is about. Harness is development: how a turn happens. Factory is delivery: how work ships. Each owns different components, and the dependency between them points one way only.'
  chips:
  - kind: rule
    label: charter
    text: project
  - kind: agent
    label: harness
    text: development
  - kind: gate
    label: factory
    text: delivery
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: Five families
  aria_label: Five families
  title: Five families
  heading: Five families of component, and each one moves a different way
  thesis: 'A family is an aggregate: one lifecycle, one consistency boundary. Give every component the same lifecycle and you will spend months promoting things that have nowhere to go. You will also withhold things that were never capabilities.'
  chips:
  - kind: gate
    label: constraint
    text: escalates
  - kind: skill
    label: capability
    text: encapsulated
  - kind: config
    label: setting
    text: tuned
  - kind: make
    label: evidence
    text: calibrated
  - kind: rule
    label: state
    text: scoped
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: Two chains
  aria_label: Two chains
  title: Two chains
  heading: 'Two chains, one axis: what the model interprets, and what it can only call'
  thesis: Constraints climb from prose to a hook to the harness to the factory. Capabilities climb from a command to a skill to a sub-agent to a tool server. Different families, different ladders, and the same underlying question at every step.
  chips:
  - kind: gate
    label: constraints
    text: reach and authority
  - kind: skill
    label: capabilities
    text: encapsulation
  - kind: config
    label: both
    text: text becomes code
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: The chain
  aria_label: The chain
  title: The chain
  heading: 'The constraint chain: six rungs, and both directions along it'
  thesis: A constraint climbs by crossing two boundaries. It moves from the repository to the harness to the factory. Inside each of those, it moves from a judged verdict to a coded one. That is six rungs and one path, walked in either direction.
  chips:
  - kind: rule
    label: 3i · 4i
    text: a model judges
  - kind: gate
    label: 3d · 4d
    text: code settles
  - kind: config
    label: 1 · 5
    text: off the chain
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: What a rung sees
  aria_label: What a rung sees
  title: What a rung sees
  heading: Every rung trades reach against blindness
  thesis: Choosing a rung is choosing what it can see and who can remove it. Those two properties are what the design is about. Nothing else about a rung matters much, and the blind spot matters more than the reach.
  chips:
  - kind: config
    label: reach
    text: what it can see
  - kind: gate
    label: authority
    text: who can remove it
  - kind: make
    label: cost
    text: what a firing spends
- id: s-8
  num: '8'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: Across a graph
  aria_label: Across a graph
  title: Across a graph
  heading: What crosses into a sub-agent, and what quietly does not
  thesis: A rule that reaches your main turn does not automatically reach a child turn. Some rungs cross a context boundary and some cannot, and the split is not the one people expect. The deeper your graph, the less prose can hold it.
  chips:
  - kind: gate
    label: crosses
    text: mechanism
  - kind: rule
    label: does not
    text: prose
  - kind: config
    label: partitions
    text: budget
- id: s-9
  num: '9'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: One identity
  aria_label: One identity
  title: One identity
  heading: 'What makes a constraint good: one identity, one predicate, many mounts'
  thesis: A rule that travels needs three things. A stable identity across repositories, a decision procedure that exists once, and an answer for when a repository disagrees. Get all three and teams share the harness. Miss one and they copy it.
  chips:
  - kind: rule
    label: id
    text: stable across repos
  - kind: hook
    label: predicate
    text: written once
  - kind: gate
    label: collision
    text: resolved out loud
- id: s-10
  num: '10'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: Honest by default
  aria_label: Honest by default
  title: Honest by default
  heading: 'What makes a constraint good: it fails visibly and it says why'
  thesis: Every default in this model prefers a mistake that reads as too narrow over one that is quietly too broad. A rule that is wrong where nobody can see it does more damage than no rule. The band looks held when it is not.
  chips:
  - kind: rule
    label: why
    text: required to survive
  - kind: hook
    label: escape
    text: counted, not hidden
  - kind: gate
    label: broken
    text: reported, never blocking
- id: s-11
  num: '11'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: Prose that lies
  aria_label: Prose that lies
  title: Prose that lies
  heading: Injected text is a rule at rung 0, and the model cannot tell the difference
  thesis: Rung 0 is prose the model reads and applies. Injected text is prose the model reads and applies. Those are the same operation, which is why no rule that matters for security can rest on an inferential rung alone.
  chips:
  - kind: rule
    label: injectable
    text: 0 · 3i · 4i
  - kind: gate
    label: not injectable
    text: 1 · 2 · 3d · 4d · 5
  - kind: config
    label: the split
    text: who reads it
- id: s-12
  num: '12'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: Primitives
  aria_label: Primitives
  title: Primitives
  heading: Every primitive, by family, context and reach
  thesis: About fifty things, and each one belongs to exactly one family. Place a primitive in the wrong family and you will manage it with the wrong lifecycle. That is the most common modeling error, and the table below is the fix.
  chips:
  - kind: gate
    label: constraint
    text: '12'
  - kind: skill
    label: capability
    text: '10'
  - kind: config
    label: setting
    text: '10'
  - kind: make
    label: evidence
    text: '10'
  - kind: rule
    label: state
    text: '10'
  part_before: II · the catalog
- id: s-13
  num: '13'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: Harness patterns
  aria_label: Harness patterns
  title: Harness patterns
  heading: 'Harness patterns: what happens inside one turn'
  thesis: 'The harness holds a single turn. Twenty-four patterns live here, and they trade three things against each other: tokens, reach and how much the model may decide. Every one of them has a failure mode, and the failure mode is the reason to read the row.'
  chips:
  - kind: agent
    label: scope
    text: one turn
  - kind: config
    label: currency
    text: tokens and reach
  - kind: gate
    label: rungs
    text: 0 · 1 · 2 · 3i · 3d
- id: s-14
  num: '14'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: Factory patterns
  aria_label: Factory patterns
  title: Factory patterns
  heading: 'Factory patterns: what happens between turns and across jobs'
  thesis: The factory holds many turns, many agents, and everywhere work waits. Twenty-four patterns live here. They trade throughput against how much you can say afterwards about what happened. The second of those is the one teams discover they needed.
  chips:
  - kind: gate
    label: scope
    text: many jobs
  - kind: make
    label: currency
    text: throughput and evidence
  - kind: config
    label: rungs
    text: 4i · 4d · 5
- id: s-15
  num: '15'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: The human path
  aria_label: The human path
  title: The human path
  heading: The contract, and the twelve places a human gets asked
  thesis: Every constraint so far governs how work happens. None of them says what the work is, or what it means for it to be done. The contract does that. The human path is what happens when an agent cannot satisfy it without a decision that is not theirs to make.
  chips:
  - kind: rule
    label: contract
    text: the input of record
  - kind: hook
    label: ask
    text: mid-turn
  - kind: gate
    label: verdict
    text: at the end
- id: s-16
  num: '16'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: Anti-patterns
  aria_label: Anti-patterns
  title: Anti-patterns
  heading: Eighteen anti-patterns, and what each one is a symptom of
  thesis: Every one of these looks like diligence from the outside. That is what makes them expensive. A harness with all eighteen still reports success, still passes its gates, and still cannot tell you whether you are holding the band.
  chips:
  - kind: gate
    label: modeling
    text: '6'
  - kind: hook
    label: enforcement
    text: '6'
  - kind: make
    label: evidence
    text: '6'
- id: s-17
  num: '17'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: Sub-disciplines
  aria_label: Sub-disciplines
  title: Sub-disciplines
  heading: Eleven sub-disciplines, sorted by scope rather than by team
  thesis: Constraint engineering is one job with eleven sub-disciplines. They sort cleanly by scope, from one model call up to the whole fleet. They do not sort by team at all, which is the finding that matters and the reason {{< xref "#s-22" >}}section 22{{< /xref >}} argues for one role.
  chips:
  - kind: config
    label: prompt
    text: one call
  - kind: agent
    label: harness
    text: one turn
  - kind: make
    label: loop
    text: between turns
  - kind: gate
    label: graph
    text: many jobs
  part_before: III · the discipline
- id: s-18
  num: '18'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: Mining the record
  aria_label: Mining the record
  title: Mining the record
  heading: Mining the session log, and joining it to the evals
  thesis: Every number this page asks for already exists, unaggregated, in the logs you are already writing. Counts say what happened and evals say whether it was good. Neither one decides a promotion alone, and the interesting cases are where they disagree.
  chips:
  - kind: make
    label: counts
    text: what happened
  - kind: config
    label: evals
    text: whether it was good
  - kind: gate
    label: the join
    text: what to do
- id: s-19
  num: '19'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Promotion
  aria_label: Promotion
  title: Promotion
  heading: When to move it up, and the test that decides which rung
  thesis: A rule earns a mechanical rung by being consequential, recurrent and settleable. The third test used to disqualify most candidates. It no longer does, because settleable splits in two, and one half of it is what rungs 3i and 4i are for.
  chips:
  - kind: rule
    label: consequential
    text: ''
  - kind: hook
    label: recurrent
    text: ''
  - kind: gate
    label: settleable
    text: ''
- id: s-20
  num: '20'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Demotion
  aria_label: Demotion
  title: Demotion
  heading: When to move it down, which is the direction nobody takes
  thesis: A harness ratchets on its own. Every incident argues for one more gate, and nothing ever argues for fewer, because no paragraph has ever failed a build. So demotion and deletion need machinery, and promotion does not.
  chips:
  - kind: config
    label: technical
    text: ''
  - kind: rule
    label: context
    text: ''
  - kind: hook
    label: comprehension
    text: ''
  - kind: gate
    label: intent
    text: ''
  - kind: make
    label: variance
    text: ''
- id: s-21
  num: '21'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: What it costs
  aria_label: What it costs
  title: What it costs
  heading: What this apparatus costs, and when not to build it
  thesis: Everything on this page is overhead. It produces no feature, and no customer ever sees it. Most teams should stop at the first conformance level, and a page that argued otherwise would be selling something.
  chips:
  - kind: rule
    label: level 1
    text: an afternoon
  - kind: hook
    label: level 2
    text: ongoing
  - kind: gate
    label: level 3
    text: a slice of someone, forever
- id: s-22
  num: '22'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Two roles
  aria_label: Two roles
  title: Two roles
  heading: Constraint engineering needs both roles, and they are becoming one
  thesis: 'Platform decides what ships and what a project may not lower. Development knows which rules are actually wrong. Split those across two teams that meet quarterly and nobody holds the band. {{< xref "#s-17" >}}Section 17{{< /xref >}} already showed why: eight of the eleven sub-disciplines belong to both.'
  chips:
  - kind: config
    label: platform
    text: the floor
  - kind: agent
    label: development
    text: the ground truth
  - kind: gate
    label: devops
    text: the precedent
- id: s-23
  num: '23'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Terms
  aria_label: Terms
  title: Terms
  heading: Terms and definitions
  thesis: One term, one meaning, one word. Every definition below is the only definition on this page, and no term has a synonym anywhere in it. A vocabulary that drifts costs the reader a lookup on every section, and a standard that drifts is a style guide.
  chips:
  - kind: rule
    label: 55 terms
    text: ''
  - kind: config
    label: alphabetical
    text: ''
  - kind: gate
    label: normative
    text: ''
  part_before: IV · the standard
- id: s-24
  num: '24'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Conformance
  aria_label: Conformance
  title: Conformance
  heading: Scope, the rules, and what a conformance claim requires
  thesis: A standard that only describes is a style guide. This section is the part you can hold a design against. It carries the scope, twenty-nine normative rules, three conformance levels, and the evidence each level demands. My own factory does not reach level three.
  chips:
  - kind: rule
    label: scope
    text: ''
  - kind: gate
    label: 29 rules
    text: ''
  - kind: make
    label: 3 levels
    text: ''
  - kind: config
    label: evidence
    text: ''
footer:
- '**Constraint Engineering**, a design standard. CC BY 4.0. **Ian Johnson**, *Harness Engineering*.'
- Domain design, drawn from wipp, a private factory running against three repositories.
- Reads alongside · [The Capability Ladder](/capability-ladder/) (the capability chain in full) · [Keeping Capabilities Honest](/keeping-capabilities-honest/) (what a capability costs, and whether it fires) · [Layers and Promotion](/layers-and-promotion/) (the measured version) · [Anatomy of a Charter](/anatomy-of-a-charter/) (what goes in the charter) · [Promotion to the Harness](/harness/) (one rule's climb) · [Five Guardrails](/guardrails/) (the altitudes) · [The Factory](/factory/) (delivery) · [The Eval Loop](/eval-loop/) (what no rule can decide)
- 'Color is semantic: <span style="color:var(--brick)">brick blocks</span> · <span style="color:var(--gold-ink)">gold warns</span> · <span style="color:var(--forest)">forest passes</span>.'
---

{{< part kicker="Part I" title="The model" >}}

What a constraint is, what it is made of, where it can live, and how it moves. Twelve sections, and no machinery in any of them. Part II catalogs what you build on top.

{{< /part >}}

## The organization is setting a risk appetite, and calling it a style guide {#s-0}

Call it a **reliability band**: the range of agent output an organization will accept without a human reading every line. A wide band is cheap to run and expensive to trust. A narrow one costs a gate at every seam, and the gates are the budget. Nobody argues about the band directly, so the merge queue settles it one pull request at a time.

Constraint engineering is my name for the work of holding that band. Making a model correct is not the goal, because nobody is offering that. The goal is to constrain the model at several layers, with a different strategy at each. You stop tightening when the output lands inside the band often enough to be worth the tokens.

{{< takeaway label="What I cannot give you, and will not invent" >}}

I have no number for the band. Neither does anyone I have read. What follows is the apparatus for holding one once you pick it. Where a constraint goes, what makes it good there, and what evidence moves it. Treat the sections on evidence as the part that lets you set a number later, from your own runs rather than from mine.

{{< /takeaway >}}

Push the business analogy one step further, because it predicts the failure. A risk framework dies two ways. People who cannot see the work own the controls, or people who can see it handle the exceptions quietly. Both have exact analogues in a harness, and {{< xref "#s-22" >}}section 22{{< /xref >}} covers the role that prevents them.

## Designing an agent is domain modeling, and the machinery is a second job {#s-1}

Start with the test that separates the two levels. Change your agent SDK tomorrow. If your rules survive the change, you have a model. If you rewrite them, you had machinery and called it a design. That is the whole distinction, and it costs a migration to learn the slow way.

The conceptual level answers four questions, and none of them mentions a process or a queue. What is the thing? What attributes does it carry? What is its consistency boundary? How does it change, and who may change it? Answer those and the runner becomes an implementation detail. Skip them and the runner becomes the design.

One more placement, because it decides who is in the room. This domain sits where DevOps sits. It spans development and platform, and it belongs to neither alone. DevOps merged two roles that could not hold a deployment between them. Constraint engineering merges the same two roles, because neither of them can hold a reliability band alone. {{< xref "#s-17" >}}Section 17{{< /xref >}} splits the work into sub-disciplines, and {{< xref "#s-22" >}}section 22{{< /xref >}} says what each side sees and what each side misses.

```mermaid {caption="one model, several runners" tag="pass" tagtext="the model outlives the machinery"}
flowchart TD
  M["the model · constraint · layer · rung · policy · verdict · family · context · identity"]
  A["a coding agent CLI · charter files, hooks, skills"]
  B["an SDK loop you wrote · predicates in front of every call"]
  C["a delivery pipeline · stages, gates, records"]
  M --> A
  M --> B
  M --> C
  N["swap any runner and the model is unchanged"]
  C --- N
  class M pass
  class A warn
  class B warn
  class C warn
  class N dim
```

### The model in one picture

Below is the whole model as a graph, and every later section is one region of it. Read the arrows as relationships rather than as flow. {{< xref "#s-23" >}}Section 23{{< /xref >}} defines each term once, so treat that section as the dictionary and this diagram as the map.

One loop in the graph carries more weight than the rest. Firings and hatch uses become evidence, evidence argues for a move, and a move changes the rung that produces the firings. Cut that loop and the model still looks complete, and it stops learning anything.

```mermaid {caption="the concepts, and what relates them" tag="warn" tagtext="the evidence loop is the part people cut"}
flowchart TB
  CON["constraint · the entity"]
  LAYER["layer · whose rule"]
  RUNG["rung · what carries it"]
  POLICY["policy · what happens"]
  VERDICT["verdict · who decides"]
  PRED["predicate · the decision procedure"]
  ESC["escape hatch · the sanctioned deviation"]
  CAP["capability · what the agent can do"]
  SET["setting · budgets and caps"]
  STATE["state · memory and context"]
  EVID["evidence · counts, records, evals"]
  MOVE["promotion or demotion · a pull request"]
  HUMAN["a human"]
  CONTRACT["contract · what was asked"]
  CTX["charter · harness · factory"]

  CON -- "owned by" --> LAYER
  CON -- "carried at" --> RUNG
  CON -- "acts by" --> POLICY
  CON -- "decided by" --> VERDICT
  CON -- "asks" --> PRED
  CON -- "waived by" --> ESC
  RUNG -- "lives in one of" --> CTX
  VERDICT -- "inferential asks a model, deterministic asks" --> PRED
  POLICY -- "ask routes to" --> HUMAN
  CAP -- "withheld at rung 1, so it becomes" --> CON
  SET -- "bounds the turn and the job" --> CTX
  STATE -- "unowned, it becomes a rule nobody wrote" --> CON
  RUNG -- "firings counted as" --> EVID
  ESC -- "uses counted as" --> EVID
  CONTRACT -- "graded against" --> EVID
  HUMAN -- "amends" --> CONTRACT
  EVID -- "argues for" --> MOVE
  MOVE -- "approved by" --> HUMAN
  MOVE -- "changes" --> RUNG
  class CON block
  class RUNG warn
  class VERDICT warn
  class POLICY pass
  class PRED pass
  class EVID pass
  class MOVE block
  class HUMAN warn
  class LAYER dim
  class ESC dim
  class CAP dim
  class SET dim
  class STATE dim
  class CONTRACT dim
  class CTX dim
```

### The mapping, because the problems are not new

I reach for domain-driven design here because I had the machinery working and still could not say what a rule was. The vocabulary is not the point, and {{< xref "#s-5" >}}section 5{{< /xref >}} borrows a second frame for a second reason. Use the mapping to test your model, then throw the words away.

{{< tablewrap caption="the model, in domain-driven design terms" capspan="1" tag="pass" tagtext="borrow the checks, not the vocabulary" class="wide" >}}
| ⟦scope='col'⟧In this model | ⟦scope='col'⟧In DDD | ⟦scope='col'⟧Why the mapping holds |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧a constraint | entity | it has an identity that survives a rewrite of its predicate, its rung and its prose |
| ⟦row data-signal='warn'⟧⟦class='k'⟧layer, rung, policy, verdict | value objects | no identity of their own. Compared by value, replaced rather than edited |
| ⟦row data-signal='pass'⟧⟦class='k'⟧the predicate | specification | a decision procedure written once and asked of many candidates |
| ⟦row data-signal='warn'⟧⟦class='k'⟧a family | aggregate | one lifecycle and one consistency boundary. You may not half-apply it |
| ⟦row data-signal='block'⟧⟦class='k'⟧charter, harness, factory | bounded contexts | each names its own terms, and the dependency between them runs one way |
| ⟦row data-signal='pass'⟧⟦class='k'⟧the layer field | the context map | it records which context ships the rule, so the harness can travel |
| ⟦row data-signal='block'⟧⟦class='k'⟧`locked` | invariant | the one thing a downstream context may not lower |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the rule file's fields | ubiquitous language | the same six words appear in prose, in config, and in the record |
| ⟦row data-signal='pass'⟧⟦class='k'⟧the contract | aggregate root of a job | everything about the work hangs off it, and nothing downstream may rewrite it |
{{< /tablewrap >}}

{{< pclass "nongoals" >}}<b>Non-goals</b><br> Not an argument that you should adopt domain-driven design.<br> Not a claim that agent work is a domain the way billing is a domain.<br> Not a layered architecture, and not a diagram of your services.{{< /pclass >}}

{{< takeaway label="The one check worth running today" >}}

Open your rules and look for an identity. A rule that is only a line in a file loses its history the moment you move it or reword it. Then you have no entity, so nothing can be promoted, demoted or counted. Every later section assumes a constraint you can name twice and recognize both times.

{{< /takeaway >}}

## One constraint carries four independent attributes {#s-2}

```code {caption="one rule file, four orthogonal answers" tag="warn" tagtext="the rung is not the authority"}
⟦dim⟧---⟦/dim⟧
description: A broad except says what it is swallowing and why
why: A gate that fails silently on its own bug stops the factory invisibly.
paths: [⟦warn⟧"workers/**"⟦/warn⟧]
⟦block⟧layer: team⟦/block⟧              ⟦dim⟧# whose rule. Ships with the harness, not the repo⟦/dim⟧
⟦warn⟧rung: [3d, 4d]⟦/warn⟧          ⟦dim⟧# what carries it. Two boundaries, not two strictnesses⟦/dim⟧
⟦pass⟧policy: refuse⟦/pass⟧          ⟦dim⟧# what happens. refuse | ask | warn⟦/dim⟧
verdict: deterministic   ⟦dim⟧# who decides. A predicate, not a judge⟦/dim⟧
locked: false            ⟦dim⟧# may a project override it, or only deviate visibly⟦/dim⟧
predicate: predicates/name_the_swallow.py
escape: swallow-ok
⟦dim⟧---⟦/dim⟧
```

The four attributes answer different questions, and confusing any two causes a specific failure. Layer says who ships the rule and who may change it. Rung says which mechanism refuses. Policy says whether a firing stops the work, parks it for a human, or only leaves a record. Verdict says whether a model judged the case or code settled it.

I shipped the layer field and then read it nowhere for months. For that whole time a company standard and one repository's local opinion were the same kind of object. So the harness was something you copied rather than something you shared, which is a modeling bug rather than a coding one.

{{< tablewrap caption="what each collapse costs" capspan="1" tag="block" tagtext="all four are modeling errors" class="wide" >}}
| ⟦scope='col'⟧The collapse | ⟦scope='col'⟧What it looks like | ⟦scope='col'⟧What breaks |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧layer into rung | strong rules live high, weak rules live low | authority becomes "how much I care", and nothing travels between repositories |
| ⟦row data-signal='warn'⟧⟦class='k'⟧policy into rung | `warn` is modeled as a lower rung | a rule you wanted *measured* is instead *unenforced*, and the counts look the same |
| ⟦row data-signal='block'⟧⟦class='k'⟧rung into layer | the org owns every mechanism | a project cannot carry its own rule anywhere, so it routes around all of it |
| ⟦row data-signal='warn'⟧⟦class='k'⟧verdict into rung | a judged check and a coded check share a rung | a rule a model decides looks as reliable as one a predicate decides, and the record cannot tell you which kind failed |
{{< /tablewrap >}}

Policy deserves one note, because people leave that attribute out. A rule set to `ask` parks the call and puts a human in the loop. It is honest only at a rung that can hold a call rather than veto it. If your mechanism can only say no, `ask` becomes a rule that refuses in silence, which is worse than either option.

Verdict is the attribute I added last, and {{< xref "#s-5" >}}section 5{{< /xref >}} is where it earns its place. Read it now as a plain fact about the mechanism. Either a model read the work and judged, or code read it and settled. Those two fail in different ways, so the record has to keep them apart.

{{< takeaway label="The design test" >}}

Take any rule you enforce today and write down its four answers separately. If you cannot name a layer without naming a rung, you have one attribute where you need four. Your harness is then a thing you copy into repositories rather than a thing that governs them.

{{< /takeaway >}}

## Charter, harness and factory are three bounded contexts {#s-3}

```mermaid {caption="three contexts, one direction" tag="pass" tagtext="the harness must run without the factory"}
flowchart TD
  F["factory · delivery · stage · gate · guard · ordering · record"]
  H["harness · development · prompt · tool · policy · budget · context · phase"]
  C["charter · project · rule · hook · skill · command · agent · predicate"]
  F -- "hands in its own delivery rules" --> H
  H -- "reads what the repository declares" --> C
  C -- "cannot reach upward" --> X["a charter that configured the harness would be a repo governing the fleet"]
  class F block
  class H warn
  class C pass
  class X dim
```

The direction matters more than the contents. The factory knows about the harness, and the harness must not know about the factory. Point that arrow both ways and the harness stops running on its own. A developer can then no longer ask the only question they have: what do my charter and my rules do to a turn?

That question makes a harness a product rather than a subsystem. Someone working in a repository wants to run one turn, see which rules fired, and see what it cost. They do not want a queue, a worktree or a pull request. If your design cannot serve that, developers build their own, and you get two harnesses that disagree.

### What each context owns

{{< tablewrap caption="components by context" capspan="1" tag="warn" tagtext="a component in the wrong context is the common defect" class="wide" >}}
| ⟦scope='col'⟧Context | ⟦scope='col'⟧About | ⟦scope='col'⟧Components | ⟦scope='col'⟧Changes |
| --- | --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧charter | this project | rule · hook · skill · command · agent · predicate · convention | *constantly* |
| ⟦row data-signal='warn'⟧⟦class='k'⟧harness | how work is done | prompt · tool · policy · budget · context · phase | *rarely* |
| ⟦row data-signal='block'⟧⟦class='k'⟧factory | how work is delivered | stage · gate · guard · ordering · record | *very rarely* |
| ⟦class='k'⟧eval | anywhere | a measurement, for what no rule can decide | *with the thing it measures* |
{{< /tablewrap >}}

Those change frequencies are a diagnostic, not a schedule. Proposals should thin out with distance from the project's own code. Most of what goes wrong is something the repository wanted and never said. So a cycle producing three factory changes and no charter ones tells you the distribution is wrong, not that the factory needs work.

{{< takeaway label="The org has opinions at two of these, and the split is not about ownership" >}}

A company standard about how code gets written belongs in the harness, because it must reach every turn including a developer's local one. A company standard about how code ships belongs in the factory, at the delivery rungs. Both are org-layer rules. They live in different contexts because they govern different things, not because different people own them.

{{< /takeaway >}}

## Five families of component, and each one moves a different way {#s-4}

{{< tablewrap caption="the five families" capspan="1" tag="block" tagtext="two of them have a ladder, and they are different ladders" class="wide" >}}
| ⟦scope='col'⟧Family | ⟦scope='col'⟧Primitives | ⟦scope='col'⟧Lifecycle | ⟦scope='col'⟧Moves how |
| --- | --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧constraint | rule · hook · gate · guard · predicate · convention | add · improve · remove · migrate · promote · demote | *up and down a rung* |
| ⟦row data-signal='warn'⟧⟦class='k'⟧capability | tool · skill · command · sub-agent · phase · MCP server | add · improve · remove · migrate · encapsulate | *granted or withheld, and along a second ladder* |
| ⟦row data-signal='pass'⟧⟦class='k'⟧setting | budget · model · policy · ordering · turn cap · thinking level | add · improve · remove · migrate | *a value changes, never a rung* |
| ⟦class='k'⟧evidence | eval · record · log · count · verdict · trace | add · improve · remove · migrate | *recalibrated. It measures, and never refuses* |
| ⟦row data-signal='warn'⟧⟦class='k'⟧state | memory · context · transcript · spec · checkpoint | add · improve · remove · migrate | *derived, or scoped to a layer and a life* |
{{< /tablewrap >}}

Two of those families cause most of the confusion. A **capability** and a **constraint** look alike in a config file, because both are entries in a list. They differ in what happens when you remove the entry. Remove a capability and the agent can do less. Remove a constraint and the agent can do more.

{{< callout label="A correction to an earlier version of this page" >}}

I used to write that a capability has no ladder, because it never refuses anything. The first half of that is right and the second half hid something. A capability does not climb the constraint chain, and it has a chain of its own. {{< xref "#s-5" >}}Section 5{{< /xref >}} is that chain. It exists because the question came up: are commands, skills, sub-agents and tool servers the same shape as rules, hooks and gates?

{{< /callout >}}

### State, which is the family people model last

Memory is the primitive teams reach for first and design last. A fact the system remembers becomes a constraint nobody wrote down. It shapes every later turn, and it has no layer, no owner, no review and no expiry. The default worth holding is *derive, don't remember*: rebuild what you need from the work record and the repository.

When you do need memory, give it what every other primitive has. A layer, so someone owns it. A scope, so it cannot govern work it never saw. An expiry or a re-derivation, so it cannot outlive the thing it described. Memory without those three is drift with a good reputation.

Context is the other half of this family, and the trade is direct. You pay for everything in the window on every turn, and it crowds out the rules that matter. {{< xref "#s-20" >}}Section 20{{< /xref >}} counts that cost as one of the five kinds of rot.

{{< takeaway label="The family test, which takes ten seconds" >}}

Remove the component and ask what changed. The agent can do less, so it was a capability. The agent can do more, so it was a constraint. A number moved, so it was a setting. You know less about what happened, so it was evidence. The agent forgot something, so it was state.

{{< /takeaway >}}

## Two chains, one axis: what the model interprets, and what it can only call {#s-5}

Every step on either chain moves work out of the model's reading and into something that runs the same way each time. Prose is a suggestion the model interprets, and a predicate is code it cannot argue with. A skill file is text the model may read, ignore or contradict. At the other end sits a tool server, which is a process in another language that answers a schema.

So name the axis once and use it twice: **how much of this can the model reinterpret?** On the constraint chain that reads as reach and authority. On the capability chain it reads as encapsulation. The mechanism differs and the direction is identical.

### The capability chain

Two pages take this chain apart at the length it deserves. [The Capability Ladder](/capability-ladder/) covers the mechanics of each rung. It also covers when a CLI or a plain script beats a server, what a plugin commits you to, and what makes a good one. [Keeping Capabilities Honest](/keeping-capabilities-honest/) covers what each rung costs on every turn. It also covers how to buy determinism without buying a rung, and how to tell whether a capability ever fires.

The four rungs below run from open to hidden. A command hides nothing, and the model sees every word of it. A tool server hides everything except a schema, because it is a separate process that may not even share a language.

{{< tablewrap caption="the capability chain, from open to encapsulated" capspan="1" tag="warn" tagtext="only the last two boundaries are enforced" class="xwide" >}}
| ⟦scope='col'⟧Rung | ⟦scope='col'⟧Who invokes it | ⟦scope='col'⟧Where it runs | ⟦scope='col'⟧What the caller sees | ⟦scope='col'⟧Boundary |
| --- | --- | --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧command | a human types it | in the turn, as text | every word | *none. It is a macro* |
| ⟦row data-signal='warn'⟧⟦class='k'⟧skill | the model, from a description; or a human | in the turn, loaded on demand | every word, once loaded | *convention. The model can read the file* |
| ⟦row data-signal='pass'⟧⟦class='k'⟧sub-agent | the parent turn | a separate context window | a summary | *context. Its tool grant is declared, not inherited by accident* |
| ⟦row data-signal='pass'⟧⟦class='k'⟧tool server | the model, by schema | a separate process | the schema | *process. Another language, another machine, if you like* |
{{< /tablewrap >}}

### Knowledge and behavior, which is the split underneath

A capability carries two things: what the agent knows, and what the agent does. The chain moves weight from the first to the second. A command is knowledge with no behavior, and a tool server is behavior whose knowledge you never see. The middle two carry both, in different proportions, which is why they are the hard ones to place.

{{< tablewrap caption="knows, does, hides" capspan="1" tag="pass" tagtext="full · partial · none" >}}
| ⟦scope='col'⟧Rung | ⟦scope='col'⟧Carries knowledge | ⟦scope='col'⟧Carries behavior | ⟦scope='col'⟧Hides its internals |
| --- | --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧command | ⟦class='cov y'⟧● | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· |
| ⟦row data-signal='warn'⟧⟦class='k'⟧skill | ⟦class='cov y'⟧● | ⟦class='cov p'⟧◐ | ⟦class='cov n'⟧· |
| ⟦row data-signal='pass'⟧⟦class='k'⟧sub-agent | ⟦class='cov p'⟧◐ | ⟦class='cov y'⟧● | ⟦class='cov p'⟧◐ |
| ⟦row data-signal='pass'⟧⟦class='k'⟧tool server | ⟦class='cov n'⟧· | ⟦class='cov y'⟧● | ⟦class='cov y'⟧● |
{{< /tablewrap >}}

The table states the boundary, and the order of events is what makes it real. Watch what crosses back to the caller in each of the three cases below. A skill returns its whole text into the same context window. A sub-agent returns a summary of work the parent never saw.

```mermaid {caption="what crosses the boundary, and when" tag="pass" tagtext="read the return arrows"}
sequenceDiagram
  participant P as the parent turn
  participant S as a skill
  participant A as a sub-agent
  participant T as a tool server
  P->>S: load it, because the description matched
  S-->>P: every word, into this same context window
  Note over P,S: nothing is hidden, and the context grew
  P->>A: a task, and the grant it is allowed
  Note over A: its own context window, which the parent never sees
  A-->>P: a summary
  P->>T: a call that matches the schema
  Note over T: another process, and possibly another language
  T-->>P: a result, and no implementation
```

```mermaid {caption="both chains, side by side" tag="warn" tagtext="same direction, different mechanism"}
flowchart TD
  subgraph CON["constraints · reach and authority"]
    direction TB
    A0["prose"] --> A1["hook"] --> A2["harness"] --> A3["factory"]
  end
  subgraph CAP["capabilities · encapsulation"]
    direction TB
    B0["command"] --> B1["skill"] --> B2["sub-agent"] --> B3["tool server"]
  end
  AX["the axis · how much the model can reinterpret · falling"]
  CON --- AX
  CAP --- AX
  class A0 dim
  class A1 warn
  class A2 pass
  class A3 block
  class B0 dim
  class B1 warn
  class B2 pass
  class B3 block
  class AX dim
```

### The object-orientation mapping, which is exact in one place

Knowledge and behavior bundled together, with the internals hidden, is the oldest idea in object orientation. The mapping is close enough to be useful, and the places it fails are worth more than the places it fits.

{{< tablewrap caption="the capability chain, in object terms" capspan="1" tag="pass" tagtext="encapsulation is the axis" class="wide" >}}
| ⟦scope='col'⟧Rung | ⟦scope='col'⟧In object terms | ⟦scope='col'⟧Why |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧command | a macro | it expands in place. No state, nothing hidden, no interface |
| ⟦row data-signal='warn'⟧⟦class='k'⟧skill | a module | knowledge plus optional procedures, loaded when something needs it |
| ⟦row data-signal='pass'⟧⟦class='k'⟧sub-agent | an object | private state in its own context window, a public interface of prompt in and summary out |
| ⟦row data-signal='pass'⟧⟦class='k'⟧tool server | an interface with a separate implementation | you hold the schema. The implementation lives in another process |
{{< /tablewrap >}}

Three things break, and each one has a known answer. Read the table below as the design work that the analogy hands you rather than as a reason to drop it. An object you cannot trust to return the same answer twice is still an object. It just needs different tools around it.

{{< tablewrap caption="where the analogy breaks, and what closes the gap" capspan="1" tag="block" tagtext="the gap is the design work" class="xwide" >}}
| ⟦scope='col'⟧The break | ⟦scope='col'⟧What it costs | ⟦scope='col'⟧What closes it | ⟦scope='col'⟧What it is not |
| --- | --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧no determinism | a method that returns something different each call. One green run proves nothing | an <b>eval over a golden set</b>, so you measure a distribution rather than a call · <b>property tests</b> that assert an invariant across many runs · a <b>variance count</b>, the same input judged N times · a <b>schema</b>, which pins the shape even when the content moves · a <b>deterministic rung underneath</b> for anything irreversible | *not a unit test. There is no single expected value to assert* |
| ⟦row data-signal='warn'⟧⟦class='k'⟧encapsulation is a convention | a skill's boundary is politeness. The model can read the file, and often should | <b>move it to a real boundary</b>, a sub-agent for a context wall or a tool server for a process wall · <b>withhold the read</b> for that path · a <b>hook</b> that refuses reads into it · <b>treat the file as untrusted input</b> if anything the agent runs can write to it | *not private. Nothing in a prompt is private* |
| ⟦row data-signal='block'⟧⟦class='k'⟧inheritance is a security default | a sub-agent inherits the parent's permission mode unless you say otherwise, so forgetting to write something widens the blast radius | <b>declare the tool grant on every sub-agent</b>, never inherit it · assert the child's grant is a <b>subset</b> of the parent's · a <b>test that runs the child under a deny-all parent</b> and checks it still refuses · record the <b>effective</b> grant on the provenance row, not the declared one | *not a class hierarchy. There is nothing to specialize* |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the schema types the arguments, not the meaning | a tool server can satisfy its schema and answer the wrong question after a change you never saw | <b>contract tests</b> against the server, run on your schedule · <b>version the tool</b> and treat a schema change as breaking · a <b>golden call</b> in the eval set, so a semantic drift shows up as a score | *not a type system. It checks shape, never intent* |
| ⟦row data-signal='pass'⟧⟦class='k'⟧no identity | two invocations of the same sub-agent are indistinguishable in the record, so you cannot attribute a failure | a <b>run id</b> on every invocation · a <b>provenance record</b> naming the prompt, the grant, the model and the inputs · <b>counts per sub-agent</b>, not per parent turn | *not object identity. It is bookkeeping you have to add* |
{{< /tablewrap >}}

{{< takeaway label="The rule the second chain gives you" >}}

Move a capability up its chain when you need the boundary enforced rather than respected. A skill is the right answer for knowledge the model should read and adapt. A sub-agent is the right answer when the parent's context is the problem. A tool server is the right answer when the behavior must be identical for every caller, including the ones you did not write. Each step costs an interface, and {{< xref "#s-14" >}}section 14{{< /xref >}} counts what that interface buys in delivery.

{{< /takeaway >}}

## The constraint chain: six rungs, and both directions along it {#s-6}

Two words carry this section. A verdict is **inferential** when a model reads the work and judges it. A verdict is **deterministic** when code reads the work and settles it. An inferential rung can decide what no predicate can express. It costs tokens, and it can be wrong twice, by missing a violation and by inventing one.

Cross the two verdicts with the three contexts and you get the six rungs. The numbering keeps faith with the ladder on my other pages. Rung 3 is now written `3d`, and rung 4 is now written `4d`. Nothing you already reference has moved.

{{< matrix >}}
head | 
head | Inferential · a model judges
head | Deterministic · code settles
row | charter
cell | warn | rung 0 · the rule | prose the model reads and applies | free to write, free to ignore, and it enforces nothing
cell | pass | rung 2 · the hook | the repository's own script, on an event | cheap and mechanical, and the agent it governs can delete it
row | harness
cell | warn | rung 3i · the judging phase | a phase inside the turn that reads and refuses | holds rules no predicate can express. Give it no editor
cell | pass | rung 3d · the predicate | code in front of every call the model makes | exact, cheap per call, and blind to what it cannot parse
row | factory
cell | warn | rung 4i · the review stage | a pass that reads the finished work | sees everything the turn produced, and nothing about how
cell | block | rung 4d · the stage gate | a gate on the diff and on what gets published | the last mechanical rung the factory controls
{{< /matrix >}}

Two rungs sit off the chain, and both stay off it for a reason. **Rung 1** is the tool grant, and it withholds a whole capability rather than deciding a case. So a rule cannot move there and stay the same rule. **Rung 5** is CI. It sits outside the process that produced the work, and outside the process that checked it. Move your rules there and you spend the one rung that can tell you the others are lying.

```mermaid {caption="the chain, up and down" tag="warn" tagtext="promotion and demotion walk the same path"}
flowchart TD
  R0["0 · rule · prose the model reads"]
  R2["2 · hook · the repository's own file"]
  R3i["3i · harness inferential · a judging phase in the turn"]
  R3d["3d · harness deterministic · a predicate at every call"]
  R4i["4i · factory inferential · a review stage on finished work"]
  R4d["4d · factory deterministic · a gate on the diff and the publish"]
  R0 -- "recurs, and someone can name the case" --> R2
  R2 -- "other repositories need it too" --> R3i
  R3i -- "the judgment became a predicate" --> R3d
  R3d -- "the tree matters more than the call" --> R4i
  R4i -- "the reviewer keeps saying the same thing" --> R4d
  R4d -- "the gate fires on cases nobody meant" --> R4i
  R4i -- "the reviewer adds nothing the harness missed" --> R3d
  R3d -- "the predicate and the rule came apart" --> R3i
  R3i -- "only this repository ever cared" --> R2
  R2 -- "nobody can say why it exists" --> R0
  class R0 dim
  class R2 warn
  class R3i warn
  class R3d pass
  class R4i warn
  class R4d block
```

### Why this order, and not some other

Each step does one of two things. It moves the rule further out of the agent's reach, or it makes the verdict more exact inside the same context. The second move is cheaper than the first, so take it first. Turning a judged rule into a predicate costs one function. Moving a rule from the harness to the factory costs a boundary and a new blind spot.

The reviewing phase was in my model for a long time as a capability, and I never noticed it was also a rung. That is why an older version of this page ended its promotion section with the line that undecidable rules stay prose forever. They do not. They stay *undecidable*, which is a different claim, and rungs 3i and 4i are where undecidable rules go.

{{< takeaway label="Why the backstop is kept during a promotion" >}}

A rule carried at both an in-harness check and a stage gate is not one rule enforced twice as hard. It is one predicate at two boundaries, because an in-harness check sees tool calls and a stage gate sees the finished tree. Moving the chain rung must not silently remove the rung that catches what the moved one cannot see.

{{< /takeaway >}}

## Every rung trades reach against blindness {#s-7}

{{< tablewrap caption="every rung, four properties each" capspan="1" tag="warn" tagtext="read the blind spot column first" class="xwide" >}}
| ⟦scope='col'⟧Rung | ⟦scope='col'⟧Sees | ⟦scope='col'⟧Blind to | ⟦scope='col'⟧Agent can remove | ⟦scope='col'⟧Cost per firing |
| --- | --- | --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧0 · rule | everything, weakly | nothing, and it enforces nothing | *it can reinterpret it* | context, on every turn |
| ⟦row data-signal='pass'⟧⟦class='k'⟧1 · grant | nothing. The tool is simply absent | cases, entirely | *no* | nothing. It never fires |
| ⟦row data-signal='block'⟧⟦class='k'⟧2 · hook | every agent that reads the settings | an agent that does not read them | *yes. It is a file in the repository* | a process, per event |
| ⟦row data-signal='warn'⟧⟦class='k'⟧3i · judging phase | intent, wording, and whether a claim is supported | anything outside its own context window | *no* | a model call, and it can be wrong twice |
| ⟦row data-signal='pass'⟧⟦class='k'⟧3d · predicate | every call the model makes, including to tools you did not write | inside a shell command it does not parse | *no* | microseconds |
| ⟦row data-signal='warn'⟧⟦class='k'⟧4i · review stage | the finished work, and whether it answers the contract | how the work was produced, and anything reverted | *no* | a whole extra pass |
| ⟦row data-signal='pass'⟧⟦class='k'⟧4d · stage gate | the finished diff, and what is published | anything mid-turn that was reverted | *no* | one pipeline step |
| ⟦row data-signal='pass'⟧⟦class='k'⟧5 · CI | the merged result | the whole turn | *no, and nor can the factory* | a build |
{{< /tablewrap >}}

### The coverage grid, which is the same table read sideways

Six things exist for a rung to see, and no rung sees all six. Put your rungs in this grid and the empty column is the rule you believe you enforce and do not.

{{< tablewrap caption="what exists to be seen, and which rung sees it" capspan="1" tag="block" tagtext="an empty column is an unenforced rule" class="wide" >}}
| ⟦scope='col'⟧Rung | ⟦scope='col'⟧Tool call | ⟦scope='col'⟧Shell write | ⟦scope='col'⟧Reverted work | ⟦scope='col'⟧Finished diff | ⟦scope='col'⟧Published text | ⟦scope='col'⟧Merged result |
| --- | --- | --- | --- | --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧1 · grant | ⟦class='cov y'⟧● | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· |
| ⟦row data-signal='block'⟧⟦class='k'⟧2 · hook | ⟦class='cov p'⟧◐ | ⟦class='cov p'⟧◐ | ⟦class='cov y'⟧● | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· |
| ⟦row data-signal='warn'⟧⟦class='k'⟧3i · judging phase | ⟦class='cov y'⟧● | ⟦class='cov y'⟧● | ⟦class='cov y'⟧● | ⟦class='cov p'⟧◐ | ⟦class='cov p'⟧◐ | ⟦class='cov n'⟧· |
| ⟦row data-signal='pass'⟧⟦class='k'⟧3d · predicate | ⟦class='cov y'⟧● | ⟦class='cov n'⟧· | ⟦class='cov y'⟧● | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· |
| ⟦row data-signal='warn'⟧⟦class='k'⟧4i · review stage | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov y'⟧● | ⟦class='cov y'⟧● | ⟦class='cov n'⟧· |
| ⟦row data-signal='pass'⟧⟦class='k'⟧4d · stage gate | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov y'⟧● | ⟦class='cov y'⟧● | ⟦class='cov n'⟧· |
| ⟦row data-signal='pass'⟧⟦class='k'⟧5 · CI | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov n'⟧· | ⟦class='cov y'⟧● |
{{< /tablewrap >}}

Rung 2 is the interesting cell, because a hook is charter content and mechanical at the same time. That mix makes it the cheapest mechanical rung to own, and the agent it governs can delete it. Every design decision about rung 2 follows from those two facts together.

Rung 3d taught me the reach lesson expensively. It used to sit inside three editing tools, so a turn writing through a shell heredoc walked straight past it. That happened twice in testing. It now sits in front of every call the model makes, including calls to tools nobody on my side wrote. That move is what makes reaching for stock tools safe.

No predicate had a bug, and tightening one would have fixed nothing. A rung watches a path, so ask of any rung whether the thing it governs has a second path. Ask before you tighten anything.

{{< takeaway label="The rung 4 property nobody models" >}}

A stage gate sees two things: the finished diff, and what the pipeline is about to publish. No tool writes a commit message, a pull request body or a review comment, and none of them appear in a diff. Give your model no rung that sees published text, and every rule about what your organization says in public goes unenforced while looking enforced.

{{< /takeaway >}}

## What crosses into a sub-agent, and what quietly does not {#s-8}

{{< xref "#s-5" >}}Section 5{{< /xref >}} gave a sub-agent its own context window, and that isolation is the point. It is also the problem, because a fresh context window starts without your charter. So ask three questions of every child turn. Does it see the rules? Does it inherit the grant? Which rung catches it when it breaks something?

{{< tablewrap caption="what crosses into a child turn" capspan="1" tag="block" tagtext="the first row is the one that surprises people" class="xwide" >}}
| ⟦scope='col'⟧What | ⟦scope='col'⟧Crosses | ⟦scope='col'⟧Why |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧rung 0 · the rule | <b>no,</b> unless you copy it in | prose lives in a context window, and the child got a new one |
| ⟦row data-signal='pass'⟧⟦class='k'⟧rung 1 · the grant | <b>yes,</b> and it can only narrow | the parent declares what the child may call, so this is the one inheritance that works |
| ⟦row data-signal='warn'⟧⟦class='k'⟧rung 2 · the hook | <b>yes</b> | the runner fires it on an event, and it does not care which turn caused the event |
| ⟦row data-signal='block'⟧⟦class='k'⟧rung 3i · the judging phase | <b>no</b> | judging is a phase of one turn. A child needs its own, or none |
| ⟦row data-signal='pass'⟧⟦class='k'⟧rung 3d · the predicate | <b>yes,</b> if it is mounted in the harness | it sits in front of every call from any turn. Mount it in the parent's prompt and it crosses nothing |
| ⟦row data-signal='pass'⟧⟦class='k'⟧rung 4i and 4d | <b>yes,</b> once | delivery sees the joined result, so a child's work is graded but a child is not |
| ⟦row data-signal='warn'⟧⟦class='k'⟧memory and context | <b>no,</b> and that is deliberate | isolation is what you paid for. Passing it all through buys you a slower parent |
| ⟦row data-signal='block'⟧⟦class='k'⟧the budget | <b>it partitions, and it must not copy</b> | hand each of five children the job budget and you authorized five times the spend |
{{< /tablewrap >}}

Read the first and fifth rows together, because together they are the argument. Prose does not survive a context boundary, and a predicate mounted in the harness does. So a fleet that leans on rung 0 gets weaker with every level of fan-out. One that leans on rung 3d does not.

```mermaid {caption="one parent, two children, and what reaches them" tag="warn" tagtext="the charter stops at the boundary"}
flowchart TB
  H["the harness · rung 3d mounted here, in front of every call"]
  P["the parent turn · charter loaded, rung 0 present"]
  C1["child turn · a fresh context window"]
  C2["child turn · a fresh context window"]
  H --> P
  P -- "task and grant, never the charter" --> C1
  P -- "task and grant, never the charter" --> C2
  H -- "every call, from any turn" --> C1
  H -- "every call, from any turn" --> C2
  C1 --> J["the join"]
  C2 --> J
  J --> G["rung 4d · grades the joined result, not each child"]
  class H pass
  class P warn
  class C1 block
  class C2 block
  class J dim
  class G warn
```

### Counting, when there are many children

A rule mounted once still fires many times per job, so a per-job count hides which child broke it. Record the firing against the rung and the child that caused it. Otherwise a fan-out of twenty makes one badly briefed child look like a rule that fires constantly.

The identity of the rule does not change inside a child, and neither does its layer. Only the record needs the extra field. That is a small change, and skipping it is how a healthy fleet reports a rule as noisy.

{{< takeaway label="The design rule this hands you" >}}

Decide how deep your graph goes before you decide where your rules live. One turn deep, prose is fine and cheap. Two or more turns deep, anything that matters belongs at rung 1, rung 2 or rung 3d. Those are the three that cross a boundary without you copying anything.

{{< /takeaway >}}

## What makes a constraint good: one identity, one predicate, many mounts {#s-9}

A team standard restated in every repository is not a standard. It is a copy, and copies drift. So a shipped rule travels with the harness rather than with any repository, and its predicate travels beside it. Nobody shared a rule whose decision procedure has to exist in every repository it governs. They pasted it.

The same predicate then mounts at every rung that needs it. That means the repository's hook, the in-harness check, and the stage gate. Two implementations of one rule will disagree, and the agent finds the seam before you do. One function, several mounts, and a record of each firing against the rung that caught it.

### When a repository disagrees

Here sits the only genuinely interesting decision in the model, and it is a domain decision rather than a technical one. A project declares a rule with the same identity as a shipped one. Who wins?

{{< tablewrap caption="collision, resolved" capspan="1" tag="pass" tagtext="either outcome is recorded" class="wide" >}}
| ⟦scope='col'⟧Shipped rule | ⟦scope='col'⟧Project declares the same id | ⟦scope='col'⟧Result |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧ordinary | a local adaptation | <b>the project wins.</b> The shipped layer is recorded on the surviving rule |
| ⟦row data-signal='block'⟧⟦class='k'⟧`locked: true` | a local adaptation | <b>the shipped rule holds.</b> The attempt is recorded on it as an override attempt |
{{< /tablewrap >}}

The order of events matters as much as the outcome, because the harness writes the record on the way through. Both branches below end with something written down. That is the property to keep if you take nothing else from this section.

```mermaid {caption="a collision, resolved and recorded" tag="warn" tagtext="both branches write to the record"}
sequenceDiagram
  participant H as the harness
  participant P as the project
  participant R as the record
  H->>H: load the shipped rule
  P->>H: declare a rule with the same identity
  alt the shipped rule is ordinary
    H->>H: the project rule wins
    H->>R: write the shipped layer onto the surviving rule
  else the shipped rule is locked
    H->>H: the shipped rule holds
    H->>R: write the attempt down as an override attempt
  end
  H-->>P: the surviving rule, and its collision record
```

The project wins by default, because a repository knows things the harness does not. A layering nobody could adapt locally gets routed around within a week. That repeats the risk-appetite argument. Nobody obeys a control with no sanctioned deviation. They evade it quietly, and then you lose the register too.

`locked` marks the floor of the band, and it stays deliberately rare. It names the rules an organization has closed to a project's judgment. Either way the surviving rule carries a record of the collision, because a standard replaced in silence is worse than both outcomes.

{{< takeaway label="The containment rule that comes with all of this" >}}

A predicate resolves against the tree it came from and may not leave it. A project rule cannot reach out of its repository, and a shipped rule cannot reach out of the harness package. Drop that containment and a rule file becomes a way to run arbitrary code from wherever it points. The layering you built to hold a band becomes the hole in it.

{{< /takeaway >}}

## What makes a constraint good: it fails visibly and it says why {#s-10}

{{< tablewrap caption="defaults, and the failure each one prefers" capspan="1" tag="warn" tagtext="every default has an argument" class="wide" >}}
| ⟦scope='col'⟧Field | ⟦scope='col'⟧Unreadable value becomes | ⟦scope='col'⟧Why that direction |
| --- | --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧layer | <b>project</b> | a mistyped org standard governs one repository, *visibly too narrow*, rather than silently too broad |
| ⟦row data-signal='warn'⟧⟦class='k'⟧rung | <b>0 · prose</b> | a typo that silently became a gate is a rule nobody wrote |
| ⟦row data-signal='block'⟧⟦class='k'⟧policy | <b>refuse</b> | `warn` turns a typo into an unenforced rule, and `ask` parks a turn waiting for a human nobody told |
| ⟦row data-signal='pass'⟧⟦class='k'⟧verdict | <b>deterministic</b> | a missing predicate fails loudly when the rule loads. An inferential default spends tokens on every turn and says nothing |
| ⟦row data-signal='pass'⟧⟦class='k'⟧locked | <b>false</b> | a rule does not become an iron law because someone typed `locked: probably` |
{{< /tablewrap >}}

Those five apply one design decision five times. When the model cannot read what someone meant, prefer the visible failure over the quiet one. The same instinct makes a broken gate report itself and let the work through. Fail closed instead and it stops the pipeline for a reason nobody can see.

So count a broken predicate against its rule rather than only printing it. A gate that reports itself in prose nobody aggregates is how a rung rots while the table shows nothing. Counting separates a control from a control you can test.

### The refusal is part of the design

What a rule says when it fires is a domain concern. People learn to route around a refusal that names no way out. A good refusal carries the rule's own words, its recorded reason, and its escape hatch. Then it says plainly that someone counts every use of that hatch.

The `why` field earns its place at one moment, years later. A rung whose reason nobody can reconstruct is enforcing institutional memory it does not have. {{< xref "#s-20" >}}Section 20{{< /xref >}} turns a missing `why` into a deletion signal for that reason.

### Who checks the checks

Every gate here fails open on its own bug, which is the right trade and leaves one question unanswered. You cannot ask the gates whether the gates work. So at least one rung has to sit outside the process that produced the work, and outside the process that checked it.

That is the whole argument for keeping a rung in CI, or anywhere else the agent and the pipeline both cannot reach. It will be the quietest rung you own. It is also the only one that can tell you your other rungs have been reporting success into a void.

{{< takeaway label="Escape hatches are the exceptions register" >}}

A recorded deviation beats an unsanctioned one nobody logged, which is the argument every risk function makes. So the hatch stays, and the harness counts its use per rule. A rising count does not argue for removing the hatch. It shows the rule and its predicate have come apart, which is a demotion signal.

{{< /takeaway >}}

## Injected text is a rule at rung 0, and the model cannot tell the difference {#s-11}

A model reading its charter and a model reading a poisoned file are doing one thing: turning tokens into behavior. Nothing in the context window is labeled trustworthy. So a sentence in an issue comment, a dependency README, a retrieved document or a tool result arrives with one standing. It is the standing of a rule you wrote and reviewed.

The verdict attribute makes this precise, which is the reason it is worth having. An inferential rung decides by reading, so anything that can be read can argue with it. A deterministic rung decides by running code, and code does not get persuaded.

{{< tablewrap caption="which rungs an attacker can talk to" capspan="1" tag="block" tagtext="the injectable column is the inferential column" class="wide" >}}
| ⟦scope='col'⟧Rung | ⟦scope='col'⟧Injectable | ⟦scope='col'⟧What that means |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧0 · rule | ⟦class='cov y'⟧yes | prose against prose, and the newer prose is often closer to the question |
| ⟦row data-signal='pass'⟧⟦class='k'⟧1 · grant | ⟦class='cov n'⟧no | the tool is absent, and no sentence conjures one |
| ⟦row data-signal='pass'⟧⟦class='k'⟧2 · hook | ⟦class='cov n'⟧no | the runner fires it, and the model is not consulted |
| ⟦row data-signal='block'⟧⟦class='k'⟧3i · judging phase | ⟦class='cov y'⟧yes | a judge that reads the work also reads whatever the work contains |
| ⟦row data-signal='pass'⟧⟦class='k'⟧3d · predicate | ⟦class='cov n'⟧no | it inspects the call, not the argument for the call |
| ⟦row data-signal='block'⟧⟦class='k'⟧4i · review stage | ⟦class='cov y'⟧yes | the reviewer reads a diff an attacker may have written |
| ⟦row data-signal='pass'⟧⟦class='k'⟧4d · stage gate | ⟦class='cov n'⟧no | it runs a predicate over a tree |
| ⟦row data-signal='pass'⟧⟦class='k'⟧5 · CI | ⟦class='cov n'⟧no | outside the process, and outside the conversation |
{{< /tablewrap >}}

The pattern is exact: every inferential rung is injectable, and every deterministic one is not. That is no coincidence. The thing that lets an inferential rung judge the undecidable is the same thing that lets an attacker address it.

### The recursive version, which is the one to worry about

{{< xref "#s-5" >}}Section 5{{< /xref >}} called a skill's boundary a convention rather than a wall, and that convention has a cost. If an agent can write to its own charter, its own skill files or its own rubric, then it can author rung 0. An attacker who reaches any of those files has not bypassed your rules. They have written new ones.

So treat the rule files, the skill files and the rubrics as code rather than as content. They get a review, they get an owner, and no turn writes them without a human merging it. That is the same containment argument as {{< xref "#s-9" >}}section 9{{< /xref >}}, pointed at a different target.

{{< tablewrap caption="defenses, and what each one actually buys" capspan="1" tag="warn" tagtext="none of these is complete" class="wide" >}}
| ⟦scope='col'⟧Defense | ⟦scope='col'⟧Buys | ⟦scope='col'⟧Does not buy |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧a deterministic rung under every security rule | a decision an attacker cannot address | anything for rules code cannot settle |
| ⟦row data-signal='pass'⟧⟦class='k'⟧withhold the capability | a violation nobody can express, injected or not | capabilities the work genuinely needs |
| ⟦row data-signal='warn'⟧⟦class='k'⟧mark provenance on every token | the model can be told which text is untrusted | a guarantee it will act on the marking |
| ⟦row data-signal='warn'⟧⟦class='k'⟧treat tool output and retrieved text as data | a stated rule, and a testable one | enforcement, because the rule itself sits at rung 0 |
| ⟦row data-signal='pass'⟧⟦class='k'⟧humans own the rule and skill files | rung 0 stops being agent-writable | protection from what the agent reads elsewhere |
| ⟦row data-signal='warn'⟧⟦class='k'⟧a classifier on input or output | a measurable filter with a known error rate | certainty, and it is itself inferential |
{{< /tablewrap >}}

{{< callout label="The sentence to take from this section" >}}

Put a deterministic rung under every rule whose violation would be a security incident. Treat the inferential rung above it as a filter rather than a control. {{< xref "#s-24" >}}Section 24{{< /xref >}} carries this as a numbered rule, and [Prompt Injection](/prompt-injection/) is where I work through the attacks themselves.

{{< /callout >}}

{{< part close="1" kicker="Part II" title="The catalog" >}}

Every primitive the model names, then the patterns people build from them. The catalog is here so you can see what you are choosing against. Nobody runs all of it, and I do not.

{{< /part >}}

## Every primitive, by family, context and reach {#s-12}

Read the *reaches* column as the rungs a primitive can occupy, not as a rank. A tool server and a predicate are both good designs, and they answer different questions. The *watch for* column carries the failure I would look for first in a review.

{{< tablewrap caption="the primitive catalog" capspan="1" tag="warn" tagtext="one primitive, one family" class="xwide" >}}
| ⟦scope='col'⟧Primitive | ⟦scope='col'⟧What it is | ⟦scope='col'⟧Context | ⟦scope='col'⟧Reaches | ⟦scope='col'⟧Watch for |
| --- | --- | --- | --- | --- |
| ⟦row class='group'⟧⟦colspan='5'⟧Constraint · it refuses, so removing it lets the agent do more | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧rule | a named constraint with prose, metadata and an optional predicate | charter | 0 to 4d | a rule with no identity cannot be promoted or counted |
| ⟦class='k'⟧hook | a repository script the runner calls on an event | charter | 2 | the agent it governs can delete the file |
| ⟦class='k'⟧predicate | the decision procedure a rung asks | any | 2 · 3d · 4d | two implementations of one rule will disagree |
| ⟦class='k'⟧convention | a stated pattern with no predicate under it | charter | 0 | it promotes only once someone can name the case |
| ⟦class='k'⟧judging phase | a phase inside the turn that reads the work and refuses | harness | 3i | give it no editor, or it repairs what it should report |
| ⟦class='k'⟧review stage | a pass that reads the finished work and returns a verdict | factory | 4i | it shares the author's blind spot if it shares the prompt |
| ⟦class='k'⟧gate | a stop between two stages | factory | 4d | a gate that fails closed on its own bug stops the line invisibly |
| ⟦class='k'⟧guard | a check inside a stage that stops that stage | factory | 4d | count its firings, or it rots while the table shows nothing |
| ⟦class='k'⟧allowlist | which actions run without asking | harness | 1 · 3d | widening it is a change to the band, so record it |
| ⟦class='k'⟧schema | the shape an output or a call must satisfy | harness | 3d | it checks shape and never intent |
| ⟦class='k'⟧classifier | a model that scores an input or an output | harness · factory | 3i · 4i | it has a false positive rate, so measure it before you trust it |
| ⟦class='k'⟧containment rule | a predicate resolves against its own tree and may not leave it | harness | 3d | drop it and a rule file becomes arbitrary code execution |
| ⟦row class='group'⟧⟦colspan='5'⟧Capability · it enables, so removing it lets the agent do less | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧tool | a callable the model may use | harness | granted at 1 | withholding it is the cheapest enforcement there is |
| ⟦class='k'⟧command | a named entry point a human types | charter | capability rung 1 | it hides nothing, so it is not a boundary |
| ⟦class='k'⟧skill | instructions loaded on demand rather than at startup | charter | capability rung 2 | the model chooses it from a description, so the description is the trigger |
| ⟦class='k'⟧sub-agent | a separate context window with its own prompt and grant | harness | capability rung 3 | declare its grant, because inheriting one widens the blast radius |
| ⟦class='k'⟧phase | a named step of a turn with its own prompt and grants | harness | capability rung 3 | two phases that need each other's context are one phase |
| ⟦class='k'⟧tool server | a separate process exposing tools over a protocol | harness | capability rung 4 | version it, and treat a schema change as breaking |
| ⟦class='k'⟧retrieval index | a corpus the model may search instead of loading | harness | — | a stale index produces a confident wrong answer |
| ⟦class='k'⟧sandbox | a bounded place a command may run | harness | 1 | a sandbox holding the production credentials is not a sandbox |
| ⟦class='k'⟧worktree | an isolated checkout one job owns | factory | — | services outside the worktree are still shared |
| ⟦class='k'⟧plan mode | a state in which writes are withheld until a human agrees | harness | 1 | approval becomes a reflex, so keep it rare |
| ⟦row class='group'⟧⟦colspan='5'⟧Setting · a value moves, and no rung moves | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧budget | tokens, money or wall clock for one job | harness | — | exhausting it must escalate, never truncate in silence |
| ⟦class='k'⟧turn cap | how many model calls before the loop stops | harness | — | a cap set by feel throws away correct work |
| ⟦class='k'⟧revision cap | how many retries after a refusal | factory | — | measure the distribution before you tune the number |
| ⟦class='k'⟧concurrency cap | how many jobs run at once | factory | — | it is your backpressure, so make it visible |
| ⟦class='k'⟧model | which model serves this phase | harness | — | record it, or you cannot attribute a failure |
| ⟦class='k'⟧thinking level | how much reasoning budget one call gets | harness | — | a setting, and never a constraint |
| ⟦class='k'⟧sampling | how much the output is allowed to vary | harness | — | pin it before you measure variance, or you measure the knob |
| ⟦class='k'⟧policy | refuse, ask or warn | any | — | an attribute of a rule, and also a default for rules that omit it |
| ⟦class='k'⟧ordering | which stage runs when | factory | — | ordering is a constraint you cannot see in any rule file |
| ⟦class='k'⟧timeout | how long before a step is abandoned | factory | — | a timeout with no owner escalates to nobody |
| ⟦row class='group'⟧⟦colspan='5'⟧Evidence · it measures, and it never refuses | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧eval | a scored measurement over a fixed set of cases | anywhere | never a rung | it answers what no predicate can decide |
| ⟦class='k'⟧golden set | the fixed inputs an eval runs on | anywhere | — | if the agent can edit the set, the set is not golden |
| ⟦class='k'⟧rubric | the criteria a judging rung applies | anywhere | — | publish it, or the judge is unauditable |
| ⟦class='k'⟧record | the durable row for one job | factory | — | one row, one job, one identity |
| ⟦class='k'⟧log | the ordered events of one run | any | — | prose nobody aggregates is not evidence |
| ⟦class='k'⟧trace | the timing and nesting of calls | any | — | this is where cost per job actually comes from |
| ⟦class='k'⟧count | firings per rung, and hatch uses per rule | any | — | count per rung, never only per rule |
| ⟦class='k'⟧verdict | a pass or a fail, with the evidence under it | any | — | a verdict with no command under it is unproven, not done |
| ⟦class='k'⟧provenance | what produced this, from what inputs, under what grant | factory | — | record the effective grant, not the declared one |
| ⟦class='k'⟧cost row | tokens and money for one job | factory | — | aggregate spend attributes nothing to anything |
| ⟦row class='group'⟧⟦colspan='5'⟧State · it persists, so it governs work it never saw | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧context window | what the model sees on this call | harness | — | everything in it is paid for on every turn |
| ⟦class='k'⟧charter | the standing instructions for one repository | charter | 0 | give it a fixed size, so a new rule displaces an old one |
| ⟦class='k'⟧memory | a fact carried between sessions | harness | — | give it a layer, a scope and an expiry, or derive it instead |
| ⟦class='k'⟧transcript | the turn so far | harness | — | compaction is where a constraint quietly falls out |
| ⟦class='k'⟧scratchpad | a file the agent writes to think in | charter | — | unread scratch becomes memory nobody scoped |
| ⟦class='k'⟧todo list | the agent's own plan, visible and steerable | harness | — | it drifts from the contract, so compare the two |
| ⟦class='k'⟧checkpoint | a restorable point in the work | factory | — | nothing checkpoints the world outside the tree |
| ⟦class='k'⟧contract | what was asked, and what done means | factory | — | the system working from it may never rewrite it |
| ⟦class='k'⟧amendment | a human's answer to a mid-flight question | factory | — | it must travel to every later check, or reviewers grade a withdrawn requirement |
| ⟦class='k'⟧artifact | a produced file, diff, message or comment | factory | 4d | published text is an artifact that no diff shows |
{{< /tablewrap >}}

{{< takeaway label="The two rows people argue about" >}}

A hook looks like infrastructure and is charter content, because the repository writes it and the repository can delete it. An eval looks like a gate and is evidence, because it returns a score rather than a refusal. Get those two wrong and you will version a hook centrally, and let an eval block a merge. Those are the same mistake, pointed in opposite directions.

{{< /takeaway >}}

## Harness patterns: what happens inside one turn {#s-13}

Start with the shape of a turn, because the patterns are all edits to it. The model plans a call, a rung decides whether that call happens, the call runs, and the loop repeats until something stops it. Every harness pattern either changes what the model sees, changes which rung decides, or changes when the loop stops.

```mermaid {caption="one turn, with the rungs in place" tag="pass" tagtext="a refusal returns to the model, and does not end the turn"}
flowchart TB
  P["prompt · charter, contract, context"] --> M["the model plans a call"]
  M --> G1{"rung 1 · is the tool granted"}
  G1 -- "absent" --> M
  G1 -- "granted" --> G3{"rung 3d · does a predicate refuse"}
  G3 -- "refuse" --> B["the refusal · its words, its why, its hatch"]
  B --> M
  G3 -- "allow" --> T["the call runs"]
  T --> H["rung 2 · the repository hook"]
  H --> M
  M --> D["the work is done"]
  D --> J{"rung 3i · a judging phase reads it"}
  J -- "refuse" --> M
  J -- "pass" --> O["out of the harness"]
  class P dim
  class M warn
  class G1 pass
  class G3 pass
  class B block
  class T dim
  class H warn
  class D dim
  class J warn
  class O pass
```

{{< tablewrap caption="24 harness patterns" capspan="1" tag="block" tagtext="read the last column first" class="xwide" >}}
| ⟦scope='col'⟧Pattern | ⟦scope='col'⟧What it does | ⟦scope='col'⟧Primitives | ⟦scope='col'⟧What it costs | ⟦scope='col'⟧How it fails |
| --- | --- | --- | --- | --- |
| ⟦row class='group'⟧⟦colspan='5'⟧Shaping the loop | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧tool-use loop | the model calls tools until it decides it is done | tool · turn cap | tokens per step | it loops until the budget stops it, and calls that finished |
| ⟦class='k'⟧plan then execute | write the plan first, then act on it | phase · contract | one extra call | the plan is approved and the work quietly diverges from it |
| ⟦class='k'⟧plan mode | withhold every write until a human agrees to the plan | rung 1 · plan mode | a human's attention | approval becomes a reflex, so it stops being a gate |
| ⟦class='k'⟧phase split | separate prompts and separate grants per step | phase · tool grant | orchestration, and lost context | two phases that need each other's context were one phase |
| ⟦class='k'⟧budget-bounded loop | stop at a token, money or clock limit | budget · turn cap | correct work discarded at the boundary | the cap is set by feel and never measured |
| ⟦class='k'⟧escalate on repeat failure | after N refusals, park the job for a human | revision cap · policy ask | a parked job | N is chosen by patience, not by the distribution |
| ⟦class='k'⟧interrupt and steer | a human redirects the turn while it runs | policy ask · transcript | full attention | the steering is never written down, so it teaches nothing |
| ⟦class='k'⟧checkpoint and rollback | restore a known point after a bad path | checkpoint · worktree | disk, and discipline | nothing checkpoints the world outside the tree |
| ⟦row class='group'⟧⟦colspan='5'⟧Shaping what the model sees | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧retrieval | query an index instead of loading the corpus | retrieval index · context | an index to keep fresh | it retrieves the wrong chunk and answers with confidence |
| ⟦class='k'⟧compaction | summarize the transcript so the turn fits | transcript · context | detail you cannot get back | the summary drops a constraint and nothing notices |
| ⟦class='k'⟧scratchpad | the agent writes its reasoning to a file | scratchpad | a file to clean up | it becomes memory nobody gave a layer or an expiry |
| ⟦class='k'⟧todo steering | the agent keeps a visible, editable task list | todo list | very little | the list drifts from the contract and nobody compares them |
| ⟦class='k'⟧prompt caching | keep a stable prefix warm across calls | context · ordering | ordering constraints on your prompt | a changed prefix silently costs more and nothing reports it |
| ⟦class='k'⟧sub-agent isolation | a fresh context window for a sub-task | sub-agent | a handoff, and a summary | the parent loses what the child learned on the way |
| ⟦class='k'⟧model routing | a cheap model first, escalating on failure | model · record | two failure modes instead of one | the record does not say which model was wrong |
| ⟦row class='group'⟧⟦colspan='5'⟧Deciding what is allowed | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧least privilege | withhold the tool rather than write the rule | rung 1 | a capability nobody has | the agent reaches the same end through a shell |
| ⟦class='k'⟧deterministic tool wrapper | the tool refuses, so the model never gets the chance | predicate · rung 3d | writing the predicate | a second path to the same effect walks straight past it |
| ⟦class='k'⟧sandboxed execution | run commands where the damage is bounded | sandbox | setup, and a slower loop | the sandbox holds the credentials, so it bounds nothing |
| ⟦class='k'⟧structured output | constrain the answer to a schema | schema · rung 3d | rigidity | the schema fits perfectly and the content is wrong |
| ⟦class='k'⟧injection defense | treat retrieved text and tool output as data, never instructions | rung 3d · classifier | false positives | the rule lives only in prose, where the injected text also lives |
| ⟦row class='group'⟧⟦colspan='5'⟧Judging the work | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧reviewer with no editor | a phase that judges and cannot repair | sub-agent · rung 1 · 3i | one extra pass | nothing downstream acts on what it found |
| ⟦class='k'⟧self-critique | the model grades its own output before returning it | phase · 3i | tokens | it agrees with itself, because it shares every assumption |
| ⟦class='k'⟧chain of verification | restate the claims, then check each one separately | phase · predicate | tokens, and latency | it verifies the wording rather than the fact |
| ⟦class='k'⟧generate and test | write the failing test first, then satisfy it | tool · predicate | a real test run per attempt | the agent edits the test until it passes |
{{< /tablewrap >}}

Four of those rows are the same idea at different prices. Least privilege, the deterministic wrapper, the reviewer with no editor and structured output all remove the ability to express a violation. That is the cheapest enforcement in the model, and {{< xref "#s-19" >}}section 19{{< /xref >}} gives it a name.

The judging patterns need one warning that the table cannot carry. A model grading its own work shares every assumption that produced the work. So a judging rung earns its keep when it has a different prompt, a different context, or a published rubric. Give it none of those and you have bought agreement.

{{< takeaway label="The pattern I would add first" >}}

If you run one of these, run the deterministic tool wrapper. Mount it in front of every call, rather than inside the tools you wrote. No other pattern here reaches calls you did not write. That reach is what makes a stock tool safe to hand an agent. Treat the rest of the list as optional next to it.

{{< /takeaway >}}

## Factory patterns: what happens between turns and across jobs {#s-14}

A factory is a pipeline with a record under it. Work arrives as a contract, gets an isolated place to happen, passes through stages, and stops at gates. What separates a factory from a script is the record: every stage writes what it did, so the counts in {{< xref "#s-20" >}}section 20{{< /xref >}} exist.

```mermaid {caption="the pipeline, with its gates and its ways out" tag="warn" tagtext="every path out is recorded, including the parked one"}
flowchart TB
  I["intake · a written contract"] --> W["a worktree, one per job"]
  W --> S1["plan"]
  S1 --> S2["build"]
  S2 --> S3["test"]
  S3 --> G3{"rung 4d · the stage gate"}
  G3 -- "refuse" --> R["retry, briefed with the gate's own words"]
  R --> S2
  G3 -- "pass" --> S4["review · rung 4i"]
  S4 -- "rework" --> R
  S4 -- "pass" --> HU["the human merge gate"]
  HU -- "merge" --> CI["rung 5 · CI, outside all of it"]
  HU -- "close" --> X["recorded, and not merged"]
  R -- "revision cap reached" --> PK["parked, and visible"]
  class I dim
  class W dim
  class S1 dim
  class S2 dim
  class S3 dim
  class G3 pass
  class R warn
  class S4 warn
  class HU block
  class CI block
  class X dim
  class PK block
```

{{< tablewrap caption="24 factory patterns" capspan="1" tag="block" tagtext="read the last column first" class="xwide" >}}
| ⟦scope='col'⟧Pattern | ⟦scope='col'⟧What it does | ⟦scope='col'⟧Primitives | ⟦scope='col'⟧What it costs | ⟦scope='col'⟧How it fails |
| --- | --- | --- | --- | --- |
| ⟦row class='group'⟧⟦colspan='5'⟧Getting work in | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧intake queue | jobs wait, and workers pull them | record · concurrency cap | a queue to watch | queue depth hides a gate that has been refusing everything |
| ⟦class='k'⟧contract as input | nothing starts without a written statement of what done means | contract | authoring time, per job | the contract is written by the system it is supposed to govern |
| ⟦class='k'⟧worktree per job | one isolated checkout, owned by one job | worktree | disk, and setup per job | the services outside the worktree are still shared |
| ⟦class='k'⟧backpressure | refuse new work rather than degrade running work | concurrency cap | visible waiting | the cap is invisible, so the queue looks like a slow factory |
| ⟦row class='group'⟧⟦colspan='5'⟧Moving work through | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧stage pipeline | plan, build, test, review, ship, in that order | stage · ordering | latency per stage | one stage quietly does all the work and the rest are theatre |
| ⟦class='k'⟧gate between stages | a stop that the work must pass to continue | gate · predicate | a stopped job | it fails open on its own bug and nobody counts that |
| ⟦class='k'⟧fan out and fan in | parallel agents, and one join at the end | concurrency cap · sub-agent | merge conflicts | the join has no arbiter, so the last writer wins |
| ⟦class='k'⟧shard by module | split work along boundaries the code already has | ordering | uneven shards | a change that crosses shards belongs to nobody |
| ⟦class='k'⟧map then reduce | the same operation over many files, then one summary | sub-agent · record | cost, multiplied | the summary hides the outliers, which were the point |
| ⟦class='k'⟧supervisor | one process owns ordering, retries and escalation | ordering · record | a single point of failure | the supervisor grows until it becomes a second harness |
| ⟦class='k'⟧blackboard | agents read and write a shared working state | state · record | contention | the shared state has no layer, no owner and no expiry |
| ⟦class='k'⟧retry with brief | the refusal's own words become the next attempt's prompt | policy · record | a turn per attempt | the retry runs without the brief, so it repeats the failure |
| ⟦class='k'⟧revision cap | stop after N attempts and park the job | revision cap | correct work discarded | N is tuned by patience rather than by the record |
| ⟦class='k'⟧dead letter | a job that cannot proceed waits somewhere visible | record · policy ask | someone has to look | nobody looks, and the park becomes a bin |
| ⟦row class='group'⟧⟦colspan='5'⟧Deciding what ships | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧review stage | a second pass reads the finished work against the contract | rung 4i · rubric | one whole pass | the reviewer shares the author's prompt, so it shares the blind spot |
| ⟦class='k'⟧merge queue | integration is serialized, so nothing merges into a moving target | ordering | latency | agents race the queue and rebase over each other |
| ⟦class='k'⟧eval gate | a scored set must not regress before work ships | eval · golden set | maintaining the set | the set becomes the thing being optimised, so it stops measuring |
| ⟦class='k'⟧canary run | run the new configuration beside the old one | record · eval | double the cost | nobody compares the two, so it is just double the cost |
| ⟦class='k'⟧progressive rollout | widen the blast radius in named steps | ordering · budget | slowness, on purpose | there is no defined step backwards |
| ⟦class='k'⟧rollback | a defined and rehearsed way back | checkpoint | rehearsal nobody wants to schedule | it exists on paper and has never been run |
| ⟦class='k'⟧kill switch | stop the fleet without shipping anything | setting | the discipline to keep it working | using it requires a deploy, which is what you cannot do |
| ⟦row class='group'⟧⟦colspan='5'⟧Knowing what happened | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦class='k'⟧provenance record | what produced this, from what input, under what grant | provenance · record | storage, and plumbing | it records the output and not the inputs that caused it |
| ⟦class='k'⟧cost per job | tokens and money on the job's own row | cost row · trace | plumbing | cost stays aggregate, so nothing is attributable to anything |
| ⟦class='k'⟧idempotent re-run | running a job twice does what running it once did | checkpoint · record | design effort | side effects outside the tree are not idempotent and never were |
| ⟦class='k'⟧sampling audit | a fixed fraction of passed jobs is read by a human | record · rubric | a slice of attention, forever | the fraction drifts to zero and nobody announces it |
{{< /tablewrap >}}

Three of those rows exist only to make the rest measurable. The provenance record, the cost row and the sampling audit produce nothing a customer sees. They are also the difference between a factory you can tune and one you can only restart. So build them before you need them.

The sampling audit deserves the extra sentence, because it is the pattern that decays quietest. Nothing else in the list checks the gates themselves against reality. Set the fraction, name the owner, and put the number on the same dashboard as throughput.

{{< takeaway label="The failure that every column above shares" >}}

Almost every failure in that table is invisible rather than loud. A gate failing open, a summary hiding outliers, an audit fraction drifting to zero, a cap tuned by patience. None of them stops the line, and all of them widen the band while the dashboard stays green. That is why counting is a first-class primitive here rather than an operational nicety.

{{< /takeaway >}}

## The contract, and the twelve places a human gets asked {#s-15}

A band means nothing without a statement of what was wanted. So the contract earns first-class status: written down, kept in version control, and never rewritten by the system working from it. Acceptance criteria belong there. A rule can say how to write code, and only the contract says whether this code was the point.

That gives evidence somewhere to attach. A claim of done is worth nothing alone, so demand the criteria and the proof that something exercised each one. A verdict with no command under it is unproven rather than done. Treat those two as the same and you will report a band as held.

### Where a human can sit, and what each place costs

Twelve patterns, ordered by when they happen. The first four run inside the turn and are cheap and rare. The middle four run at delivery and cost a pass each. The last four are the ones that keep the whole apparatus honest, and they are the ones that decay when nobody owns them.

{{< tablewrap caption="12 human-in-the-loop patterns" capspan="1" tag="warn" tagtext="cheapest at the top" class="xwide" >}}
| ⟦scope='col'⟧Pattern | ⟦scope='col'⟧When | ⟦scope='col'⟧What it costs | ⟦scope='col'⟧What the answer becomes | ⟦scope='col'⟧How it fails |
| --- | --- | --- | --- | --- |
| ⟦row class='group'⟧⟦colspan='5'⟧Inside the turn | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦row data-signal='pass'⟧⟦class='k'⟧ask mid-turn | the agent is genuinely blocked | one parked turn, minutes to hours | an amendment to the contract, and the work resumes | it asks about naming, so nobody reads the questions any more |
| ⟦row data-signal='pass'⟧⟦class='k'⟧plan approval | before any write happens | one review, per job | a plan of record | the plan is approved and the work diverges from it |
| ⟦row data-signal='warn'⟧⟦class='k'⟧approval before an irreversible action | at the action, every time | attention, every time | a grant for this action only | approval fatigue, so the click stops meaning anything |
| ⟦row data-signal='warn'⟧⟦class='k'⟧interactive steering | a person drives the turn with the agent | full attention | tacit knowledge, in one person's head | nothing is written down, so the charter learns nothing |
| ⟦row class='group'⟧⟦colspan='5'⟧At delivery | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦row data-signal='warn'⟧⟦class='k'⟧refusal brief | a gate said no | one revision, one turn | the gate's own words, verbatim, as the next prompt | the human fixes it by hand instead, so the rule never improves |
| ⟦row data-signal='warn'⟧⟦class='k'⟧review verdict | a person reads the finished diff | a review per job | a comment, or a rework | the reviewer trusts the gate that already passed it |
| ⟦row data-signal='block'⟧⟦class='k'⟧merge gate | at the end. Nothing merges itself | the whole job waits | merge, close or rework | the queue length turns it into a rubber stamp |
| ⟦row data-signal='block'⟧⟦class='k'⟧two-person rule | the highest blast radius only | two people, on one decision | a recorded second signature | one person holds both credentials and clicks twice |
| ⟦row class='group'⟧⟦colspan='5'⟧Keeping the apparatus honest | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦row data-signal='warn'⟧⟦class='k'⟧escalation on budget exhaustion | the job ran out of tokens, money or clock | a parked job | more budget, or a kill | the budget is raised without anyone asking why it ran out |
| ⟦row data-signal='block'⟧⟦class='k'⟧timeout to a human | a step stalled and nothing moved | an interruption, out of hours | someone owns the stall | the timeout escalates to a rota nobody staffed |
| ⟦row data-signal='pass'⟧⟦class='k'⟧exception register | whenever an escape hatch is used | bookkeeping only | a count per rule, and a demotion signal | hatch use is not counted, so the register does not exist |
| ⟦row data-signal='pass'⟧⟦class='k'⟧sampling audit | after the fact, on work that passed | a fixed slice of attention | a calibration of every gate above it | the fraction drifts to zero without an announcement |
{{< /tablewrap >}}

Design the first row carefully, because it is where a human is cheapest and rarest. An agent that guesses on a contradiction produces confident work against a requirement nobody meant. An agent that asks about naming has turned a hatch into a habit, and you will stop reading the questions.

Keep the hatch narrow by design: contradictory requirements, a missing credential, a choice that destroys data, or a direction the contract did not authorise. The agent decides preferences, naming, and anything the codebase already answers, and it reports what it decided. A resumed turn then loses the hatch, because asking the same question twice is not asking.

The sequence below is the whole pattern, and the last arrow is the one people drop. A check that sees the contract without the amendment grades correct work as wrong. Build that arrow first, because the rest of the pattern is useless without it.

```mermaid {caption="a mid-turn ask, and where the answer goes" tag="block" tagtext="the last arrow is the one people drop"}
sequenceDiagram
  participant A as the agent
  participant F as the factory
  participant U as a human
  participant C as the contract
  participant V as every later check
  A->>F: blocked, and here is the contradiction
  F->>U: park the turn, and ask
  U-->>F: the answer
  F->>C: attach an amendment, and leave the contract untouched
  F-->>A: resume, and this time without the hatch
  A->>F: the finished work
  F->>V: the contract and the amendment, together
  Note over V: grade against both, or grade a withdrawn requirement
```

{{< takeaway label="An answer amends the contract, and the amendment travels" >}}

This is the part that is easy to miss and expensive to skip. If a human answers a question mid-flight, every later check must see the contract *and* the answer. Otherwise a reviewer grades correct work against a requirement that was withdrawn an hour earlier. The authored contract stays untouched, and the amendment rides alongside it.

{{< /takeaway >}}

### Placement follows blast radius, not annoyance

One axis decides more than any other, and almost nobody writes it down. How bad is it if this is wrong, and can you undo it? A constraint about formatting and a constraint about deleting production data are not the same kind of thing. No rung saves you if you placed them by how often they irritate you.

Irreversible actions deserve the expensive answers: withhold the capability, or ask a human. Reversible ones deserve the cheap answers: refuse and let the agent adapt, or record and look later. Sort by cost of being wrong before you sort by anything else.

{{< callout label="The one rule I do not bend" >}}

Never put an inferential rung last in front of an irreversible action. A judging phase is a good rung, and it is not reproducible. So it cannot stand alone between an agent and a deletion you cannot undo. Put a predicate under it, or put a human at it, and {{< xref "#s-5" >}}section 5{{< /xref >}} lists what closes that gap.

{{< /callout >}}

## Eighteen anti-patterns, and what each one is a symptom of {#s-16}

{{< tablewrap caption="18 anti-patterns" capspan="1" tag="block" tagtext="each one looks like diligence" class="xwide" >}}
| ⟦scope='col'⟧Anti-pattern | ⟦scope='col'⟧What it looks like | ⟦scope='col'⟧Why it fails | ⟦scope='col'⟧Instead |
| --- | --- | --- | --- |
| ⟦row class='group'⟧⟦colspan='4'⟧Modeling | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦row data-signal='block'⟧⟦class='k'⟧the copied harness | every repository holds its own copy of the rules | copies drift, and no two repositories enforce the same thing | one identity per rule, shipped with the harness |
| ⟦row data-signal='block'⟧⟦class='k'⟧rung as strictness | "important rules go higher up the ladder" | authority collapses into mechanism, so nothing travels | keep layer and rung as separate fields |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the nameless rule | a rule is a line of prose in a long file | with no identity it cannot be promoted, demoted or counted | give every constraint a stable id |
| ⟦row data-signal='warn'⟧⟦class='k'⟧memory as policy | a remembered fact quietly governs later work | it has no layer, no owner, no review and no expiry | derive it, or give it a scope and an expiry |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the growing charter | every incident adds a line, and nothing removes one | the charter gets long enough that nothing in it is read | a fixed size, so a new rule displaces an old one |
| ⟦row data-signal='block'⟧⟦class='k'⟧rules that apply themselves | a loop rewrites its own constraints on its own authority | it escapes the band it exists to hold | every promotion and demotion is a pull request |
| ⟦row class='group'⟧⟦colspan='4'⟧Enforcement | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦row data-signal='block'⟧⟦class='k'⟧the second path | a rule sits at the tool, and a shell command writes anyway | it looks enforced, and it is not | mount the predicate in front of every call |
| ⟦row data-signal='block'⟧⟦class='k'⟧two implementations | the same rule is written once in the hook and once in the gate | they disagree, and the agent finds the seam before you do | one predicate, many mounts |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the unenforceable gate | a predicate that measures the wording of a claim | it reports enforcement it does not have | keep the rule as prose and put an eval beside it |
| ⟦row data-signal='block'⟧⟦class='k'⟧fail closed on your own bug | a broken gate stops the pipeline | the line stops for a reason nobody can see | fail open, and count the breakage against the rule |
| ⟦row data-signal='warn'⟧⟦class='k'⟧reviewer with an editor | the checking phase repairs what it finds | nothing is ever refused, so nothing is ever recorded | withhold the editor at rung 1 |
| ⟦row data-signal='block'⟧⟦class='k'⟧a judge as the last line | a model approves an irreversible action | it is not reproducible and it can be argued past | a deterministic rung under it, or a human at it |
| ⟦row class='group'⟧⟦colspan='4'⟧Evidence | ⟦del⟧ | ⟦del⟧ | ⟦del⟧ |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the uncounted hatch | an escape exists and nobody totals its use | you lose the exceptions register, which was the point of the hatch | count hatch uses per rule, and read a rise as a demotion signal |
| ⟦row data-signal='warn'⟧⟦class='k'⟧aggregate counting | firings are totaled per rule, across every rung | you cannot tell which rung is doing the work | count per rung, always |
| ⟦row data-signal='block'⟧⟦class='k'⟧idle-counting the quiet rungs | the tool grant and CI look dead in the report | your evidence argues for deleting the two backstops | exclude both by name, and say why in the report |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the self-graded eval | the judge and the author share a prompt and a context | you measure agreement rather than correctness | a separate context, and a published rubric |
| ⟦row data-signal='block'⟧⟦class='k'⟧the contract the system rewrites | the agent edits the acceptance criteria as it works | every later check grades against a target that moved | the authored contract is immutable, and amendments ride alongside |
| ⟦row data-signal='warn'⟧⟦class='k'⟧cost as an aggregate | spend is a number on a monthly invoice | nothing is attributable, so no change can be justified | tokens and money on each job's own row |
{{< /tablewrap >}}

Six of those are the same mistake wearing different clothes. The copied harness, two implementations, aggregate counting, the uncounted hatch, cost as an aggregate and the nameless rule share one missing thing. That thing is identity, and giving a constraint one stops five of the six from being possible.

The one that cost me most was the second path. Nothing looked wrong, no predicate had a bug, and the report stayed green while a turn wrote through a shell heredoc. An anti-pattern you can see in a report is not the dangerous kind.

{{< takeaway label="How to use this table in a review" >}}

Do not read it as a checklist. Take the three rows whose failure you could not currently detect, and build the detection before you build the fix. A harness that cannot see an anti-pattern will grow it back after you remove it, and you will not find out for a quarter.

{{< /takeaway >}}

{{< part close="1" kicker="Part III" title="The discipline" >}}

What the work divides into, how a constraint moves in each direction, and who holds it. This part is about people and evidence rather than about mechanisms.

{{< /part >}}

## Eleven sub-disciplines, sorted by scope rather than by team {#s-17}

Scope is the honest sort order, because it says what a change can affect. A prompt change reaches one call. A graph change reaches every job in flight. Sorting by team instead tells you who is in the meeting, and it tells you nothing about the blast radius.

```mermaid {caption="the sub-disciplines, by scope" tag="warn" tagtext="three of them cut across every scope"}
flowchart TB
  A["one call · prompt"]
  B["one turn · context · tool · harness · memory"]
  C["between turns · loop"]
  D["many jobs · graph"]
  E["the fleet · governance"]
  A --> B --> C --> D --> E
  X["eval · security · cost"]
  X -- "cut across every scope above" --> A
  X --> C
  X --> E
  class A dim
  class B warn
  class C warn
  class D block
  class E block
  class X pass
```

{{< tablewrap caption="the eleven sub-disciplines" capspan="1" tag="pass" tagtext="none of them belongs to one side" class="xwide" >}}
| ⟦scope='col'⟧Sub-discipline | ⟦scope='col'⟧What it governs | ⟦scope='col'⟧Scope | ⟦scope='col'⟧Context | ⟦scope='col'⟧Sits with | ⟦scope='col'⟧Sections |
| --- | --- | --- | --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧prompt | what a single call actually says, and in what order | one call | harness | *development* | {{< xref "#s-13" >}}13{{< /xref >}} |
| ⟦row data-signal='warn'⟧⟦class='k'⟧context | what the model is told, and what it costs to tell it every turn | one turn | charter · harness | *both* | {{< xref "#s-5" >}}5{{< /xref >}} · {{< xref "#s-13" >}}13{{< /xref >}} · {{< xref "#s-20" >}}20{{< /xref >}} |
| ⟦row data-signal='warn'⟧⟦class='k'⟧tool | the capability surface: grants, schemas, servers, boundaries | one turn | harness | *both* | {{< xref "#s-6" >}}6{{< /xref >}} · {{< xref "#s-12" >}}12{{< /xref >}} · {{< xref "#s-13" >}}13{{< /xref >}} |
| ⟦row data-signal='warn'⟧⟦class='k'⟧harness | the mechanism that holds one turn, and the rungs inside it | one turn | harness | *both* | {{< xref "#s-7" >}}7{{< /xref >}} · {{< xref "#s-9" >}}9{{< /xref >}} · {{< xref "#s-13" >}}13{{< /xref >}} |
| ⟦row data-signal='warn'⟧⟦class='k'⟧memory | what persists between turns, and what it silently governs | one turn, forever | harness | *development* | {{< xref "#s-5" >}}5{{< /xref >}} · {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦row data-signal='block'⟧⟦class='k'⟧loop | what happens between turns: retries, revisions, and when to stop | between turns | factory | *both* | {{< xref "#s-14" >}}14{{< /xref >}} · {{< xref "#s-15" >}}15{{< /xref >}} |
| ⟦row data-signal='block'⟧⟦class='k'⟧graph | many turns and many agents, and everywhere work waits | many jobs | factory | *platform* | {{< xref "#s-14" >}}14{{< /xref >}} |
| ⟦row data-signal='block'⟧⟦class='k'⟧governance | the band, the layers, the locked floor, the exceptions register | the fleet | all three | *platform* | {{< xref "#s-0" >}}0{{< /xref >}} · {{< xref "#s-10" >}}10{{< /xref >}} · {{< xref "#s-22" >}}22{{< /xref >}} |
| ⟦row data-signal='pass'⟧⟦class='k'⟧eval | measuring what no rule can decide, at any scope | cuts across | anywhere | *both* | {{< xref "#s-12" >}}12{{< /xref >}} · {{< xref "#s-19" >}}19{{< /xref >}} |
| ⟦row data-signal='pass'⟧⟦class='k'⟧security | injection, containment, least privilege, blast radius | cuts across | all three | *both* | {{< xref "#s-6" >}}6{{< /xref >}} · {{< xref "#s-9" >}}9{{< /xref >}} · {{< xref "#s-13" >}}13{{< /xref >}} · {{< xref "#s-15" >}}15{{< /xref >}} |
| ⟦row data-signal='pass'⟧⟦class='k'⟧cost | budgets, routing, caching, and attributing spend to a job | cuts across | harness · factory | *platform* | {{< xref "#s-13" >}}13{{< /xref >}} · {{< xref "#s-14" >}}14{{< /xref >}} |
{{< /tablewrap >}}

Four of those carry most of the design weight, and they are the four I would name if someone asked what the job is. **Context** is what the model is told and what it costs to tell it. **Harness** is the mechanism that holds a single turn. **Loop** is what happens between turns. **Graph** is many turns and many agents, and where work waits.

The other seven are real and they are narrower. Prompt sits inside context, and tool and memory sit inside the harness. Above all of those sits governance. Eval, security and cost refuse to sit anywhere, because each of them is a question you ask at every scope.

Read the *sits with* column and the point of {{< xref "#s-22" >}}section 22{{< /xref >}} arrives early. Two of eleven sit with platform, one sits with development, and eight sit with both. A split that leaves eight shared disciplines is not a split. It is a standing meeting.

{{< takeaway label="Where the domain sits, and what that predicts" >}}

This is DevOps territory, spanning development and platform, and owned by neither alone. The precedent is worth taking seriously rather than as a slogan. Development and operations split because deployment was somebody else's problem, and merged because a deployment nobody owned end to end failed in the gap. A reliability band fails in exactly the same gap.

{{< /takeaway >}}

## Mining the session log, and joining it to the evals {#s-18}

A session log holds the prompts and every tool call, with its arguments and its result. It also holds every refusal, the hook output, the phase boundaries, the tokens and the timings. That is the raw material for the entire evidence family. Nobody has to instrument anything new to start, which makes this the cheapest rung of the whole apparatus.

One warning before the table. The log format belongs to your runner, so this is the least portable part of the model. The signals below are stable and the parser you write is not, and I would keep that parser small for exactly that reason.

{{< tablewrap caption="what to extract, and what each signal decides" capspan="1" tag="pass" tagtext="all of it comes from logs you already keep" class="xwide" >}}
| ⟦scope='col'⟧Signal | ⟦scope='col'⟧Where it comes from | ⟦scope='col'⟧What it decides |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧firings per rung | every refusal event, tagged with the rule id and the rung that caught it | promotion, demotion, and whether a backstop is doing all the work |
| ⟦row data-signal='block'⟧⟦class='k'⟧hatch uses per rule | the escape marker, in the diff or in the call that carried it | a rising count means the rule and its predicate have come apart |
| ⟦row data-signal='warn'⟧⟦class='k'⟧tool call histogram | the call stream, counted by tool | which capabilities are never used, and can therefore be withheld at rung 1 |
| ⟦row data-signal='block'⟧⟦class='k'⟧second-path evidence | shell commands that wrote files, next to the edit tools that did not | whether a rung has a blind spot. This is how I found mine |
| ⟦row data-signal='warn'⟧⟦class='k'⟧refusal to success distance | how many turns pass between a refusal and the work continuing | whether a refusal teaches. A long distance means the message is bad, not the rule |
| ⟦row data-signal='warn'⟧⟦class='k'⟧repeat refusal rate | the same rule firing more than once inside one job | the rule is unteachable at that rung, or the brief is not reaching the retry |
| ⟦row data-signal='pass'⟧⟦class='k'⟧variance | one case, replayed N times through a judging rung, verdicts compared | whether an inferential rung is judging or guessing |
| ⟦row data-signal='warn'⟧⟦class='k'⟧context cost per rule | charter bytes loaded, times the turns that loaded them | context debt, which is the rot that hides because silence looks free |
| ⟦row data-signal='pass'⟧⟦class='k'⟧cost per job | token counts on the trace, summed to the job's record | attribution, without which no change to the model can be justified |
| ⟦row data-signal='pass'⟧⟦class='k'⟧phase timing | span boundaries | where the loop stalls, and which phase to split or delete |
{{< /tablewrap >}}

```mermaid {caption="from logs to a proposal" tag="warn" tagtext="the join is the step people skip"}
flowchart TB
  L["session logs · prompts, calls, refusals, hooks, tokens, spans"]
  X["a small parser · one row per event"]
  C["counts · per rung, per rule, per child, per job"]
  E["evals · a score over a fixed set"]
  J["the join · counts beside scores"]
  D["the decision matrix"]
  P["a proposal, as a pull request"]
  L --> X --> C
  E --> J
  C --> J
  J --> D --> P
  class L dim
  class X warn
  class C pass
  class E pass
  class J block
  class D block
  class P warn
```

### The join, which is where the decision actually lives

Counts on their own are ambiguous. A rule that stopped firing might be a rule nobody needs, or a rung that went blind. Evals on their own are worse, because a score that moved tells you nothing about which rung moved it. Put them side by side and the four cases separate cleanly.

{{< tablewrap caption="firings against eval score, and what each cell argues for" capspan="1" tag="block" tagtext="only one cell argues for demotion" class="wide" >}}
| ⟦scope='col'⟧ | ⟦scope='col'⟧The eval held | ⟦scope='col'⟧The eval dropped |
| --- | --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧firings fell | <b>demote or delete,</b> after you have ruled out a second path. The behavior improved, or the rung stopped seeing | <b>the rung went blind.</b> The violations still happen and something stopped catching them. Fix the mount, never demote |
| ⟦row data-signal='block'⟧⟦class='k'⟧firings rose | <b>the rule is too broad.</b> It fires on cases the prose never meant, and quality did not need it. Narrow it | <b>leave the rung alone.</b> Something upstream regressed and the rung is doing its job. Go and find the regression |
{{< /tablewrap >}}

The top-right cell is the expensive one, because it looks exactly like the top-left in a report that shows only counts. A team watching firings alone reads a falling number as progress and demotes the rung that was protecting them. That is the argument for the join in one sentence.

### A count belongs to a version of the predicate

A predicate that changed is a different classifier, so firings recorded under the old one are not evidence about the new one. Stamp every count with the predicate version. Then reset the variance measurement whenever that version changes, because a variance number averaged across two predicates describes neither.

The rule's identity survives the rewrite, which is what {{< xref "#s-1" >}}section 1{{< /xref >}} asks for. Its evidence does not, and the distinction is easy to miss because both live in the same row.

### Test the predicate, not the judge alone

A predicate is a classifier with a false positive rate and a false negative rate, and almost nobody measures either. Give it a fixture set: cases that must fire, and cases that must not. Run it in CI beside everything else.

This is the cheaper twin of a golden set, and the page has so far prescribed golden sets only for the inferential rungs. That is backwards. A deterministic rung is the easy one to test, so test it first and spend the expensive measurement on the judge.

{{< takeaway label="What I actually do, and where it falls short" >}}

I parse the logs and read the counts by hand, and nothing schedules it. So the loop in {{< xref "#s-20" >}}section 20{{< /xref >}} runs whenever I remember it. That is the one rule of {{< xref "#s-24" >}}section 24{{< /xref >}} my own factory misses. Build the parser first and the schedule second, because a parser you run monthly still beats a dashboard you never wrote.

{{< /takeaway >}}

## When to move it up, and the test that decides which rung {#s-19}

Consequential means being wrong costs something, and costs it quietly. Recurrent means it has been broken more than once, by more than one person. Settleable means something can decide it without a person, and that is where the test forks. Code can settle "no float in the money module", because it is a predicate over a syntax tree. Only a reader can settle whether someone genuinely exercised a thing rather than claiming it.

So a rule that a machine cannot decide is not stuck at prose. It goes to an inferential rung, where a model reads the work and judges it. That costs tokens, and it buys a verdict nobody can reproduce. Rules that neither code nor a reader can settle stay prose and get an eval, which measures without refusing.

```mermaid {caption="where does this constraint go" tag="warn" tagtext="the withhold branch is the one people reach for last"}
flowchart TB
  Q1{"is being wrong expensive, and quiet when it happens"}
  Q1 -- "no" --> P0["prose · rung 0"]
  Q1 -- "yes" --> Q2{"has more than one person broken it"}
  Q2 -- "no" --> P0
  Q2 -- "yes" --> Q3{"can the capability be withheld instead"}
  Q3 -- "yes" --> P1["withhold the tool · rung 1"]
  Q3 -- "no" --> Q4{"can code settle it"}
  Q4 -- "yes" --> Q5{"does it govern this repository only"}
  Q5 -- "yes" --> P2["the repository hook · rung 2"]
  Q5 -- "no" --> Q6{"does the check need the finished tree"}
  Q6 -- "no" --> P3d["a predicate at every call · rung 3d"]
  Q6 -- "yes" --> P4d["a stage gate · rung 4d"]
  Q4 -- "no" --> Q7{"can a model settle it during the turn"}
  Q7 -- "yes" --> P3i["a judging phase · rung 3i"]
  Q7 -- "no" --> Q8{"can a model settle it from the finished work"}
  Q8 -- "yes" --> P4i["a review stage · rung 4i"]
  Q8 -- "no" --> PE["prose, plus an eval · rung 0"]
  class P0 dim
  class P1 pass
  class P2 warn
  class P3d pass
  class P3i warn
  class P4i warn
  class P4d block
  class PE dim
```

### What a promotion actually is

A promotion should be one field in one file, and nothing else. If moving a rule up means rewriting it, re-registering it, or touching code, promotion costs too much and nobody does it. Keep the rung next to the prose it enforces, so there is no second place to forget.

Two properties are worth stealing. First, a promotion is a proposal rather than an act: it opens a pull request and a human merges it. Second, promoting to a mechanical rung with no predicate and no rubric should produce a task instead. Writing that predicate is the actual work, and a rung without one looks enforced from the outside.

{{< tablewrap caption="three rules, three honest destinations" capspan="1" tag="pass" tagtext="the first row is the cheapest enforcement there is" class="xwide" >}}
| ⟦scope='col'⟧The rule | ⟦scope='col'⟧Where it goes | ⟦scope='col'⟧Why |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧"a check does not repair what it finds" | <b>rung 1.</b> Do not hand the phase an editor | no predicate, because the violation cannot be expressed at all |
| ⟦row data-signal='warn'⟧⟦class='k'⟧"do not commit secrets" | <b>rung 3d and rung 4d.</b> One predicate, two mounts | 3d catches the tool call, and 4d catches whatever the shell wrote |
| ⟦row data-signal='block'⟧⟦class='k'⟧"prove it actually ran" | <b>rung 4i, plus an eval.</b> Never rung 4d | a reader can settle it from the finished work, and a predicate would only measure wording |
{{< /tablewrap >}}

People reach for that first row last. Before you write a predicate, ask whether that phase could hold no such capability at all. A rule nothing can violate needs no gate, no escape hatch and no counting. That is the crossing where a capability becomes a constraint, and it is the best trade in the model.

{{< takeaway label="Where evals belong in this" >}}

An eval answers what no rule can decide, and it sits at any layer. It never refuses, so it is not a rung and competes with none. Treat it as the instrument that tells you whether you are holding the band. That includes the inferential rungs, where the verdict itself needs measuring. Without it, nobody knows whether a judging phase is judging or agreeing.

{{< /takeaway >}}

## When to move it down, which is the direction nobody takes {#s-20}

Anything written down can rot, including the things written down to stop rot. It goes wrong in five distinguishable ways, and naming which one you have makes a count actionable. "Never fires and is six hundred words" and "nobody knows why this exists" look alike in a table and argue for different actions.

{{< tablewrap caption="five kinds of rot, and what each one argues for" capspan="1" tag="block" tagtext="none of these is a verdict on its own" class="xwide" >}}
| ⟦scope='col'⟧Kind | ⟦scope='col'⟧What it looks like | ⟦scope='col'⟧Argues for |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧technical | a predicate that throws, or a gate mounted where it cannot see | <b>a fix.</b> Nothing about the rule is wrong |
| ⟦row data-signal='warn'⟧⟦class='k'⟧context | long, loaded into every turn, and it never fires | <b>a deletion, or a demotion</b> |
| ⟦row data-signal='warn'⟧⟦class='k'⟧comprehension | no recorded why, or a name that lies about what it does | <b>a rewrite,</b> or a deletion if the why does not survive |
| ⟦row data-signal='pass'⟧⟦class='k'⟧intent | the escape hatch doing all the work, or firing on cases the prose never meant | <b>a demotion, or a narrowing</b> |
| ⟦row data-signal='block'⟧⟦class='k'⟧variance | an inferential rung judging the same case differently across runs | <b>a predicate,</b> or an honest admission that the rule is not settleable |
{{< /tablewrap >}}

Variance is the kind the earlier version of this page could not name, because it only appears once you have inferential rungs. Measure it directly: run the same case through the judging rung several times and count the disagreements. A rung that cannot agree with itself is not enforcing a rule, and no amount of prompt work will hide that from a count.

Context debt hides for the opposite reason, which is that silence looks free. It is not. The harness loads charter content into every turn that touches what it is about. So you pay for a dead rule on all of them. It also dilutes the attention left for the rules that matter.

So a rule that never fires is a **demotion** if it still matters. It is a **deletion** if nobody can say why it is there. Those are different findings, and the difference is whether the recorded reason survives the evidence. Removal is half the work here rather than the failure case, and it is the half nobody does unprompted.

```mermaid {caption="the evidence loop" tag="pass" tagtext="cut any edge and the model stops learning"}
flowchart LR
  A["a rung fires, or a hatch is used"] --> B["the record counts it against that rung"]
  B --> C["the analysis pass reads counts, hatch use and variance"]
  C --> D["a proposal, as a pull request"]
  D --> E["a human merges it, or does not"]
  E --> F["the rule's rung, policy or verdict changes"]
  F --> A
  class A warn
  class B pass
  class C pass
  class D block
  class E warn
  class F block
```

### Give the charter a fixed budget

Growth is the default, because every incident adds a line and nothing removes one. So set a size for the charter and hold it. When a new rule arrives and the budget is full, something else leaves, and the argument about which one is the useful part.

A budget converts an unbounded ratchet into a trade, and it puts deletion on the agenda without anyone needing to feel bad about it. It also stops the slowest failure in this whole design, which is a charter so long that nothing in it gets read.

### Counting catches per rung, not per rule

Record every firing against the rung that caught it. Then "the in-harness check never catches this any more" stays a readable fact rather than vanishing into a rule-level total. When a backstop starts doing all the work, that tells you how turns are writing code. Ask why, not which rung to tighten.

Two rungs that fire on the same case earn their keep only as two boundaries. Two rungs that differ in how hard they push are redundancy, and they destroy your ability to tell which one works. Per-rung counting makes that distinction visible.

{{< takeaway label="Two rungs that must never be counted as idle" >}}

A tool grant never fires by construction: the capability is absent, so there is nothing to catch. CI fires outside anything the pipeline records. Count either as idle and your report argues for demoting the two rungs whose whole value is that they stay quiet. Exclude them by name, or your evidence will be confidently wrong.

{{< /takeaway >}}

## What this apparatus costs, and when not to build it {#s-21}

The strongest objection to all of this is that it is a lot of machinery for what began as a style guide. That objection is right about levels two and three, and wrong about level one. Level one is a schema and a habit, and it costs an afternoon.

{{< tablewrap caption="what each level costs to build and to keep" capspan="1" tag="warn" tagtext="the third column is the one teams underestimate" class="xwide" >}}
| ⟦scope='col'⟧Level | ⟦scope='col'⟧To build | ⟦scope='col'⟧To keep | ⟦scope='col'⟧Worth it when |
| --- | --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧1 · modeled | four fields, named families, one direction on the dependency | almost nothing, because it is a schema | always. No team is small enough for this not to pay |
| ⟦row data-signal='warn'⟧⟦class='k'⟧2 · enforced | predicates, their mounts, containment, one rung outside the process | predicate maintenance, and the false positives people will complain about | more than one repository, more than a few people, or one incident already |
| ⟦row data-signal='block'⟧⟦class='k'⟧3 · measured | a log parser, records, provenance, variance runs, an eval set, a sampling audit | a real slice of one person's week, forever, plus storage and eval upkeep | the cost of one bad merge exceeds the cost of the apparatus |
{{< /tablewrap >}}

I cannot tell you where that last crossover sits. It depends on the width of your band, and {{< xref "#s-0" >}}section 0{{< /xref >}} already admitted that nobody has a number for the band. So the crossover is a judgment. Anyone handing you a threshold for it is guessing with more confidence than I have.

### Four situations where you should not build this

{{< tablewrap caption="when the model does not apply" capspan="1" tag="pass" tagtext="stated so the rest of the page stays honest" class="wide" >}}
| ⟦scope='col'⟧Situation | ⟦scope='col'⟧Why |
| --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧a human reads every line | your band is already as narrow as it goes, so there is nothing left to hold |
| ⟦row data-signal='pass'⟧⟦class='k'⟧one person, one repository | the layer attribute has nothing to carry, and a shared standard has nobody to share with |
| ⟦row data-signal='pass'⟧⟦class='k'⟧exploratory or research work | constraints are for output you mean to keep, and the point here is finding out what to keep |
| ⟦row data-signal='pass'⟧⟦class='k'⟧a prototype you will throw away | the apparatus would outlive the code, which is the wrong way round |
{{< /tablewrap >}}

One failure deserves naming on its own, because this page could cause it. An apparatus nobody maintains reports success into a void, which {{< xref "#s-10" >}}section 10{{< /xref >}} already warned about in a smaller way. A level three you cannot staff is worse than a level one you actually run, because it produces numbers that look like evidence.

{{< takeaway label="The order to build it in" >}}

Four fields on your rules. Then one predicate with two mounts. Then the log parser, because it is cheap and it tells you which rule to work on next. Then the eval set, then variance, then the audit. Anyone who starts at the dashboard builds a dashboard, and anyone who starts at the schema finds out what the dashboard should have shown.

{{< /takeaway >}}

## Constraint engineering needs both roles, and they are becoming one {#s-22}

The DevOps precedent is the argument, and it is worth stating carefully rather than as a slogan. Development and operations were split because deployment was somebody else's problem. They merged because a deployment that nobody owned end to end failed in the gap between them. That gap was invisible from either side. A reliability band fails in the same one.

So the disciplines cut across the org chart rather than along it. Whoever knows the repository writes the context, and whoever owns the budget pays for it. The loop stays a delivery concern until a revision limit throws away correct work, and then it belongs to everyone.

{{< tablewrap caption="what each role owns, and what it cannot see alone" capspan="1" tag="warn" tagtext="both failures are real, and both are common" class="xwide" >}}
| ⟦scope='col'⟧Role | ⟦scope='col'⟧Owns | ⟦scope='col'⟧Cannot see alone | ⟦scope='col'⟧Alone, it fails this way |
| --- | --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧platform | what ships with the harness · the locked floor · the record and the counts | which rules are wrong in a repository it does not work in | rules nobody can override, routed around within a week |
| ⟦row data-signal='warn'⟧⟦class='k'⟧development | the project layer · predicates for its own code · which refusals are noise | that its local fix is a company standard three other repositories need | a standard restated per repository, which is a copy that drifts |
{{< /tablewrap >}}

The two-way traffic is the point, and the layer attribute exists to carry it. Propose a local rule as a team rule once it keeps proving itself in one repository. Bring a shipped rule down when its escape hatch does all the work in three. Both moves are pull requests, and both need someone who sees the repository and the fleet at once.

### What I would not let a system do on its own

Nothing in this model should apply itself. A proposal to change a rule becomes a task or a pull request, and it passes the same gate as any other work. A loop that rewrites its own constraints on its own authority is the one thing here that escapes the band it exists to hold.

I run the analysis pass by hand, and nothing schedules it. Call that a real gap rather than a design position, and the piece I would build next. A ratchet that someone inspects only when they remember is still a ratchet.

{{< takeaway label="Where to start, this week" >}}

Take the rules you already enforce. Write four answers next to each: whose it is, what carries it, what happens when it fires, and who decides. Where you cannot answer the first without the second, you have found the reason your harness does not travel. Then pick the one rule with the busiest escape hatch and ask what it and its predicate have stopped agreeing about.

{{< /takeaway >}}

{{< part close="1" kicker="Part IV" title="The standard" >}}

Every term defined once, then the normative rules and what a conformance claim requires. This part is the part you can hold a design against. The rest of the page argues for it.

{{< /part >}}

## Terms and definitions {#s-23}

Take the model and rename all of it if your organization already has words for these things. What must not change is the count. Four attributes, three contexts, five families, two chains. Rename a term and the model survives, and merge two terms and it does not.

{{< tablewrap caption="terms and definitions" capspan="1" tag="pass" tagtext="rename freely, and never merge" class="xwide" >}}
| ⟦scope='col'⟧Term | ⟦scope='col'⟧Definition | ⟦scope='col'⟧Kind | ⟦scope='col'⟧Where |
| --- | --- | --- | --- |
| ⟦class='k'⟧amendment | a human's answer to a mid-flight question, which travels beside the contract and never edits it | state | {{< xref "#s-15" >}}15{{< /xref >}} |
| ⟦class='k'⟧artifact | anything a job produces: a file, a diff, a commit message, a pull request body, a comment | state | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧band | the range of agent output an organization accepts without a human reading every line | concept | {{< xref "#s-0" >}}0{{< /xref >}} |
| ⟦class='k'⟧blast radius | how much damage a wrong decision does, and whether it can be undone | concept | {{< xref "#s-15" >}}15{{< /xref >}} |
| ⟦class='k'⟧budget | the tokens, money or wall clock one job may spend before it escalates | setting | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧capability | a component whose removal lets the agent do less | family | {{< xref "#s-4" >}}4{{< /xref >}} |
| ⟦class='k'⟧capability chain | command, then skill, then sub-agent, then tool server, ordered by how much each hides | concept | {{< xref "#s-5" >}}5{{< /xref >}} |
| ⟦class='k'⟧charter | the bounded context of one project, and the standing instructions that state what it is about | context | {{< xref "#s-3" >}}3{{< /xref >}} |
| ⟦class='k'⟧checkpoint | a point in the work that can be restored | state | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧classifier | a model that scores an input or an output rather than producing work | constraint | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧command | a named entry point a human types, which expands in place and hides nothing | capability | {{< xref "#s-5" >}}5{{< /xref >}} |
| ⟦class='k'⟧constraint | a component whose removal lets the agent do more. The entity this model is about | family | {{< xref "#s-2" >}}2{{< /xref >}} · {{< xref "#s-4" >}}4{{< /xref >}} |
| ⟦class='k'⟧constraint chain | rungs 0, 2, 3i, 3d, 4i and 4d, ordered by reach and authority | concept | {{< xref "#s-6" >}}6{{< /xref >}} |
| ⟦class='k'⟧containment | the rule that a predicate resolves against the tree it came from and may not leave it | constraint | {{< xref "#s-9" >}}9{{< /xref >}} |
| ⟦class='k'⟧context | one of charter, harness or factory. Never the context window, which is a separate term | concept | {{< xref "#s-3" >}}3{{< /xref >}} |
| ⟦class='k'⟧context window | what the model sees on a single call, and what is paid for on every turn | state | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧contract | the written statement of what was asked and what done means, which no downstream system may rewrite | state | {{< xref "#s-15" >}}15{{< /xref >}} |
| ⟦class='k'⟧convention | a stated pattern with no predicate under it | constraint | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧cost row | the tokens and money attributed to one job | evidence | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧demotion | a move down the constraint chain, proposed by evidence and merged by a human | concept | {{< xref "#s-20" >}}20{{< /xref >}} |
| ⟦class='k'⟧deterministic | a verdict reached by code reading the work | attribute | {{< xref "#s-2" >}}2{{< /xref >}} · {{< xref "#s-6" >}}6{{< /xref >}} |
| ⟦class='k'⟧escape hatch | the sanctioned way to deviate from a rule, whose every use is counted | constraint | {{< xref "#s-10" >}}10{{< /xref >}} |
| ⟦class='k'⟧eval | a scored measurement over a fixed set, which measures and never refuses | evidence | {{< xref "#s-19" >}}19{{< /xref >}} |
| ⟦class='k'⟧evidence | a component that measures and never refuses | family | {{< xref "#s-4" >}}4{{< /xref >}} |
| ⟦class='k'⟧factory | the bounded context of delivery: how work ships | context | {{< xref "#s-3" >}}3{{< /xref >}} |
| ⟦class='k'⟧family | one of five aggregates, each with its own lifecycle and consistency boundary | concept | {{< xref "#s-4" >}}4{{< /xref >}} |
| ⟦class='k'⟧gate | a stop between two stages in the factory | constraint | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧golden set | the fixed inputs an eval runs on, which nothing under test may edit | evidence | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧guard | a check inside a stage that stops that stage | constraint | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧harness | the bounded context of development: how a single turn happens | context | {{< xref "#s-3" >}}3{{< /xref >}} |
| ⟦class='k'⟧hook | a repository script the runner calls on an event, at rung 2 | constraint | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧identity | the name of a constraint, stable across repositories and across rewrites of its predicate | attribute | {{< xref "#s-1" >}}1{{< /xref >}} · {{< xref "#s-9" >}}9{{< /xref >}} |
| ⟦class='k'⟧inferential | a verdict reached by a model reading the work and judging it | attribute | {{< xref "#s-2" >}}2{{< /xref >}} · {{< xref "#s-6" >}}6{{< /xref >}} |
| ⟦class='k'⟧judging phase | a phase inside the turn that reads the work and refuses, at rung 3i | constraint | {{< xref "#s-6" >}}6{{< /xref >}} |
| ⟦class='k'⟧layer | whose constraint it is: org, team or project. It says who may change the rule | attribute | {{< xref "#s-2" >}}2{{< /xref >}} |
| ⟦class='k'⟧`locked` | the invariant marker. It names a shipped rule a project may not lower | attribute | {{< xref "#s-9" >}}9{{< /xref >}} |
| ⟦class='k'⟧memory | a fact carried between sessions, which governs later work whether or not anyone scoped it | state | {{< xref "#s-4" >}}4{{< /xref >}} |
| ⟦class='k'⟧mount | one place a predicate is asked. One predicate has many mounts | concept | {{< xref "#s-9" >}}9{{< /xref >}} |
| ⟦class='k'⟧phase | a named step of a turn with its own prompt and its own grants | capability | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧policy | what happens when a constraint fires: refuse, ask or warn | attribute | {{< xref "#s-2" >}}2{{< /xref >}} |
| ⟦class='k'⟧predicate | the decision procedure a rung asks. Written once, mounted many times | constraint | {{< xref "#s-9" >}}9{{< /xref >}} |
| ⟦class='k'⟧promotion | a move up the constraint chain, proposed by evidence and merged by a human | concept | {{< xref "#s-19" >}}19{{< /xref >}} |
| ⟦class='k'⟧provenance | the record of what produced an artifact, from what inputs, under what effective grant | evidence | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧record | the durable row for one job | evidence | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧review stage | a factory pass that reads the finished work and returns a verdict, at rung 4i | constraint | {{< xref "#s-6" >}}6{{< /xref >}} |
| ⟦class='k'⟧rubric | the published criteria a judging rung applies | evidence | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧rule | a named constraint with prose, metadata and an optional predicate | constraint | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧rung | which mechanism carries a constraint. Rungs 0, 1, 2, 3i, 3d, 4i, 4d and 5 | attribute | {{< xref "#s-6" >}}6{{< /xref >}} · {{< xref "#s-7" >}}7{{< /xref >}} |
| ⟦class='k'⟧sandbox | a bounded place a command may run, holding no credential it does not need | capability | {{< xref "#s-12" >}}12{{< /xref >}} |
| ⟦class='k'⟧setting | a component whose change moves a value and never a rung | family | {{< xref "#s-4" >}}4{{< /xref >}} |
| ⟦class='k'⟧skill | instructions loaded on demand, chosen by the model from a description | capability | {{< xref "#s-5" >}}5{{< /xref >}} |
| ⟦class='k'⟧stage gate | a factory gate over the finished diff and over what is published, at rung 4d | constraint | {{< xref "#s-6" >}}6{{< /xref >}} |
| ⟦class='k'⟧state | a component that persists, and therefore governs work it never saw | family | {{< xref "#s-4" >}}4{{< /xref >}} |
| ⟦class='k'⟧sub-agent | a separate context window with its own prompt and its own declared tool grant | capability | {{< xref "#s-5" >}}5{{< /xref >}} |
| ⟦class='k'⟧tool server | a separate process exposing tools over a protocol, of which the caller sees only a schema | capability | {{< xref "#s-5" >}}5{{< /xref >}} |
| ⟦class='k'⟧turn | one pass of the harness: a prompt, the calls it produces, and the work that results | concept | {{< xref "#s-13" >}}13{{< /xref >}} |
| ⟦class='k'⟧variance | the disagreement of an inferential rung with itself across runs of the same case | evidence | {{< xref "#s-20" >}}20{{< /xref >}} |
| ⟦class='k'⟧verdict | who decides a constraint: inferential or deterministic. Also, a pass or fail with its evidence | attribute | {{< xref "#s-2" >}}2{{< /xref >}} · {{< xref "#s-6" >}}6{{< /xref >}} |
| ⟦class='k'⟧worktree | an isolated checkout one job owns | capability | {{< xref "#s-12" >}}12{{< /xref >}} |
{{< /tablewrap >}}

{{< takeaway label="The two words this page deliberately keeps apart" >}}

<b>Context</b> is one of charter, harness or factory. <b>Context window</b> is what the model sees on a call. Almost every confused conversation I have had about this model collapsed those two. The collapse hides a real question: does this rule belong to a repository, or to the machinery that reads it?

{{< /takeaway >}}

## Scope, the rules, and what a conformance claim requires {#s-24}

### 24.1 · Scope

This standard covers the conceptual design of agent constraints. It says what a constraint is and what it is made of. It also says which context holds it, which mechanism enforces it, and what evidence moves it. It applies to any system where a model produces work that a person did not read line by line.

{{< pclass "nongoals" >}}<b>Out of scope</b><br> Any specific framework, SDK, runner, queue or pipeline. The model is deliberately portable.<br> A number for the reliability band. {{< xref "#s-0" >}}Section 0{{< /xref >}} says why I will not invent one.<br> Model selection, prompt wording, and anything that changes with the next release.<br> Organizational structure. {{< xref "#s-22" >}}Section 22{{< /xref >}} argues for one role and does not draw your org chart.{{< /pclass >}}

### 24.2 · The rules

Twenty-nine rules, each traceable to the section that argues for it. Read them as the shortest form of this page. If you disagree with one, the section behind it is where the argument lives. That argument is the part I would rather you took.

{{< standard >}}
Give every constraint an <b>identity</b> that survives a rewrite of its predicate, its prose and its rung. | § {{< xref "#s-1" >}}1{{< /xref >}} · {{< xref "#s-9" >}}9{{< /xref >}}
Store <b>layer, rung, policy and verdict</b> as four fields. Never derive one from another. | § {{< xref "#s-2" >}}2{{< /xref >}}
Keep the dependency one way. The factory may know the harness, and the harness must not know the factory. | § {{< xref "#s-3" >}}3{{< /xref >}}
Place every component in exactly one <b>family</b>, and manage it with that family's lifecycle. | § {{< xref "#s-4" >}}4{{< /xref >}}
Move a capability up its own chain when the boundary must be <b>enforced rather than respected</b>. | § {{< xref "#s-5" >}}5{{< /xref >}}
Declare the tool grant on <b>every sub-agent</b>. Never inherit one, because forgetting widens the blast radius. | § {{< xref "#s-5" >}}5{{< /xref >}}
Never let an <b>inferential rung be the last thing</b> in front of an irreversible action. | § {{< xref "#s-5" >}}5{{< /xref >}} · {{< xref "#s-15" >}}15{{< /xref >}}
Write the <b>predicate once</b> and mount it at every rung that needs it. | § {{< xref "#s-9" >}}9{{< /xref >}}
A predicate <b>resolves against the tree it came from</b> and may not leave it. | § {{< xref "#s-9" >}}9{{< /xref >}}
Keep the <b>backstop</b> when you promote. Two rungs are two boundaries, not two strictnesses. | § {{< xref "#s-6" >}}6{{< /xref >}}
Default every unreadable field to the <b>visible failure</b>, never to the quiet one. | § {{< xref "#s-10" >}}10{{< /xref >}}
Let the <b>project win a collision</b> unless the shipped rule is locked, and record either outcome. | § {{< xref "#s-9" >}}9{{< /xref >}}
A gate <b>fails open on its own bug</b>, and the breakage is counted against the rule. | § {{< xref "#s-10" >}}10{{< /xref >}}
Every constraint records a <b>why</b>, and loses its rung when that why no longer survives. | § {{< xref "#s-10" >}}10{{< /xref >}} · {{< xref "#s-20" >}}20{{< /xref >}}
Keep at least one rung <b>outside</b> the process that produced the work and the process that checked it. | § {{< xref "#s-10" >}}10{{< /xref >}}
Record every firing against the <b>rung that caught it</b>, never only against the rule. | § {{< xref "#s-20" >}}20{{< /xref >}}
Count <b>escape-hatch use per rule</b>, and read a rising count as a demotion signal. | § {{< xref "#s-10" >}}10{{< /xref >}} · {{< xref "#s-20" >}}20{{< /xref >}}
Measure <b>variance</b> at every inferential rung, by running one case several times. | § {{< xref "#s-20" >}}20{{< /xref >}}
Exclude the <b>tool grant and CI</b> from idle counts, by name, and say so in the report. | § {{< xref "#s-20" >}}20{{< /xref >}}
Give the charter a <b>fixed size</b>, so a new rule displaces an old one. | § {{< xref "#s-20" >}}20{{< /xref >}}
The <b>authored contract is immutable</b>, and an amendment travels to every later check. | § {{< xref "#s-15" >}}15{{< /xref >}}
Every promotion and demotion is a <b>proposal a human merges</b>. Nothing applies itself. | § {{< xref "#s-19" >}}19{{< /xref >}} · {{< xref "#s-22" >}}22{{< /xref >}}
Put a <b>deterministic rung under every rule</b> whose violation would be a security incident. | § {{< xref "#s-11" >}}11{{< /xref >}}
Humans own the rule files, the skill files and the rubrics. <b>No turn writes rung 0.</b> | § {{< xref "#s-11" >}}11{{< /xref >}}
Two or more turns deep, carry what matters at rung 1, 2 or 3d. <b>Prose does not cross a context boundary.</b> | § {{< xref "#s-8" >}}8{{< /xref >}}
<b>Partition the budget</b> across children, and never copy it to each one. | § {{< xref "#s-8" >}}8{{< /xref >}}
Stamp every count with the <b>predicate version</b>, and reset variance when that version changes. | § {{< xref "#s-18" >}}18{{< /xref >}}
Give every predicate a <b>fixture set</b>: cases that must fire, and cases that must not. | § {{< xref "#s-18" >}}18{{< /xref >}}
Read counts <b>beside eval scores</b>, never alone. Only one of the four cases argues for a demotion. | § {{< xref "#s-18" >}}18{{< /xref >}}
{{< /standard >}}

### 24.3 · Conformance levels

Three levels, and each one subsumes the one below it. Most teams reach the first in an afternoon and never reach the third. Calling both of those conformant would make the word useless.

{{< tablewrap caption="three levels, and the evidence each one demands" capspan="1" tag="block" tagtext="a claim without the evidence column is not a claim" class="xwide" >}}
| ⟦scope='col'⟧Level | ⟦scope='col'⟧What it asserts | ⟦scope='col'⟧Rules | ⟦scope='col'⟧Evidence a reviewer can ask for |
| --- | --- | --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧1 · modeled | the design exists and is separable from the machinery | 1 to 4 | a rule file showing four distinct fields · a named family for every component · a context map with one arrow direction |
| ⟦row data-signal='pass'⟧⟦class='k'⟧2 · enforced | mechanisms carry the model, and it fails honestly | 1 to 15 · 23 to 26 | one predicate with more than one mount · a rung outside the harness and the factory · a broken gate that let work through and got counted · a recorded collision |
| ⟦row data-signal='block'⟧⟦class='k'⟧3 · measured | evidence moves the model, on a schedule nobody has to remember | all 29 | per-rung counts · hatch counts per rule · a variance number for one inferential rung · cost per job · a scheduled analysis pass that has opened a demotion proposal |
{{< /tablewrap >}}

{{< callout label="Where my own factory sits, since I am asking you to measure yours" >}}

wipp does not reach level three. The rule it misses is the scheduled analysis pass, because I run that by hand and nothing reminds me. That is the gap I would close first, and it is the same gap {{< xref "#s-22" >}}section 22{{< /xref >}} names. A standard whose author quietly exempts himself is worth less than the paper it is printed on.

{{< /callout >}}

### 24.5 · How this standard changes

The counts are the stable part. Four attributes, three contexts, five families, two chains, and the rungs on each. Rename any term to match what your organization already says, and keep the counts. Merging two of them is what breaks the model.

This page changed once already in a way worth recording. It had three attributes and one chain, and it claimed that a rule a machine cannot decide stays prose forever. Verdict, the inferential rungs and the capability chain came from that being wrong. Assume the same will happen again, and treat a version of this that admits no error as the version to distrust.

{{< takeaway label="The open question I cannot answer yet" >}}

Nobody has published a number for the band, and this standard cannot produce one. What it can produce is the instrumentation: per-rung counts, hatch counts, variance at the judging rungs, and cost per job. Run those for a quarter and you will have the first honest input to the number, from your own runs. If you get there before I do, I would like to read it.

{{< /takeaway >}}
