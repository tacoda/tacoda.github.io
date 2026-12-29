---
title: Nanoservices
seo_title: Nanoservices · Harness Engineering · Ian Johnson
description: Which distributed-system models survive contact with agents. Five that work on iii, including nanoservices, and five that do not, each traced to the property of agentic work it assumes away. By Ian Johnson.
social_title: Nanoservices
social_description: Agents break assumptions about determinism, latency and control flow. Five distributed models survive that. Five do not, and the reason is the same each time.
twitter_description: Five distributed models that fit agentic work, and five that do not.
og_type: article
author: Ian Johnson
voice_register: argument
styles:
- letterpress/core-toggle.css
skip_link:
  href: '#main'
  text: Skip to the models
layout: letterpress
eyebrow:
- Harness Engineering
- Distributed models for agents
- five that fit, five that do not
headline: An agent breaks most of what a distributed system *assumes*.
standfirst: 'The agent chooses the graph at runtime. A step can take minutes, and nothing the step did can be undone. Those three properties decide which distributed models survive. Five have worked for me on iii: a reliable queue, nanoservices, the blackboard, actors with supervision, and event sourcing. Five have not, and each one assumes determinism, bounded latency, or a control flow fixed at design time.'
provenance:
- who it's for · anyone picking an architecture for an agentic system, on iii or anywhere else
- the substrate · iii, a durable-queue engine. A node registers functions, subscribes to a queue topic, and knows nothing about its neighbors
- where this came from · building [Ghola](https://ghola.tacoda.dev/), a starter kit for agentic systems on iii, and using iii itself as the thing to build on
- 'the evidence · three companion repos build one incident-analysis workload twice each, as iii configuration and from scratch: [iii-otp](https://github.com/tacoda/iii-otp) · [iii-blackboard](https://github.com/tacoda/iii-blackboard) · [iii-event-sourcing](https://github.com/tacoda/iii-event-sourcing)'
- reads alongside · [A Harness with iii](/iii-harness/) · [Actors and Supervision](/iii-for-otp-practitioners/) · [The Blackboard](/iii-blackboard/) · [Event Sourcing](/iii-event-sourcing/)
- the honest limit · §6 reasons from the six properties in §0. I did not build the five rejected shapes on purpose to watch them fail, and I quote no latency numbers, because I measured none
- license · CC BY 4.0
signals:
- swatch: pass
  term: Fits
  desc: The model assumes nothing an agent violates. It needs configuration, not defense.
- swatch: warn
  term: Fits, with a bill
  desc: It works, and it charges you something specific. Every section below names the charge.
- swatch: block
  term: Does not fit
  desc: An assumption at its center is false for agent work. Configuration cannot close that.
byline_comma: true
theme_toggle: true
main_wrapper: true
simple_headers: true
toc_label: Sections
sections:
- id: s-0
  num: '0'
  title: Six properties
  heading_id: h-0
  heading: Six properties that decide everything else
  thesis: Every verdict on this page traces back to one of these. Read them once and the rest of the page is derivable.
  chips: []
- id: s-1
  num: '1'
  title: Reliable queue
  heading_id: h-1
  heading: A reliable queue, before anything else
  thesis: The durable handoff is not one of the five models so much as the floor the other four stand on. It answers properties 2 and 5 directly.
  chips:
  - kind: gate
    label: answers
    text: unbounded steps, state outliving compute
  - kind: config
    label: bill
    text: every consumer must be idempotent
- id: s-2
  num: '2'
  title: Nanoservices
  heading_id: h-2
  heading: Nanoservices, and why the transport is the point
  thesis: Microservices decompose at the service level. Nanoservices decompose at the function level. That distinction is not mine and it is not new. What changes on iii is the transport.
  chips:
  - kind: make
    label: unit
    text: a function, not a service
  - kind: config
    label: bill
    text: the engine becomes a dependency
- id: s-3
  num: '3'
  title: Blackboard
  heading_id: h-3
  heading: The blackboard, for work with no fixed order
  thesis: Hearsay-II solved speech understanding in 1975 with a shape that has no control flow at all. Nothing calls anything, which is why it answers property 1 better than a pipeline does.
  chips:
  - kind: rule
    label: answers
    text: the runtime graph
  - kind: config
    label: bill
    text: scheduling becomes the hard problem
- id: s-4
  num: '4'
  title: Actors
  heading_id: h-4
  heading: Actors and supervision, mostly as configuration
  thesis: If you have written Elixir you carry a supervision tree in your head. Most of it ports to a durable-queue system as pure configuration. The parts that dissolve are the interesting ones.
  chips:
  - kind: hook
    label: answers
    text: failure handling, restart policy
  - kind: config
    label: bill
    text: a healthy supervisor proves nothing
- id: s-5
  num: '5'
  title: Event sourcing
  heading_id: h-5
  heading: Event sourcing, which you are doing already
  thesis: An agent produces an append-only log whether or not it means to. So the choice is not whether to have one, but what you get out of it.
  chips:
  - kind: skill
    label: answers
    text: no undo, human review, nondeterminism
  - kind: config
    label: bill
    text: a silent lost-write hazard
- id: s-6
  num: '6'
  title: What does not fit
  heading_id: h-6
  heading: Five shapes that do not fit, and the assumption each one makes
  thesis: None of these is a bad design. Each is a good design for work that is deterministic, bounded in time, or undoable, and agent work is none of the three.
  chips:
  - kind: agent
    label: reasoned
    text: from §0, not benchmarked
- id: s-7
  num: '7'
  title: Choosing
  heading_id: h-7
  heading: Choosing, and what I still do not know
  thesis: You do not pick one. The queue is the floor, nanoservices are how you cut the work, and the other three answer questions you may not have yet.
  chips: []
footer:
- '**Nanoservices**, and four other shapes that fit. **Ian Johnson**, *Harness Engineering*.'
- Six properties, in four words · runtime, unbounded, irreversible, nondeterministic
- 'The substrate · iii, a durable-queue engine · starter kit: [Ghola](https://ghola.tacoda.dev/)'
- The long versions · [A Harness with iii](/iii-harness/) · [Actors and Supervision](/iii-for-otp-practitioners/) · [The Blackboard](/iii-blackboard/) · [Event Sourcing](/iii-event-sourcing/)
- Vocabulary · blackboard and knowledge source from Hearsay-II, 1975 · supervision tree from OTP · nanoservice is the existing term for function-level decomposition, not a coinage of mine
- 'Color encodes state: <span style="color:var(--forest)">fits</span> · <span style="color:var(--gold-ink)">fits with a bill</span> · <span style="color:var(--brick)">does not fit</span>.'
---

## Six properties that decide everything else {#s-0}

{{< sequence >}}
warn | 1 · runtime graph | The agent decides the next step, so you cannot commit control flow at design time. Deciding at runtime is the whole reason you added a model.
warn | 2 · unbounded step | A step takes seconds or minutes, and may retry. Nothing can hold a connection, a lock, or a lease across it.
block | 3 · no undo | The step posted a comment, pushed a branch, spent tokens. There is no rollback, only compensation.
block | 4 · nondeterminism | The same input twice gives different bytes. Anything that assumes two replicas compute the same answer fails here.
warn | 5 · state outlives compute | Runs are long and processes die. The job record cannot live in the memory of whatever is currently working on it.
pass | 6 · a human is inside | Review is a participant, not an exception. A run can wait hours at a checkpoint and that is the design working.
{{< /sequence >}}

None of those six is exotic on its own. Each one predates agents by decades: long-running jobs, at-least-once delivery, human approval steps. But getting all six at once, in every workload, with no way to opt out of any of them, is what is new.

### What this page does not do

- It does not benchmark anything. There are no latency or throughput numbers here, because I did not collect any.
- It does not argue that iii is the right substrate. Four of the five models below are older than any agent runtime and port to other queues.
- It does not cover the models in depth. Three of them have their own pages, linked in place.
- It does not claim the rejected list is complete. It is the five I keep seeing reached for.

### The counter-argument

You can build an agentic system as one process with a loop and a list of tools. That is the correct answer for a single-user prototype, and nothing here beats it on time to first result. The shapes below start paying later. They pay when a run outlives a process, when two runs overlap, or when someone must explain what the system decided and why.

## A reliable queue, before anything else {#s-1}

A queue moves the job record out of the worker. So state lives in the message and in whatever store the message points at, and the process holding it becomes disposable. Kill a worker mid-step and the work is still there. That single property makes a forty-minute run survivable on hardware you restart.

It also gives you a place to put a step that has not happened yet. Instead, a synchronous caller has to wait or give up, while a publisher writes a message and stops caring. A human checkpoint can sit for hours, per property 6. Having somewhere to park the job is the difference between a design and a timeout.

### The bill

Delivery is at-least-once, which means every consumer has to be safe to run twice. On an ordinary service that is a nuisance. With agents it is a real hazard, because property 3 says the duplicate already posted the comment. Make the write idempotent, key it on something stable from the message, and treat the notification as a doorbell rather than as data.

The second charge is subtler. You will want a lock somewhere, and property 2 says you cannot have one. A lease long enough to cover a slow model call will also strand work when a node dies. Optimistic writes with an explicit parent chain handle this better than any lock length I have tried.

## Nanoservices, and why the transport is the point {#s-2}

### The term, and what it does not settle

A microservice does one job as a service. A nanoservice moves that abstraction down a level, to the function. I have gone back and forth on the word and I am settling on it. "Very small microservice" describes the size while missing what actually moved, which is the unit of abstraction.

Function-level decomposition is also what functions as a service already means, so granularity alone does not separate iii from Lambda. Both put one function behind one address. The difference is what that address is.

{{< tablewrap caption="Same granularity in the last two columns. Different transport." >}}
| ⟦scope='col'⟧ | ⟦scope='col'⟧Microservices | ⟦scope='col'⟧FaaS | ⟦scope='col'⟧Nanoservices on iii |
| --- | --- | --- | --- |
| ⟦th⟧⟦scope='row'⟧Unit | a service | a function | a function |
| ⟦th⟧⟦scope='row'⟧Invoked by | a web request | a web request | a function call |
| ⟦th⟧⟦scope='row'⟧Carried over | HTTP per call | HTTP per call | a websocket held open to the engine |
| ⟦th⟧⟦scope='row'⟧Addressed as | a host and route | a cloud endpoint | a queue topic it subscribed to |
| ⟦th⟧⟦scope='row'⟧Needs | servers, ingress, routing | a cloud account | the engine, and a process |
| ⟦th⟧⟦scope='row'⟧Integration | a versioned contract between deployments | a versioned contract between deployments | one definition, changed in one commit |
{{< /tablewrap >}}

### Why that transport suits agents

The network traffic happens inside the engine: a node connects out, holds a websocket, and receives a function call. So no web request crosses between the pieces of your system. That drops the DNS lookup, the connection setup, the HTTP framing, and the ingress hop per call.

That matters more here than on a service graph, and granularity is why. Cut a system at the function level and you get many small hops where a microservice graph had a few coarse ones. So per-hop overhead becomes the dominant overhead. That is what makes the finer cut affordable at all, and likely why FaaS graphs stay coarse in practice.

Two smaller consequences follow. There is no HTTP surface per node, so nothing to route, authenticate at the edge, or expose. And a node is a process holding a socket rather than a server. So the same graph runs on a laptop in a few terminals, or in a cluster, without changing shape.

### Why it fits property 1

A node registers its functions, subscribes to a topic, and knows nothing about its neighbors. Nothing in the code names the next step. The graph lives in configuration instead, which is what lets the wiring change without editing a caller.

Set choreographed services against that. When each service calls the next by name, the code holds the graph. But property 1 says an agent decides that graph at runtime. So a shape that hard-codes the order fights the one thing you added the model to do.

### The integration tax it does not charge

The network overhead is the smaller saving. The larger one is that a lot of microservice pain is not runtime at all: it is keeping independently deployed services in sync. Two services agree on a contract and one ships a change. Now you are versioning an API, coordinating a release order, and writing tests that exist only to prove the pieces still fit together.

Here you define the whole graph in code, in one place, and the engine runs it. A change that updates a function updates its callers too, or the engine fails. That is a guarantee, not a convention, and it removes the coordination cost. So there is one definition and one engine reading it, not a contract two deployments negotiate.

Compare where the two designs put the mismatch. Independently deployed services defer it to runtime, in production, as a 500 from a caller built against last week's shape. The engine refuses instead, at the point you wired it wrong, which is the cheapest moment to find out.

Microservices buy independent deployability; this shape gives it up. One definition means one blast radius, and every node shares the engine version. If many teams ship on separate clocks, that is the wrong trade. This shape suits a small team, or one engineer with an agent.

### The bill

The engine becomes a dependency and a single point of failure. You also give up the HTTP tooling, so gateways, service meshes, ordinary tracing and a quick `curl` all stop applying. And the graph is now only as legible as its configuration, which means a configuration nobody can read is a system nobody can read.

## The blackboard, for work with no fixed order {#s-3}

Contributions land in a shared knowledge space and nowhere else. Each specialist declares an activation condition, which is a predicate over that space deciding whether it is worth waking. Add a specialist and you add a predicate, not an edge, so the order of operations emerges from what is currently known.

Agents already behave that way. A pipeline, by contrast, commits to the order at design time. So every time the work needs a different order, you add a branch or a retry loop. The blackboard never had an order to commit to.

### The bill

Control moves from a nonexistent problem to the central one. With plain predicates, choosing which eligible specialist runs next is an optimization. With a model deciding, it is also a cost question, because every scheduling decision can be an inference call you pay for. Budget that explicitly or the architecture bills you by the loop.

[The Blackboard Architecture for Agents](/iii-blackboard/) is the long version, built twice, with the activation condition as the load-bearing part.

## Actors and supervision, mostly as configuration {#s-4}

OTP assumes a process holds state, dies, and gets restarted. A queue system models the same territory differently, because state outlives the thing computing it, per property 5. So failure belongs to a message rather than to a process, and restart intensity becomes a retry policy on a topic.

Half of the vocabulary survives that translation as a YAML entry or a trigger binding. The other half has no referent, because the problem it solved does not arise once state is durable. That is the finding I did not expect when I built it both ways.

### The bill

Supervision measures the wrong thing on its own. In the OTP build the supervisor worked perfectly while the work never finished. Watch for that failure mode: every process healthy, every restart correct, and no progress. Supervise liveness and completion separately, because the first tells you nothing about the second.

[Actors and Supervision for Agents](/iii-for-otp-practitioners/) has the concept-by-concept mapping, including the genuine gaps that no configuration closes.

## Event sourcing, which you are doing already {#s-5}

Event sourcing derives state instead of storing it. The log is authoritative and every read model is a fold over it, disposable and rebuildable. Your transcript is already that log, which is why this is the cheapest of the five to adopt. Commit to what you have and you get replay, projections and an audit trail.

It answers three properties at once. Property 3 says you cannot undo a step, so a record of what was decided is the only accountability available. Property 4 says the run is not reproducible, which makes the log the sole evidence of what actually happened. And property 6 gives you a reviewer who needs to read that evidence months later.

### The bill

The hazard is quiet. Two writers append against the same parent, both get a success response, and one event survives. Nothing anywhere reports a problem. An explicit parent chain plus a rejected write is the fix. Care about it now, because this failure never shows up in a log you are only grepping.

[Event Sourcing for Agents](/iii-event-sourcing/) walks the hazard end to end, with notification treated as a doorbell rather than as data.

## Five shapes that do not fit, and the assumption each one makes {#s-6}

{{< sequence >}}
block | synchronous RPC chains | Violates 2 and 5. Every hop holds a connection while a model thinks, and the deepest timeout governs the whole chain. Publish and poll instead, which is the shape the iii harness uses end to end.
block | distributed transactions | Violates 3, and 2 on the way past. Two-phase commit needs participants to hold locks until a coordinator decides, and the branch your step already pushed cannot be rolled back anyway. Use compensation, and make each step idempotent.
block | consensus as the workflow | Violates 4. State machine replication assumes replicas fed the same input reach the same state, and two model calls do not. Consensus underneath you is fine and often necessary; consensus as the thing running your steps is not.
block | a shared mutable database | Violates 3, and throws away the audit trail. When nodes coordinate by updating the same rows, two agent writers race and the loser's decision disappears with no record it existed. §5 is the alternative.
block | fan-out with a barrier | Violates 1 and 2. The bulk-synchronous shape needs the task count up front and all of them to finish, while agents discover work at runtime and partially fail. Let each result land as its own message.
{{< /sequence >}}

Read down the reasons and the pattern is one assumption, worn five ways. Each shape needs the work to be predictable in the exact dimension where an agent is not. No amount of configuration converts an assumption into a fact.

### Where I could be wrong

This list is reasoning from §0, not a report on five failed builds. I did not construct each rejected shape to watch it break, so treat the verdicts as predictions. I state a mechanism for each, which at least makes them arguable. If you have run one of these against real agent traffic and it held, the mechanism above is the part to attack.

One boundary is worth naming. Everything here assumes the model is in the loop at runtime. Batch inference over a fixed set of inputs is deterministic enough at the system level, so several of these shapes come back. MapReduce over a corpus of documents is a perfectly good design.

## Choosing, and what I still do not know {#s-7}

{{< tablewrap caption="Read the left column until one describes your actual problem." >}}
| ⟦scope='col'⟧When this is your problem | ⟦scope='col'⟧Reach for |
| --- | --- |
| ⟦th⟧⟦scope='row'⟧A run outlives the process running it | a reliable queue · §1 |
| ⟦th⟧⟦scope='row'⟧You want to rewire the graph without editing callers | nanoservices · §2 |
| ⟦th⟧⟦scope='row'⟧The order of work is not knowable in advance | the blackboard · §3 |
| ⟦th⟧⟦scope='row'⟧Failure and restart policy is the pain | actors and supervision · §4 |
| ⟦th⟧⟦scope='row'⟧Someone will ask what the system decided, and why | event sourcing · §5 |
{{< /tablewrap >}}

{{< takeaway label="Start here" >}}

Take the smallest workflow you already run as one process with a loop. Cut it at the function level, put a durable queue between the pieces, and keep the transcript as the authoritative log. Those are §1, §2 and §5, and together they are a weekend rather than a quarter. [Ghola](https://ghola.tacoda.dev/) is the configured starting point if you would rather not wire it yourself.

The open question I cannot answer yet: where the function-level cut stops paying. Fine granularity buys rewiring and costs legibility, so somewhere there is a node count at which the configuration becomes the system nobody can read. I have not found that number. I am not sure it is a number at all, rather than a property of how someone wrote the configuration.

{{< /takeaway >}}
