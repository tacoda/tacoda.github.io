---
title: Actors and Supervision for Agents
seo_title: Actors and Supervision for Agents · Harness Engineering · Ian Johnson
description: OTP built twice , as iii configuration and from scratch. Half of it ports as pure config, half dissolves, and the part you actually lose is the mailbox. By Ian Johnson.
social_title: Actors and Supervision for Agents
social_description: A GenServer with no source file, and a supervisor that works perfectly while the work never finishes.
twitter_description: Half of OTP does not port. It dissolves. Built twice to find out which half.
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
- 1 of 3 · Actors & supervision
headline: Half of OTP does not port. It *dissolves*.
standfirst: If you have written Elixir, you carry a supervision tree in your head. Processes hold state, die, and get restarted. But a durable-queue system models the same territory differently. There, state outlives the thing computing it, so failure belongs to a message and not to a process. Most of OTP survives that translation as pure configuration. The parts that do not are more interesting, because they answered a question the other architecture never asks.
provenance:
- companion repo · [`github.com/tacoda/iii-otp`](https://github.com/tacoda/iii-otp)
- built twice · once as [iii](https://iii.dev) configuration, once from scratch in stdlib Python
- 'the workload · the same incident analysis all three repos run : extract claims, propose an explanation, score it, accept'
- verification · every iii command shown was executed against a live engine (0.22.0) before it was written down
- tests · `10 passed`, offline and deterministic
signals:
- swatch: warn
  term: Ports as config
  desc: The OTP concept has a direct iii equivalent, reachable with a YAML entry or a trigger binding.
- swatch: pass
  term: Dissolves
  desc: The concept has no referent here. No feature is missing, because the problem it solved does not arise.
- swatch: block
  term: Genuine gap
  desc: OTP gives you something real that this architecture does not, and no configuration closes it.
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
  meter_label: Two lenses
  aria_label: Two lenses
  title: Two lenses
  heading: Who owns this state, versus what happened to it
  thesis: Actors and durable queues are two answers to the same question. They diverge on one decision, and everything else follows from it.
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
  aria_label: Step 1 of 6
  title: On iii
  heading: Three declarations, no source file
  thesis: 'Building a GenServer this way raises no eyebrows. The callback module does: the thing you would assume has to be code turns out to be data.'
  chips: []
- id: rung-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: The translation
  aria_label: Step 2 of 6
  title: The translation
  heading: The whole mapping, with the honest column
  thesis: Most rows are unremarkable, so focus on the last six.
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
  aria_label: Step 3 of 6
  title: From scratch
  heading: The supervisor works perfectly and the work never finishes
  thesis: Writing OTP by hand makes the "dissolves" column legible. It also surfaces the one property the translation genuinely costs you.
  chips: []
- id: rung-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: What dissolves
  aria_label: Step 4 of 6
  title: What dissolves
  heading: Four features that were answers to one question
  thesis: OTP's machinery cascades from a single fact. Remove the fact and the cascade has nothing to hold onto.
  chips: []
- id: rung-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: What doesn't
  aria_label: Step 5 of 6
  title: What doesn't
  heading: Two things you will actually miss
  thesis: One is inherent to the architecture. The other is a missing feature wearing an actor-model costume.
  chips: []
- id: takeaway
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Takeaway
  aria_label: Takeaway
  title: Takeaway
  heading: Pseudo-OTP is the point, not the consolation prize
  thesis: You can build most of OTP out of queue definitions and state operations. You should probably build less of it than you can.
  chips: []
footer:
- '**Actors and Supervision for Agents**, a GenServer with no source file. **Ian Johnson**, *Harness Engineering*.'
- Companion repo · [`github.com/tacoda/iii-otp`](https://github.com/tacoda/iii-otp)
- One workflow, three architectures · **Actors & supervision** · [Blackboard](/iii-blackboard/) · [Event sourcing](/iii-event-sourcing/)
- 'Colour encodes the verdict: <span style="color:var(--gold-ink)">ports as config</span> · <span style="color:var(--forest)">dissolves</span> · <span style="color:var(--brick)">genuine gap</span>.'
---

## Who owns this state, versus what happened to it {#rung-0}

The actor model puts state inside a process. The process is the unit of identity, the unit of concurrency, and the unit of failure, all at once. That bundling is what makes OTP elegant: because the three coincide, one mechanism, supervision, handles all three.

A durable-queue system unbundles them: identity is a key, concurrency is a queue lane, and failure is a message delivery. Because they no longer coincide, no single mechanism covers all three. But each one gets a mechanism better suited to it than a supervision tree was.

{{< tablewrap caption="the same system, asked two different questions" >}}
|  | Actor lens | Durable-queue lens |
| --- | --- | --- |
| Primary question | Who owns this state and who restarts it? | What happened, and can I replay it? |
| Identity | A pid, ephemeral | A key, permanent |
| State lives | In RAM, inside the process | In a store, outside anything |
| Unit of failure | The process | The message |
| Recovery | Restart and rebuild | Retry; the state never left |
| Ordering | **Guaranteed between two processes** | Best effort; breaks under retry |
| Delivery | At-most-once, never duplicated | At-least-once; be idempotent |
| Back-pressure | None (mailboxes grow until the node dies) | **Queue depth, concurrency caps, DLQ** |
| ⟦row class='flag'⟧Audit trail | Whatever you logged | The log *is* the system |
{{< /tablewrap >}}

{{< callout label="Read the last three rows together" >}}

This is not a scoreboard where one column wins. BEAM gives you ordering and exactly-once local delivery, and those are real guarantees you will miss. The queue gives you back-pressure and durable history, and OTP practitioners have hand-rolled both more than once. So the trade is legible, and that is the most you can ask of an architectural choice.

{{< /callout >}}

## Three declarations, no source file {#rung-1}

Start with the mailbox: a named FIFO queue whose `message_group_field` is the actor id. Messages that share a group value run in order, and different groups run concurrently. That one field is the difference between a mailbox and a work pool.

```code {caption="the mailbox" tag="warn" tagtext="ports as config"}
iii trigger queue::define queue=otp-genserver config='{
  ⟦warn⟧"type": "fifo"⟦/warn⟧,
  ⟦warn⟧"message_group_field": "actor_id"⟦/warn⟧,
  "concurrency": 10,
  "max_retries": 3,
  "backoff_ms": 1000
}'

⟦dim⟧{ "changed": true, "queue": "otp-genserver" }⟦/dim⟧
```

Now the callback. `state::update` takes an ordered list of atomic operations and applies them to a `(scope, key)`. It returns both the old value and the new one. That pair is `handle_call/3`: a state transition and a reply, written as data rather than as a function body.

```code {caption="GenServer.cast/2" tag="block" tagtext="durable · serialized · retried"}
iii trigger engine::queue::enqueue \
  queue=otp-genserver function_id=state::update \
  messageReceiptId=msg-001 \
  data='{ ⟦warn⟧"actor_id": "c1"⟦/warn⟧,
          "scope": "otp:counter", "key": "c1",
          "ops": [{"type":"increment","path":"n","by":100}] }'

⟦dim⟧$ iii trigger state::get scope=otp:counter key=c1
{ "n": 106 }⟦/dim⟧
```

That one command is a durable, per-actor-serialized, retry-backed, idempotency-keyed message send into a persistent state machine. Still, no source file appears anywhere in it. The supervisor is a `worker-compose.yaml` dependency graph, monitors are trigger bindings, and restart intensity is `max_retries` plus a dead-letter queue.

{{< callout label="Three functions that are in no README" >}}

`state::compare-and-set` exists and works, returning `{"swapped": false, "current": …}` on conflict. The correction matters, because the `workflow` worker's own documentation states there is no CAS. It tells you to file an engine feature request instead. That guidance is out of date as of state 0.22.2. `state::barrier` (a fan-in condition for trigger bindings) and `state::claim-namespace` (singleton election over a function prefix) are likewise undocumented. Enumerate `engine::functions::list` before believing any prose about what is missing, including this page.

{{< /callout >}}

## The whole mapping, with the honest column {#rung-2}

{{< tablewrap caption="OTP to iii, and what the translation costs" >}}
| OTP | iii | Status |
| --- | --- | --- |
| GenServer process | `(scope, key)` in `state` | config |
| Process state | The value at that key | config |
| `handle_cast` | `state::update` op-list | config |
| `handle_call` reply | `{old_value, new_value}` | config |
| Mailbox | FIFO queue, `message_group_field` | config |
| `GenServer.cast` | `engine::queue::enqueue` | config |
| `call` timeout | `timeout_ms`, default 30 min | config |
| Optimistic concurrency | `state::compare-and-set` | config |
| Supervisor tree | `worker-compose.yaml` `depends_on` | config |
| `init/1` → `{:ok, _}` | Readiness = registration on the engine | config |
| `rest_for_one` | Cascading stop, reverse dependency order | config |
| `max_restarts` | `max_retries` + backoff → DLQ | config |
| `send_interval` | `cron` binding | config |
| `monitor` | `state` trigger on the scope | config |
| `pg` groups | `pubsub` topics | config |
| ETS | `state` scopes | config |
| `which_children` | `state::list_keys` | config |
| Barrier / join | `state::barrier` as a condition | config |
| Hot code upgrade | Callbacks are config; config hot-reloads | **free** |
| ⟦row class='flag'⟧Restarting a crashed actor | — | **dissolves** |
| ⟦row class='flag'⟧Restart intensity windows | — | **dissolves** |
| ⟦row class='flag'⟧Process registry (name → pid) | — | **dissolves** |
| ⟦row class='flag'⟧Links / EXIT propagation | — | **dissolves** |
| ⟦row class='flag'⟧Mailbox ordering under retry | — | **gap** |
| ⟦row class='flag'⟧Delayed / one-shot send | — | **gap** |
{{< /tablewrap >}}

OTP is famous for making hot code upgrade possible and notorious for making it painful: `code_change/3`, appups, relups. Here the callback is a list of operations in a config entry, and config hot-reloads, which is the capability the table marks *free*. You get it by accident, because you gave up expressing the callback as code.

## The supervisor works perfectly and the work never finishes {#rung-3}

The from-scratch half is three classes: a `Mailbox` (strict FIFO), a `GenServer` (state plus a serialized loop), and a `Supervisor`. That supervisor carries `one_for_one`, `rest_for_one`, and a real restart-intensity window. Restart intensity is about fifteen lines, and it is the thing everyone forgets. Without that window, a crash loop looks the same as a busy system.

```code {caption="scratch/otp.py" tag="pass" tagtext="why ⟦q⟧restart⟦q⟧ dissolves on iii"}
def restart(self) -> None:
    self.state = self._init()   ⟦pass⟧# state is gone; this is the cost⟦/pass⟧
    self.mailbox = Mailbox()    ⟦block⟧# so is anything still queued⟦/block⟧
    self.starts += 1
```

Once you have written *that* line, the mapping table stops being a claim and starts being obvious. On iii there is no such line to write, because the state was never in the process. So nothing needs rebuilding.

The demo runs the shared workflow with one injected provider failure, and the supervisor does its job:

```code {caption="one transient model failure" tag="block" tagtext="everything healthy, nothing delivered"}
supervisor log:
  ⟦warn⟧score crashed: provider error⟦/warn⟧
  score restarted (start #2)
  accept restarted (start #2)          ⟦dim⟧← rest_for_one cascade⟦/dim⟧

final state per child:
  extract   starts=1  {"claims": [...]}
  propose   starts=1  {"hypothesis": "..."}
  score     starts=2  {}
  accept    starts=2  ⟦block⟧{"accepted": null}⟦/block⟧          ⟦block⟧← the work never completed⟦/block⟧
```

Every process is healthy, and the cascade was correct. Still, the run produced nothing, because the restart cleared the mailbox for `score`. That mailbox held the message that caused the crash, so **the restart restored the process and discarded the message**.

{{< callout label="This behavior is OTP, not a bug" >}}

In BEAM the answer is that the sender retries. That sender is usually another supervised process a microsecond away, so nobody notices the cost. With an agentic stage, the sender is a model call you already paid for. Then losing the in-flight message costs a few cents and several seconds to replay. So move the unit of failure off the process and onto the message. That move is the strongest practical argument for the durable-queue translation.

{{< /callout >}}

## Four features that were answers to one question {#rung-4}

**State lives in volatile memory inside something that can die.** Supervision exists to restart that thing, and restart intensity exists to stop supervision from looping forever. Links exist to stop collaborators from acting on state that died with its owner. The registry exists for one more reason: pids are ephemeral and unroutable.

```mermaid {caption="the cascade, and where it stops" tag="pass" tagtext="dissolves"}
flowchart LR
  ram["state in volatile RAM"] --> die["process can die with state"]
  ram --> pid["pid is ephemeral"]
  die --> sup["supervision to restart it"]
  sup --> intensity["restart intensity to bound the loop"]
  die --> links["links so peers don't read stale state"]
  pid --> registry["registry for stable names"]
  durable["state in a durable store"] --> subject["nothing above has a subject"]
  class sup,intensity,links,registry pass
  class durable,subject dim
```

- **Restart.** No process owns the state, so there is nothing to restart: the state is already there. The unit of failure moved to the message, and retries already handle message failure.
- **Restart intensity.** Three retries with exponential backoff, then dead-letter. The dead-letter queue does the same job better: it keeps the poison message and lets you inspect it. Redrive it with `iii::queue::redrive` once you fix the cause. OTP escalates instead and loses the message.
- **Registry.** A registry maps a stable name onto an unstable pid. Here the address *is* the name. `(scope, key)` never goes stale.
- **Links and EXIT.** Links protect collaborators from acting on state that died. But no stale memory exists here to protect against. What survives is cascade for genuine *data* dependencies, which the compose daemon already does.

{{< callout label="Change the question instead" >}}

It is tempting to score this as "iii is missing supervision," but that reading is backwards. Supervision is a solution, not a requirement, and solutions stop looking necessary once you change the problem. So ask what a substrate does with state, and what follows from that answer.

{{< /callout >}}

## Two things you will actually miss {#rung-5}

**Ordering under retry.** A BEAM mailbox keeps order: two messages sent from A to B arrive in send order, always. The queue worker documents its own divergence: a failed FIFO message goes back on the queue via `nack`. That nack keeps the poller running, so a message enqueued *after* the failure can arrive before the retried one.

```mermaid {caption="the reordering window" tag="block" tagtext="genuine gap"}
sequenceDiagram
  participant P as producer
  participant Q as queue
  participant W as worker
  P->>Q: enqueue A
  Q->>W: deliver A
  W--xW: A fails
  W->>Q: nack, backoff 1000ms
  P->>Q: enqueue B
  Q->>W: deliver B
  Note over W: B lands first
  Q-->>Q: retry A
  Q->>W: deliver A
  Note over P,W: BEAM: A then B, always.
  Note over P,W: queue: A then B, unless A stumbles.
```

No configuration closes that gap. Handlers have to be order-independent, or carry sequence numbers and park what arrives early. If your domain has genuine causal chains, that constraint shapes your design, and it is also the strongest argument for staying on BEAM.

**Delayed delivery.** iii has no `Process.send_after`. The queue accepts `delaySeconds` and `visibilityTimeout` "for parity" and ignores both. But `send_after` does four jobs, and three of them already have cover. Call timeouts go to `timeout_ms`, periodic work goes to `cron`, and the queue handles retry backoff natively. That leaves business-time scheduling: a scheduling feature, not a hole in the actor model.

{{< callout label="One landmine that is neither" >}}

Grouped FIFO only applies to *named* queues created through `queue::define`. A plain `durable:subscriber` binding stays globally serial: one actor at a time across the entire system. Same code, same config file, silently 1x instead of 10x. Assert your engine version at boot, the way the harness worker does. That worker refuses to start unless it can ensure its queue.

{{< /callout >}}

## Pseudo-OTP is the point, not the consolation prize {#takeaway}

{{< takeaway >}}

**The translation is real but partial, and the partiality is informative.** A GenServer falls out of three declarations, and a supervision tree falls out of a `depends_on` graph. Then monitors, timers, process groups, ETS and barriers are all trigger bindings or state scopes. But restart, restart intensity, the registry and links have no referent at all. That leaves ordering under retry and delayed delivery, the two places you give something up.

**The mailbox is what you lose.** Going in, the interesting gap looked like supervision, and supervision dissolves. What you actually lose is strict FIFO between two endpoints. The durable-queue translation cannot give it back, because its own retry mechanism breaks the order.

**Then ask whether actors were the right lens at all.** Supervision assumes failure is crash-stop and detectable. But a confident wrong answer exits zero and returns a well-formed payload. Nothing in the from-scratch implementation would notice it, and nothing in the iii translation would either. OTP offers superb machinery for the failure mode agents mostly do not have.

{{< /takeaway >}}

That last point is why this is a series rather than an essay. The same incident-analysis workflow runs over a [blackboard](/iii-blackboard/), where control is opportunistic and partial results are a legitimate outcome. It also runs over an [event log](/iii-event-sourcing/), where history is the system and replay is the debugging surface. Both answer pressures that agent systems really do have. Read them next.
