---
title: Building a Harness with iii
seo_title: Building a Harness with iii · Harness Engineering · Ian Johnson
description: The harness is the graph, not the agent. Six worker nodes over a durable queue turn a topic into a briefing on its neighboring disciplines, with exactly one agent loop in the whole system. By Ian Johnson.
social_title: Building a Harness with iii
social_description: The harness is the graph, not the agent. Six worker nodes, one durable queue, and exactly one agent loop in the whole system.
twitter_description: The harness is the graph, not the agent. Six nodes, one durable queue, one agent loop.
og_type: article
author: Ian Johnson
voice_register: informational
voice_english: ste
voice_first_person: 'exempt: reviewed 2026-08-27, kept impersonal by author decision'
fonts: mono
styles:
- letterpress/core-diagrams.css
- letterpress/links.css
layout: letterpress
eyebrow:
- Harness Engineering
- Building a harness with iii
- Six nodes, one queue
headline: The harness is the *graph*, not the agent
standfirst: 'The default mental picture of an AI system is one agent with many tools. The other shape is many small nodes with one job each, wired together through a durable queue. In that shape the model call is just what happens inside some of them. This is that shape built end to end: a topic goes in, a briefing on its neighboring disciplines comes out. Exactly one agent loop runs in the entire system.'
provenance:
- companion repo · [`github.com/tacoda/iii-concept-expander`](https://github.com/tacoda/iii-concept-expander)
- substrate · [iii](https://iii.dev) · 6 pipeline nodes (1 TypeScript, 5 Python) · 5 managed infra workers · `ANTHROPIC_API_KEY`
- the job · intake a topic, research it, name the adjacent disciplines, write the briefing
- the shape · asynchronous end to end · `/expand` returns immediately · poll `/result` to watch the stage advance
- substitutions · web search = whatever tool your domain needs · the four LLM nodes = your own stages
signals:
- swatch: warn
  term: Node
  desc: A worker with one job. Registers functions, subscribes to a queue topic, and knows nothing about its neighbors.
- swatch: block
  term: Queue
  desc: The durable handoff. Publishing a queue topic is the only way one node reaches the next.
- swatch: pass
  term: State & traces
  desc: The job object every node reads and writes, and the spans and logs that make the run legible afterward.
mermaid: true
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
  meter_label: The shape
  aria_label: The shape
  title: The shape
  heading: One agent with six tools, or six nodes with one job each
  thesis: Both shapes solve this problem. They fail differently, and the failure modes are the reason to choose deliberately rather than by habit.
  chips: []
- id: rung-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: The engine
  aria_label: Step 1 of 5
  title: The engine
  heading: What you get before you write anything
  thesis: The infrastructure a pipeline like this needs is queue, state, HTTP, configuration, and observability. In iii those are workers you declare rather than services you stand up.
  chips:
  - kind: config
    label: engine
    text: config.yaml
  - kind: config
    label: per-worker
    text: config/\*.yaml
- id: rung-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: A node
  aria_label: Step 2 of 5
  title: A node
  heading: Register a function, subscribe to a topic, publish the next one
  thesis: A node is not a class hierarchy or a framework subclass, but a connection, a handler, and a trigger. Five Python nodes and one TypeScript node in this pipeline share the same three-line skeleton.
  chips:
  - kind: agent
    label: py
    text: register_worker · InitOptions
  - kind: agent
    label: ts
    text: registerWorker
  - kind: config
    label: trigger
    text: durable:subscriber
- id: rung-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: The handoff
  aria_label: Step 3 of 5
  title: The handoff
  heading: The queue carries a job id, and nothing else
  thesis: 'Every message on the wire is `{"job_id": "..."}`. The actual work product lives in the state store under that id. Each node reads it, adds its piece, and advances the stage.'
  chips:
  - kind: block
    label: topic
    text: expand.plan → research → neighbors → synthesis
  - kind: make
    label: state
    text: 'scope: jobs · key: job_id'
- id: rung-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: The agent node
  aria_label: Step 4 of 5
  title: The agent node
  heading: One node runs a loop, and its tool is another node
  thesis: '`research-worker` is the only node that cannot know in advance how much work it needs. It gets a real agent loop, and the tool that loop calls is a function id on a different worker.'
  chips:
  - kind: agent
    label: node
    text: research-worker
  - kind: cmd
    label: tool
    text: tools::web_search
  - kind: config
    label: loop
    text: tool_runner · until_done
- id: rung-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Driving it
  aria_label: Step 5 of 5
  title: Driving it
  heading: Three ways in, one of them for debugging
  thesis: You reach the same pipeline over HTTP, from the CLI, or from a script. The CLI hits one node at a time, and the script does the whole thing. The middle one is the one you will use most while building.
  chips:
  - kind: config
    label: http
    text: :3111/expand · /result
  - kind: cmd
    label: cli
    text: iii trigger
  - kind: make
    label: script
    text: scripts/expand.sh
- id: tradeoffs
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Tradeoffs
  aria_label: Tradeoffs
  title: Tradeoffs
  heading: When to reach for a graph, and when not to
  thesis: This shape is not better than one agent with good tools, only better at some things and worse at others. The honest version of that list is short.
  chips: []
footer:
- '**Building a Harness with iii**, six nodes and one queue. **Ian Johnson**, *Harness Engineering*.'
- Companion repo · [`github.com/tacoda/iii-concept-expander`](https://github.com/tacoda/iii-concept-expander)
- Related · [Building a harness with pi](/pi-harness/) · [Promotion to the harness](/harness/) · [The factory](/factory/)
- 'Colour encodes the part: <span style="color:var(--gold-ink)">node</span> · <span style="color:var(--brick)">queue</span> · <span style="color:var(--forest)">state &amp; traces</span>.'
---

## One agent with six tools, or six nodes with one job each {#rung-0}

```mermaid {caption="the pipeline" tag="block" tagtext="every arrow is a durable publish"}
flowchart TD
  req["POST /expand {topic}"] --> api["api-worker"]
  api -- expand.plan --> planner["planner-worker · LLM: topic → research angles"]
  planner -- expand.research --> researcher["research-worker · agent loop: tools::web_search ×N"]
  researcher -- expand.neighbors --> neighbors["neighbors-worker · LLM: adjacent disciplines"]
  neighbors -- expand.synthesis --> synth["synthesis-worker · LLM: related topics + how they relate"]
  synth -- "state: done" --> read["api-worker reads state"]
  read --> res["POST /result {job_id}"]
  class api,planner,neighbors,synth,read warn
  class researcher pass
  class req,res dim
```

Little of this is agentic. Four of the five model-calling nodes are one constrained LLM call with a fixed input and output shape. Only `research-worker` runs a real loop, because only research needs one: the number of searches is not knowable in advance. Everything else is a transformation that happens to use a model.

{{< tablewrap caption="the two shapes, honestly compared" >}}
| Property | One agent, six tools | Six nodes, one queue |
| --- | --- | --- |
| Time to first version | **Faster.** One file, one prompt | Slower. Six workers and a config |
| Where a failure lands | Somewhere in a long transcript | **On one node, with its topic and job id** |
| Retry granularity | The whole task | **The failed stage** |
| Crash mid-run | The run is gone | **The queue still holds the handoff** |
| Cost control | One model for everything | **Per-node model and effort** |
| Long-running work | Bounded by one session | **Bounded by nothing; it is a queue** |
| ⟦row class='flag'⟧Where reasoning happens | Everywhere, continuously | Only where you put it, which is also the cost |
{{< /tablewrap >}}

{{< callout label="The honest case against this shape" >}}

That last row cuts both ways. A pipeline cannot decide it needs a seventh stage, because you decided the stages when you drew the graph. If the work varies in structure from run to run, one agent with good tools will beat a fixed graph. That mismatch is not one durability can fix. Reach for this shape when the *stages* are stable and the *content* is not.

{{< /callout >}}

## What you get before you write anything {#rung-1}

```code {caption="config.yaml · the entire infrastructure declaration" tag="pass" tagtext="five managed workers"}
⟦dim⟧# Only managed infrastructure workers live here. The 6 custom pipeline nodes⟦/dim⟧
⟦dim⟧# (api, planner, research, neighbors, synthesis, tools) self-connect as local⟦/dim⟧
⟦dim⟧# processes so their ANTHROPIC_API_KEY comes from the host env, never git.⟦/dim⟧
workers:
  - name: iii-observability
  - name: configuration
  - name: state
  - name: queue
  - name: http
```

Five lines. Each one expands into a real subsystem configured in `config/`. The HTTP server binds `0.0.0.0:3111` with a request timeout and a concurrency limit. The state store then enables trigger fan-out. The queue picks a persistence adapter. Meanwhile, observability turns on traces, metrics, and logs under the service name `concept-expander`.

The comment matters as much as the config. This file deliberately leaves the pipeline nodes *out*, because they need `ANTHROPIC_API_KEY` and git tracks the file. They self-connect as local processes and read the key from the host environment. To run a node as an engine-managed microVM instead, ship an `iii.worker.yaml`: the manifest's `env:` map injects the key.

{{< takeaway label="The line worth drawing" >}}

Declared infrastructure goes in the repo. Anything that needs a secret stays out of it until a manifest exists to inject that secret. That split is visible in this config, and getting it wrong is how keys end up in git history.

{{< /takeaway >}}

## Register a function, subscribe to a topic, publish the next one {#rung-2}

```code {caption="workers/planner-worker/src/planner_worker.py" tag="warn" tagtext="a whole node"}
⟦dim⟧"""Node 1: break the incoming topic into concrete research angles."""⟦/dim⟧
import os

import anthropic
from iii import register_worker, InitOptions
from iii_helpers.observability import Logger

worker = register_worker(
    os.environ.get("III_URL", "ws://localhost:49134"),
    InitOptions(worker_name="planner-worker"),
)
logger = Logger()
client = anthropic.Anthropic()      ⟦dim⟧# ANTHROPIC_API_KEY from host env⟦/dim⟧


def get_job(job_id: str) -> dict:
    return worker.trigger(
        {"function_id": "state::get", "payload": {"scope": "jobs", "key": job_id}}
    ) or {}


def publish(topic: str, job_id: str) -> None:
    worker.trigger(
        {"function_id": "⟦block⟧iii::durable::publish⟦/block⟧",
         "payload": {"topic": topic, "data": {"job_id": job_id}}}
    )
```

Everything a node can do to the outside world goes through `worker.trigger` with a `function_id`. Reading state is `state::get`, and writing it is `state::set`. Handing off is `iii::durable::publish`, and calling another node's capability is that node's function id. One verb, and the id says which subsystem you are talking to.

The consequence is that nodes have no imports of each other. `planner-worker` does not know `research-worker` exists: it publishes to `expand.research` and stops caring. Because of that decoupling, you can restart, redeploy, or rewrite one node on its own, in a different language. One of these six is TypeScript and the other five are Python for that reason.

{{< callout label="The tradeoff hiding in that decoupling" >}}

Nothing checks that `expand.research` has a subscriber. Publish to a queue topic nobody listens to and the job stops advancing, with no error anywhere. That silence is the cost of a string-keyed graph, which is why the `stage` field in rung 3 is not optional bookkeeping.

{{< /callout >}}

## The queue carries a job id, and nothing else {#rung-3}

```code {caption="workers/api-worker/src/worker.ts · intake" tag="block" tagtext="202, then the queue takes over"}
const jobId = randomUUID();
logger.info('accepted expand job', { jobId, topic });

await worker.trigger({
  function_id: 'state::set',
  payload: {
    scope: 'jobs', key: jobId,
    value: { status: 'pending', topic, ⟦pass⟧stage: 'plan'⟦/pass⟧ },
  },
});

⟦dim⟧// Hand off to the first pipeline node via the durable queue.⟦/dim⟧
await worker.trigger({
  function_id: '⟦block⟧iii::durable::publish⟦/block⟧',
  payload: { topic: 'expand.plan', data: { job_id: jobId } },
});

return {
  ⟦pass⟧status_code: 202⟦/pass⟧,
  body: { job_id: jobId, status: 'pending' },
  headers: { 'Content-Type': 'application/json' },
};
```

The intake returns `202` at once. The request cannot wait for research to finish, because this pipeline runs for minutes. So the caller gets an id, the queue drives the rest, and `/result` reports where it has got to.

### Why the payload is a pointer and not the data

{{< sequence >}}
block | Message size | Research findings are long. Putting them on the queue makes every message large, and every retry re-delivers all of it.
pass | One writer | The job object has a single owner at a time, the node currently handling that stage. Reading and writing it is a get and a set, not a merge.
pass | Inspectable | The whole state of a run is one key in one scope. Polling `/result` is just reading it, and so is debugging.
warn | The catch | Two nodes handling the same job concurrently would clobber each other. This pipeline is strictly sequential, so that clash does not arise. A fan-out stage would need the merge this design avoids.
{{< /sequence >}}

The `stage` field is what makes a stalled run diagnosable. A job sitting at `research` for ten minutes tells you which node to look at. It also names the stage whose subscriber never started, so you learn why nothing is happening. Without that field, a pipeline that stops looks exactly like a pipeline that is slow.

## One node runs a loop, and its tool is another node {#rung-4}

```code {caption="workers/research-worker/src/research_worker.py" tag="pass" tagtext="the tool is a node"}
@beta_tool
def web_search(query: str) -> str:
    """Search the web for current information about a query.

    Args:
        query: A focused search query.
    """
    logger.info(f"web_search -> tools-worker: {query!r}")
    return worker.trigger(
        {"function_id": "⟦warn⟧tools::web_search⟦/warn⟧", "payload": {"query": query},
         "timeout_ms": 170_000}
    ) or ""


def research_handler(payload: dict) -> None:
    ...
    runner = client.beta.messages.tool_runner(
        model=MODEL,
        max_tokens=8000,
        output_config={"effort": "high"},
        tools=[web_search],
        system=(
            "You are a research agent. Investigate the topic along the given angles, "
            "using the web_search tool as needed to ground yourself in current, factual "
            "information. Produce concise notes capturing key concepts, findings, and any "
            "fields or disciplines the topic touches. ⟦warn⟧Do not write a final essay yet.⟦/warn⟧"
        ),
        messages=[{"role": "user", "content": f"Topic: {topic}\n\nResearch angles:\n{angle_list}"}],
    )
    final = runner.until_done()
    findings = "".join(b.text for b in final.content if b.type == "text")

    job["findings"] = findings
    job["stage"] = "neighbors"
    set_job(job_id, job)
    ⟦block⟧publish("expand.neighbors", job_id)⟦/block⟧
```

The tool function body is one `worker.trigger`. The model thinks it is calling `web_search`. The real event is a message to `tools-worker`, which owns the search capability for the whole system. Swapping the search provider then changes one node, and no other node notices. The generous `timeout_ms` is there because a cross-node tool call is a network round trip, not a function call.

### The sentence doing the most work

**"Do not write a final essay yet."** Without that line, a capable model reads "research this topic" and delivers a polished writeup. That writeup then becomes the input to three more stages, each of which wants to write its own. The instruction that holds a stage inside its scope is usually a prohibition, not a description, and every node's prompt here carries one.

{{< takeaway label="Put the loop where the uncertainty is" >}}

Agent loops are expensive and hard to observe. Four of these six nodes do not need one, so they do not get one. Decide per node instead of making the whole system agentic because one part of it has to be. That choice is most of what keeps this shape affordable and debuggable.

{{< /takeaway >}}

## Three ways in, one of them for debugging {#rung-5}

```code {caption="two terminals, then a topic" tag="pass" tagtext="local development"}
export ANTHROPIC_API_KEY=sk-ant-...

⟦dim⟧# terminal 1 — start the engine + managed infra workers⟦/dim⟧
iii --config config.yaml

⟦dim⟧# terminal 2 — start the 6 pipeline nodes (installs deps on first run)⟦/dim⟧
./scripts/dev.sh

⟦dim⟧# one-shot: kick off a topic, poll to completion, print the summary⟦/dim⟧
./scripts/expand.sh "cellular automata"
```

You can also call one node directly, through the engine:

```code {caption="call one node directly, through the engine" tag="warn" tagtext="the debugging affordance"}
iii trigger http::expand --json '{"body":{"topic":"cellular automata"}}'
iii trigger http::result --json '{"body":{"job_id":"<id>"}}'
```

You can invoke any node's function by id with a synthetic payload, skipping the HTTP layer and earlier stages. So a broken synthesis stage is reproducible. Trigger `synthesis` against a job id that already has findings, and skip the four minutes of research. In a monolithic agent the equivalent is replaying a transcript and hoping.

### What the observability config buys

{{< sequence >}}
pass | Traces | The observability worker exports OpenTelemetry spans at full sampling to memory for local work. A run is a tree across six processes rather than six unrelated log streams.
pass | Logs | Every node uses the same `Logger` helper, so `logger.info("research complete; handing to neighbors node")` lands correlated with the span that emitted it.
warn | The default | Exporter is `memory` and sampling is `1.0`. Both are correct for development and wrong for production, so change them before this ever handles real volume.
{{< /sequence >}}

## When to reach for a graph, and when not to {#tradeoffs}

### Reach for it when

- **The stages are stable.** You can name them before you start, and they do not change per run.
- **The work outlives a session.** Minutes to hours, where "keep an agent loop open" stops being an answer.
- **Stages deserve different budgets.** A planner is a cheap call; research is expensive. So one model and one effort level for both is waste at one end and a constraint at the other.
- **Partial progress is worth keeping.** If losing four minutes of research to a crash in synthesis is unacceptable, the durable handoff is the whole reason to be here.

### Do not reach for it when

- **The structure varies per run.** A fixed graph cannot decide it needs a different shape today, and that gap is disqualifying.
- **The whole thing takes ten seconds.** The queue, the state store, and six processes are pure overhead against one call that finishes before the infrastructure finishes starting.
- **You have not proved the pipeline yet.** Write it as one agent first. Then split it when a stage starts deserving its own budget, its own retry, or its own language.

{{< callout label="The failure this shape does not fix" >}}

Durability protects the handoff, not the content. If `neighbors-worker` returns a confident list of subtly wrong disciplines, the queue delivers that wrongness to synthesis with perfect reliability. Then the briefing at the end is fluent and incorrect. Every node is a place where a model can be plausibly wrong. Still, the topology changes none of that risk. It changes only how fast you can find which node did it.

{{< /callout >}}

### Where this sits

{{< sequence >}}
warn | pi | [Building a harness with pi](/pi-harness/) is the opposite construction: take one existing agent and subtract until it fits a new domain. One process, one loop, six extension surfaces.
block | This page | Compose from parts instead. Many processes, one loop total, and the wiring is the artifact you are designing.
pass | The factory | [A lights-on factory](/factory/) is this shape applied to software delivery. Governance gates and provenance sit on the same queue, which takes a tracker card and returns a merged pull request.
{{< /sequence >}}

{{< takeaway label="The one-sentence version" >}}

Known stages, unknown content: make the wiring durable, and put the agent loop only where the uncertainty lives.

{{< /takeaway >}}
