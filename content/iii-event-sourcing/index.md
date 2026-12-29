---
title: Event Sourcing for Agents
seo_title: Event Sourcing for Agents · Harness Engineering · Ian Johnson
description: An agent transcript already is an append-only event log. Built twice, as iii configuration and from scratch, including the silent concurrency hazard that cost two writers their events. By Ian Johnson.
social_title: Event Sourcing for Agents
social_description: The log being ordered does not make your projections ordered. A silent corruption, found by building it twice.
twitter_description: The log is ordered. The notifications are not. That gap is where wrong dashboards come from.
og_type: article
author: Ian Johnson
voice_register: informational
voice_english: ste
voice_first_person: 'exempt: reviewed 2026-08-27, kept impersonal by author decision'
fonts: mono
styles:
- letterpress/core.css
- letterpress/links.css
- letterpress/iii-links.css
layout: letterpress
eyebrow:
- Harness Engineering
- One workflow, three architectures
- 3 of 3 · Event sourcing
headline: Your agent transcript is *already* an event log
standfirst: Event sourcing derives state instead of storing it. Its authoritative record is an append-only log of what happened. Every read model is a fold over that log. An agent system produces such a log whether or not it means to. So the choice is not whether to have one, but what you get out of it. Commit to the log and you gain replay, projections and an audit trail. Ignore it and you keep a chat history you grep when something breaks.
provenance:
- companion repo · [`github.com/tacoda/iii-event-sourcing`](https://github.com/tacoda/iii-event-sourcing)
- built twice · once as [iii](https://iii.dev) configuration, once from scratch in stdlib Python
- 'the workload · the same incident analysis all three repos run : extract claims, propose an explanation, score it, accept'
- verification · every iii command shown was executed against a live engine (0.22.0) before it was written down
- tests · `8 passed`, offline and deterministic
signals:
- swatch: warn
  term: The log
  desc: Append-only, ordered by an explicit parent chain. The only authoritative record.
- swatch: pass
  term: Projection
  desc: 'A read model: a pure fold over the log. Disposable, rebuildable, never authoritative.'
- swatch: block
  term: Notification
  desc: At-least-once and unordered. A doorbell, not data, and the source of the hazard below.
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
  heading: State as a fold, not a cell
  thesis: '"What is the state" and "how did it get that way" stop being two questions with two levels of support.'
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
  heading: An event store wearing a chat-shaped label
  thesis: The docs call `session-manager` a conversation store. Without modification, it is also a correct event log.
  chips: []
- id: rung-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: The hazard
  aria_label: Step 2 of 5
  title: The hazard
  heading: Two writers, two success responses, one surviving event
  thesis: The dangerous kind of missing feature is the one with a convincing near-miss rather than the one that errors.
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
  heading: Four lines that upstream doesn't have
  thesis: Writing the missing feature by hand settles how missing it is.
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
  heading: Four findings, one of which applies everywhere
  thesis: The ordering finding is about every event-sourced system with an asynchronous notification channel, not about iii.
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
  heading: You already have the log. Decide whether it counts.
  thesis: The work is committing to the log being authoritative and getting the ordering discipline right, not producing events.
  chips: []
footer:
- '**Event Sourcing for Agents**, the log is the system. **Ian Johnson**, *Harness Engineering*.'
- Companion repo · [`github.com/tacoda/iii-event-sourcing`](https://github.com/tacoda/iii-event-sourcing)
- One workflow, three architectures · [Actors & supervision](/iii-for-otp-practitioners/) · [Blackboard](/iii-blackboard/) · **Event sourcing**
- 'Colour encodes the part: <span style="color:var(--gold-ink)">the log</span> · <span style="color:var(--forest)">projection</span> · <span style="color:var(--brick)">notification</span>.'
---

## State as a fold, not a cell {#rung-0}

A write never updates a value in place. It appends `HypothesisScored{confidence: 0.86}` to a stream, and the current confidence is whatever the fold over that stream returns. Because every read model derives from the log, it stays disposable and rebuildable. If a projection has a bug, fix the fold and replay instead of migrating corrupted rows.

{{< tablewrap caption="what changes when the log is authoritative" >}}
|  | State-in-place | Event-sourced |
| --- | --- | --- |
| Current value | Read a row | Fold a stream (or read a projection) |
| History | Whatever you remembered to log | **The system itself** |
| Fixing a bad read model | Data migration | Fix the fold, replay |
| "Why is it like this?" | Forensics | **A query** |
| Storage | Bounded by state size | Grows forever |
| ⟦row class='flag'⟧Cost of a schema change | One migration | Old events are immutable (the fold carries every version, forever) |
{{< /tablewrap >}}

{{< callout label="Why this suits agents in particular" >}}

With deterministic code, replay is a debugging convenience, because you can always run the code again. With a model in the loop you *cannot*: a second run gives you a different run. Because of that, the log is the only record of what the agent saw and decided. That record moves replay from a convenience to the debugging surface you depend on. So here that unbounded growth buys replay, and elsewhere it often does not.

{{< /callout >}}

## An event store wearing a chat-shaped label {#rung-1}

A stream is a session. An event is a `custom` entry whose `custom_type` names the event type. That field is a real discriminator slot, not a type you smuggle into the payload. Ordering is an explicit `parent_id` chain, and the engine returns it on every append. So the log is a linked list rather than a timestamp-sorted bag.

```code {caption="appending a domain event" tag="warn" tagtext="custom_type is the event type"}
iii trigger session::append session_id=$SID \
  message='{"role":"custom",
            ⟦warn⟧"custom_type":"ClaimRecorded"⟦/warn⟧,
            "content":[{"type":"text","text":"{\"claim\":\"one consumer attached\"}"}],
            "timestamp":1717800000000}'

⟦dim⟧{ "entry_id": "e_45d958d6…", "parent_id": "e_5e3d1086…", "timestamp": … }⟦/dim⟧
```

{{< tablewrap caption="event sourcing, mapped and verified" >}}
| Concept | iii | Status |
| --- | --- | --- |
| Stream | a session; aggregate identity in `metadata` | config |
| Event type | `custom_type` on the entry | config |
| Ordering | explicit `parent_id` chain | config |
| Read the log | `session::messages`, already in chain order | config |
| Projection | `session::message-added` binding → `state` scope | config |
| Per-aggregate filter | `metadata` subset match on the binding | config |
| Fork / what-if replay | `session::fork` | config |
| Aggregate version guard | `state::compare-and-set` , *not* in the log | config |
| ⟦row class='flag'⟧Optimistic concurrency on append | — | **absent** |
{{< /tablewrap >}}

## Two writers, two success responses, one surviving event {#rung-2}

`session::append` has no conditional write. Pass `expected_revision` and the engine accepts the parameter, ignores it, and appends anyway. So your concurrency control does nothing, and nothing reports it.

```code {caption="the near-miss" tag="block" tagtext="accepted. ignored."}
$ iii trigger session::append session_id=$SID ⟦block⟧expected_revision=3⟦/block⟧ message=…
⟦dim⟧{"entry_id": "e_399c8b87…", "parent_id": "e_20ec1d48…"}⟦/dim⟧   ⟦block⟧← appended regardless⟦/block⟧
```

`parent_id`, meanwhile, *is* real, and the engine *does* validate it: an unknown parent returns `session/parent_not_found`. So it looks exactly like the conditional-append primitive. It isn't. Two writers appending at the same parent both succeed:

```code {caption="the corruption" tag="block" tagtext="both writers got a 200"}
writer A -> e_fd3ce7e1ffe6   (parent e_9da6…)   ⟦pass⟧ok⟦/pass⟧
writer B -> e_cad909ed44b3   (parent e_9da6…)   ⟦pass⟧ok⟦/pass⟧

$ iii trigger session::messages session_id=$SID
  … e_9da67bbfd6c1  {"confidence":0.86}
  … ⟦warn⟧e_cad909ed44b3  {"claim":"writer B"}⟦/warn⟧
                                       ⟦block⟧← A is not here⟦/block⟧

$ iii trigger session::get-message entry_id=e_fd3ce7e1ffe6
  ⟦dim⟧{"id":"e_fd3ce7e1ffe6", "message":{…"writer A"…}, "revision": 0}⟦/dim⟧
```

A's event is durable, and you can fetch it by id, but it sits on a sibling branch. `session::messages` does not walk that branch, so no projection reading the ordinary way will ever see A's event. Still, A's writer received a success response, and nothing anywhere reports a problem.

{{< callout label="The operational consequence" >}}

The version guard has to live in `state`, and the order is not negotiable: **compare-and-set first, append second.** Append first and you have written an event you cannot un-append. The log is append-only, which is the point, so a concurrency mistake is permanent. There is also no branch enumeration: `session::leaves` does not exist, and the engine ignores `include_branches`. So you can recover an orphaned entry only if you already know its `entry_id`.

{{< /callout >}}

## Four lines that upstream doesn't have {#rung-3}

```code {caption="scratch/eventstore.py" tag="pass" tagtext="real optimistic concurrency"}
def append(self, stream, type, payload, *, expected_version=None) -> Event:
    log = self._streams.setdefault(stream, [])
    ⟦pass⟧if expected_version is not None and expected_version != len(log):⟦/pass⟧
        ⟦pass⟧raise Conflict(f"{stream}: expected {expected_version}, found {len(log)}")⟦/pass⟧
    event = Event(seq=len(log) + 1, type=type, payload=payload, stream=stream)
    log.append(event)
    self._notify(event)
    return event
```

Four lines. So the absence stands out because the feature is easy to write. But the convincing near-miss makes it dangerous rather than just missing.

The more valuable half of the from-scratch build is the `UnreliableBus`. That bus is a notification channel that is at-least-once and unordered *on purpose*, because `session-manager` documents that contract for itself. That bus lets one test prove the most transferable finding in this series:

```code {caption="the headline test" tag="block" tagtext="same events, same fold, different answers"}
_seed(store)                       ⟦dim⟧# 4 events, appended in order⟦/dim⟧
bus.drain(lambda e: (naive_handler(e), doorbell_handler(e)))

truth = Projection("truth", incident_fold).rebuild(store.read(STREAM))

assert ⟦pass⟧doorbell.state == truth⟦/pass⟧    ⟦dim⟧# re-reads the ordered log. correct.⟦/dim⟧
assert ⟦block⟧naive.state    != truth⟦/block⟧    ⟦dim⟧# folds in arrival order. corrupted.⟦/dim⟧
assert len(naive.state["claims"]) != len(truth["claims"])
```

Identical events. Identical fold function. One projection is right and one is silently wrong. The only difference is whether it trusted the delivery order. Neither case raises an exception, and the wrong projection just reports a wrong number.

## Four findings, one of which applies everywhere {#rung-4}

- **An ordered log does not give you ordered projections.** iii orders its log by the parent chain. The docs call its notifications "at-least-once and unordered". Those two facts live in different documents, and the gap between them is where wrong dashboards come from. Check both guarantees in whatever you are using, because almost nobody states them in the same place.
- **Treat the notification as a doorbell, not as data.** Re-read the ordered log on every notification, and you are immune to reordering, duplication and gaps. That immunity costs one read per event. Fold the delivered event directly and you are fast and wrong. Both implementations arrived at the same rule independently.
- **A near-miss is worse than an absence.** A missing feature makes you build something. But a feature that accepts your parameter and then ignores it makes you believe you have a guard. The parameter next to it does validate, which is what makes the pair convincing. Test that your concurrency control rejects a conflicting write.
- **Replay is worth more with a model in the loop.** Fork the stream just before a model call, then replay it with a different prompt. That loop beats re-running and hoping, because a re-run does not reproduce the run.

## You already have the log. Decide whether it counts. {#takeaway}

{{< takeaway >}}

**Agent systems are event-sourced whether or not they mean to be.** The transcript is an append-only record of what happened. So event sourcing is the decision to treat that transcript as the source of truth rather than as a log file. It also means deriving read models from the log instead of maintaining them alongside it.

**On iii, the store is already there and the concurrency control is not.** `session-manager` gives you streams, typed events, chain ordering, projections via trigger bindings, and fork-for-replay. It does not give you conditional append. It accepts `expected_revision` and ignores it, and concurrent appends branch silently. Put the version in `state`, compare-and-set before you append, and never the other way round.

**Write the ordering test before you write the projection.** A projection that folds in arrival order is correct in development and correct under light load. Then it is wrong the first time anything retries, and it never raises. So you find out only by delivering events out of order and asserting that the projection still matches the log.

{{< /takeaway >}}

The series runs the same incident-analysis workflow over [actors and supervision](/iii-for-otp-practitioners/), a [blackboard](/iii-blackboard/), and an event log. That is three architectures, one task, two implementations each. Across all three, iii supplies more of each model than expected. Its gaps are consistently the parts that fail without an error rather than with one.
