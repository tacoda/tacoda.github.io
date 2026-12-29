---
title: The Factory
seo_title: The Factory · Harness Engineering · Ian Johnson
description: 'Anatomy of a lights-on factory: one model dependency, a pure derive function, and a durable queue. A harness by definition, a factory by operation, a queue by design. From Harness Engineering by Ian Johnson.'
social_title: The Factory · Harness Engineering
social_description: 'Anatomy of a lights-on factory: one model dependency, a pure derive function, and a durable queue.'
twitter_description: 'Anatomy of a lights-on factory: one model dependency, a pure derive function, and a durable queue.'
og_type: article
author: Ian Johnson
voice_register: informational
voice_english: ste
voice_first_person: 'exempt: reviewed 2026-08-27, kept impersonal by author decision'
voice_subject: third-party
fonts: mono
styles:
- letterpress/factory.css
layout: letterpress
eyebrow:
- Harness Engineering
- A lights-on factory
- Anatomy of a running system
headline: A harness by definition, a factory by operation, *a queue by design*
standfirst: 'A *lights-on factory*: it takes a tracker card and returns a merged pull request. Its lights are on in two distinct senses. First, gates raise a decision to a human *before* the factory acts. After the action, observability and provenance record what happened. Autonomy is a separate dial. The whole thing is about 5,300 lines of Python: three runtime dependencies, one model dependency, sixteen job handlers, seven seams, 193 tests. Nothing in it knows what the code it delivers is *for*. There is no product vocabulary, no business rules, no domain types. That absence is deliberate design. The factory is the machinery. Everything domain-specific lives in the target repo''s charter, where its owners change it. The five rungs below ascend in build order: one dependency, one pure function, one durable queue, one writer per card, one lit loop.'
provenance:
- harness surface · ~5,300 lines of Python · 3 runtime deps (fastapi · uvicorn · pyyaml) · 1 model dep · 16 job handlers · 7 seams · 193 tests · state is files
- substitutions · `make` = your task runner · `PROJ-000` = your issue key · tracker and code host = whatever you already run
signals:
- swatch: warn
  term: Deterministic
  desc: A pure function or a gate decides. No inference, no spend, unit-testable.
- swatch: block
  term: Model turn
  desc: The expensive, non-deterministic move. Spent only where the work needs inference.
- swatch: pass
  term: Durable
  desc: 'A persisted artifact: a file the queue can resume from and an auditor can read.'
byline_role: ', author of *Harness Engineering* · tacoda.dev'
toc_label: The five rungs
sections:
- id: rung-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: One dependency
  aria_label: Complexity 1 of 5
  title: One dependency
  heading: The smallest model dependency that does the job
  thesis: 'This harness reaches for exactly one library to run an agent: the Claude Agent SDK. That SDK *is* Claude Code, the harness this shop already prefers. Frameworks are not the problem. Point it at a directory and it loads the target repo''s charter, hooks, skills and MCP servers natively. So everything a framework would add on top is already there or not needed yet.'
  chips:
  - kind: config
    label: dep
    text: claude-agent-sdk\>=0.1
  - kind: rule
    label: seam
    text: providers/base.py · ModelProvider
  - kind: agent
    label: impl
    text: providers/claude_sdk.py
  - kind: agent
    label: impl
    text: providers/stub.py
  - kind: config
    label: config
    text: FACTORY_MODEL · FACTORY_MODEL_API_KEY
- id: rung-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: Pure function
  aria_label: Complexity 2 of 5
  title: Derive, don't remember
  heading: Derive, don't remember
  thesis: The daemon holds no opinion about where a card is. Every tick it reads current external state and hands a snapshot to a pure function. That function returns at most one action to enqueue. This is the controller model. If the daemon dies mid-run, external state stays as it was, and the next tick resumes from it.
  chips:
  - kind: rule
    label: pure
    text: harness/derive.py · derive_action
  - kind: rule
    label: pure
    text: derive.py · route_feedback
  - kind: make
    label: loop
    text: harness/reconciler.py · tick
  - kind: rule
    label: seam
    text: Tracker · CodeHost
  - kind: gate
    label: guardrail
    text: per-issue at-most-one-active
  - kind: gate
    label: guardrail
    text: poison guard
- id: rung-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: Durable queue
  aria_label: Complexity 3 of 5
  title: The queue is the design
  heading: The queue is the design, not the plumbing
  thesis: 'Every property this factory needs turns out to be a queue property. Resume after a crash? A lease. Survive a transient failure? Bounded retries with backoff. Stop a wedged card from burning money forever? A dead-letter. Know what a card cost? A field on the job. Limit how many agents run at once? The size of the pool. Get all of it in about 200 lines of Python over files on disk: no broker, no database, no daemon but your own.'
  chips:
  - kind: rule
    label: seam
    text: queue/store.py · Queue
  - kind: make
    label: impl
    text: queue/file_store.py · FileStore
  - kind: config
    label: model
    text: queue/job.py · Job · JobState
  - kind: make
    label: pool
    text: queue/worker.py · WorkerPool
  - kind: gate
    label: ctx
    text: worker.py · Context.save / bill
  - kind: cmd
    label: registry
    text: queue/registry.py
- id: rung-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: Concurrency
  aria_label: Complexity 4 of 5
  title: One writer per card
  heading: One writer per card, parallel everywhere else
  thesis: Four agents run at once here, and none of them can collide. The serialization point sits in the leasing function, not in anyone's prompt. Per-card single-writer in the queue, a git worktree per card, a container namespace per card, and a bounded pool that *is* the backpressure. The operator's controls arrive as files, because the board and the daemon are different processes.
  chips:
  - kind: gate
    label: gate
    text: file_store._next_ready
  - kind: rule
    label: policy
    text: policies/single-writer.md
  - kind: make
    label: seam
    text: harness/workspace.py · GitWorkspace
  - kind: config
    label: config
    text: FACTORY_WORKERS=4
  - kind: hook
    label: control
    text: queue/control.py · ControlStore
  - kind: hook
    label: switch
    text: state/STOP
- id: rung-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Lit loop
  aria_label: Complexity 5 of 5
  title: The lights-on factory & the dial
  heading: 'Lights on: gates before the action, the record after it'
  thesis: 'Lights-on is the opposite of "nobody is watching", and it has two halves. *Before* an action, gates raise the decision to a human: an approval touchpoint, an interrupt on ambiguity, a gate that refuses a red pull request. *After* it, observability and provenance record what happened: a trace line per completed step, a persisted artifact per step, a cost per card. And the harness mirrors each decision where the work lives. Autonomy is a separate dial, and it moves without disturbing either half.'
  chips:
  - kind: make
    label: audit
    text: state/traces.jsonl
  - kind: config
    label: readmodel
    text: observability/ · sqlite (rebuildable)
  - kind: hook
    label: interrupt
    text: harness/interrupts.py
  - kind: config
    label: dial
    text: FACTORY_OVERSIGHT
  - kind: gate
    label: gate
    text: harness/gates.py · merge_ready
  - kind: skill
    label: loop
    text: harness/improve.py
footer:
- '**The factory**: the anatomy of one lights-on factory, from its single model dependency to its self-improving loop. **Ian Johnson**, *Harness Engineering*.'
- 'Rungs ascend by composition: 1 dependency → 1 pure function → 1 durable queue → 1 writer per card → 1 lit loop. Each rung''s mechanisms depend on the ones below it.'
- 'These excerpts come from a working harness, lightly trimmed for width; structure, thresholds and control flow are unchanged. Deliberately absent: any business vocabulary, because the engine does not know what it delivers. Colour encodes signal: <span style="color:var(--gold-ink)">deterministic</span> · <span style="color:var(--brick)">model turn</span> · <span style="color:var(--forest)">durable</span>.'
---

## The smallest model dependency that does the job {#rung-1}

The whole dependency list is short enough to print. Its three packages run the daemon and its board; one optional extra runs the model. None of them is a workflow engine, a graph library, an agent framework or a vector store.

```code {caption="pyproject.toml: the entire dependency surface" tag="pass" tagtext="one model dep"}
dependencies = [
  "fastapi>=0.115",   ⟦dim⟧# the board's API⟦/dim⟧
  "uvicorn>=0.30",    ⟦dim⟧# serves it⟦/dim⟧
  "pyyaml>=6.0",      ⟦dim⟧# charter frontmatter⟦/dim⟧
]

[project.optional-dependencies]
⟦dim⟧# the model seam: claude-agent-sdk runs Claude Code (drives the `claude` CLI,
# which the image installs). `anthropic` is only for the eval llm_judge — a
# single Messages-API completion, no agent.⟦/dim⟧
agent = [⟦pass⟧"claude-agent-sdk>=0.1"⟦/pass⟧, "anthropic>=0.40"]
```

One dependency is enough because the SDK is not a thin HTTP client: it runs Claude Code in-process. Point it at `cwd=<the task's worktree>` and it loads that repo's `CLAUDE.md`, its glob-scoped `.claude/rules`, its skills, its `.mcp.json` servers and its `settings.json` hooks. It loads them natively, so the harness reproduces none of it. A framework-based harness has to rebuild all of that: context assembly, tool definitions, permission modes, hook dispatch. This harness injects only the one layer Claude cannot know about, cross-repo governance policy, and gets the rest free.

```code {caption="providers/base.py: the seam, in full" tag="warn" tagtext="~30 lines"}
@dataclass
class ModelResult:
    text: str                      ⟦dim⟧# final assistant text⟦/dim⟧
    cost_usd: float = 0.0
    tokens: int = 0
    ok: bool = True
    error: str | None = None
    data: dict | None = None       ⟦dim⟧# parsed structured output⟦/dim⟧


class ModelProvider(ABC):
    @abstractmethod
    def run(self, prompt: str, *, cwd: Path | None = None, extra_dirs: list[Path] | None = None,
            timeout: float = 3600, schema: dict | None = None, phase: str = "",
            on_event=None) -> ModelResult:
        ⟦dim⟧"""Run one agent turn. The harness NEVER shells out to a model
        directly; it goes through here."""⟦/dim⟧
```

### Subscription auth, and why it decides the architecture

One provider covers both auth modes, and the default is the interesting one. Configure an API key and the provider passes it through to the SDK. Leave it unset and the SDK falls back to ambient `claude` CLI authentication: the subscription this shop already pays for. That removes the token to mint, rotate, scope or leak. It also removes the per-token invoice for a factory whose normal state is four long agent turns at once.

```code {caption="providers/claude_sdk.py: the option kwargs" tag="pass" tagtext="key optional, by design"}
self.api_key = api_key or None       ⟦dim⟧# "" → None: no key means ambient CLI auth⟦/dim⟧

kwargs = {
    "cwd": str(root),
    "permission_mode": "bypassPermissions",   ⟦dim⟧# headless: no interactive approval⟦/dim⟧
    "disallowed_tools": self._disallowed(phase),
}
if self.model:
    kwargs["model"] = self.model
⟦pass⟧if self.api_key:                     # ONLY when explicitly configured
    kwargs["env"] = {"ANTHROPIC_API_KEY": self.api_key}⟦/pass⟧

⟦dim⟧# Two behaviors are set explicitly because SDK defaults differ from `claude -p`:
# the Claude Code system prompt (SDK apps default to none) and permission bypass.
# `setting_sources` is left at the SDK default — all sources, i.e. CLI parity.⟦/dim⟧
return ClaudeAgentOptions(system_prompt={"type": "preset", "preset": "claude_code"}, **kwargs)
```

The harness still measures cost. The SDK's terminal `ResultMessage` carries `total_cost_usd` and a token count, so every job records what the turn would have cost. That record holds whether or not the vendor metered anything. So rung 5 can price a card without an invoice.

{{< aside label="Aside: the pattern is not Claude-specific" >}}

"Drive a stock coding-agent harness from code, on the subscription you already pay for" is not a single-vendor trick. Two other vendors ship the same shape: an official SDK that drives their own CLI, reusing the login it already stored. Two more get part of the way. The differences are worth knowing before you pick, because they are differences in *credential*, not in capability.

{{< tablewrap caption="Stock harnesses that can be embedded, and what they authenticate with" >}}
| Harness | Embeddable SDK | Subscription auth, headless | The catch |
| --- | --- | --- | --- |
| Claude Code | `claude-agent-sdk` | yes (ambient CLI auth) | none; key is opt-in |
| Codex | `@openai/codex-sdk` · `openai-codex` | yes (reuses the saved CLI login) | docs prefer a key for CI; the plan path is gated on private runners, no public repos, one serialized consumer of the credential file |
| Copilot | `@github/copilot-sdk` (+ Python, Go, …) | yes, the credential *is* a GitHub token | none of note; there is no metered key to fall back to |
| Cursor | `@cursor/sdk` | via a *user* key that bills that user's plan | subscription-backed automation wearing an API-key shape |
| ⟦row class='flag'⟧Gemini CLI | none documented | cached account credential survives `--prompt` | no embedding surface (you shell out and parse JSON) |
{{< /tablewrap >}}

Two caveats matter more than the comparison. Vendor terms differ and they move, so read the current ones for whichever you pick. Do not inherit an assumption from a blog post. And the frameworks do none of this. LangChain, LangGraph, deepagents and Pydantic AI all authenticate with a provider API key. So every subscription-shaped adapter for them is community glue. Subscription auth is a property of the vendor's own CLI-driving SDK. That property is a second, independent reason the seam here wraps one of those.

### The suggestion: make the harness a port, not a choice

Several stock harnesses accept embedding, so "which coding agent runs the turn" belongs behind a port. The factory already has the port: `ModelProvider`, thirty lines, written before there was a second implementation to justify it. An adapter per harness is the natural next move. Each adapter's job is narrow. It runs one turn in a working directory, streams progress lines, and returns text, tokens, cost and optional structured data.

```code {caption="a sketch, not shipped code: one port, an adapter per stock harness" tag="warn" tagtext="the shape it wants"}
ADAPTERS = {                          ⟦dim⟧# each implements ModelProvider.run()⟦/dim⟧
    "claude":  ClaudeSDKProvider,     ⟦dim⟧# claude-agent-sdk    · ambient CLI auth⟦/dim⟧
    "codex":   CodexProvider,         ⟦dim⟧# @openai/codex-sdk   · saved CLI login⟦/dim⟧
    "copilot": CopilotProvider,       ⟦dim⟧# @github/copilot-sdk · GitHub token⟦/dim⟧
    ⟦pass⟧"stub":    StubProvider,          # tests: the whole factory, no model at all⟦/pass⟧
}
provider = ADAPTERS[cfg.harness](model=cfg.model, api_key=cfg.api_key, posture=posture)
```

Each adapter absorbs the genuinely vendor-shaped part: the stream event types, plus how it coaxes out and validates structured output. It also absorbs how that harness expresses tool policy and which auth mode is in play. None of them touch the queue, the reconciler, the pure derive function, the worktree isolation or the oversight dial. None of those five holds any opinion about which agent did the work. That is the payoff of putting the seam in early. The factory becomes harness-agnostic without a rewrite, and adding a vendor is one class plus its mock, not a migration.

The seam also hedges a fast-moving decision. Vendors change their auth posture, their pricing and their SDK surface on their own schedule. A port converts each of those changes from an incident into an adapter edit. And a second adapter buys something immediately, before any vendor changes anything. Implement it as a stub and the whole delivery loop runs in 193 tests: no model, no network, no spend.

{{< /aside >}}

### When to reach past the SDK

This is a threshold, not a preference. The SDK is the right tool while the flow you need is the flow a stock harness already runs. A framework earns its place the moment you need something a stock harness cannot give you. Two cases qualify: a genuinely custom control flow, or the ability to swap the model underneath. Those cases are where Pydantic AI, LangChain, LangGraph and deepagents earn their place.

{{< sequence >}}
pass | Stock flow | Run an agent inside a repo, under that repo's own charter, and get structured output back. The SDK does this natively: `schema=` plus a JSON-extraction helper is the entire structured-output layer here.
pass | Orchestration | Retries, leases, dead letters, checkpoints, backpressure. A durable queue handles all of it in ~200 lines (rung 3), so the queue itself is the orchestration, not a workflow engine.
warn | Custom flow | A control flow no stock harness will run for you. Four shapes qualify: a graph with joins and conditional fan-in, per-node memory policies, a human-approval node mid-graph, cross-process resumption of a partial graph. **Reach for the framework.**
warn | Model choice | Swapping models or providers per step: a cheap model to classify, an expensive one to implement, a third to judge. A provider-agnostic framework handles that; a single-vendor SDK cannot.
block | Not yet | Neither threshold has arrived here, so neither dependency exists here. If one arrives, the change is one class behind `ModelProvider`, which is why the seam went in early.
{{< /sequence >}}

{{< callout label="Without it" >}}

Start with a framework and you pay twice. Once in reproduction: the framework's runtime re-implements charter loading, tool policy, hook dispatch and permission modes Claude Code already does. Your versions then drift from the ones your engineers use interactively. And once at the meter: framework paths authenticate with a provider API key. So an unattended factory bills per token from the first run, before you know whether the flow is right at all.

{{< /callout >}}

{{< takeaway label="For the book" >}}

Take the highest rung of the ladder that holds. If your preferred harness is Claude Code, its SDK *is* your agent framework. Reaching past it buys custom flow and model portability. Until you need those two, it buys only surface area. What keeps this safe is the **seam**. Thirty lines of abstract class keep the decision reversible. And a stub implementation of the same interface runs the whole factory in tests with no model at all.

{{< /takeaway >}}

## Derive, don't remember {#rung-2}

`derive.py` has no imports that touch the network, the disk or the clock. It maps one issue snapshot to one decision, and the pipeline it encodes is a table anyone can read. Backlog → Needs Details → To Do → In Progress → In Review → In Staging → Done. Those seven states span four phases: Discover → Define → Dispatch → Verify.

```code {caption="harness/derive.py: the state machine, no I/O" tag="warn" tagtext="deterministic"}
@dataclass(frozen=True)
class Decision:
    action: str | None       ⟦dim⟧# job fn to enqueue, or None (waiting / terminal)⟦/dim⟧
    reason: str

def derive_action(issue: Issue) -> Decision:
    s = issue.status
    if s == BACKLOG:
        ⟦dim⟧# nothing rendered yet, or new feedback since the last render⟦/dim⟧
        return Decision("draft", "in Backlog → draft the contract") if _needs_refine(issue) else NOTHING
    if s == NEEDS_DETAILS:
        if issue.has_marker(M_APPROVE):
            return Decision("approve", "contract approved → move to To Do")
        return Decision("draft", "draft the contract") if _needs_refine(issue) else NOTHING
    if s == TO_DO:      return Decision("dispatch", "approved and ready → dispatch executor chain")
    if s == IN_PROGRESS: return Decision("execute", "in progress → run/continue executor chain")
    ⟦dim⟧# In Review (verdict), In Staging / Done (terminal), Backlog (awaiting triage)⟦/dim⟧
    return NOTHING
```

No model call decides where a card goes next. Routing feedback works the same way. The card's status decides whether a comment means "revise the open PR" or "file a follow-up card", in one line, for free:

```code {caption="derive.py: routing without inference" tag="warn" tagtext="one line, testable"}
def route_feedback(status: str) -> str:
    ⟦dim⟧"""In-flight work is revised on the same PR; shipped or not-yet-started work
    is triaged as a follow-up card, never touching a frozen PR."""⟦/dim⟧
    return "revise" if status in (IN_PROGRESS, IN_REVIEW) else "triage"
```

The reconciler is the impure half, and it is deliberately dull: read the tracker, call `derive_action`, enqueue, write a snapshot for the board. All the subtlety is in *not* enqueueing: three guards, each answering a different failure.

```code {caption="harness/reconciler.py: the three guards on enqueue" tag="block" tagtext="refuses duplicates"}
def _has_active(self, key, action):     ⟦dim⟧# already queued or leased → skip⟦/dim⟧
    return any(j.status in (QUEUED, LEASED) and j.fn == action
               and j.payload.get("issue_key") == key for j in self.store.all())

def _is_poisoned(self, key, action):
    ⟦dim⟧# A dead-lettered OR operator-cancelled (key, action) blocks re-enqueue —
    # otherwise a failing action re-derives EVERY TICK, forever. The operator
    # retries (resume) or drops (cancel) it from the job page.⟦/dim⟧
    return any(j.status in (DEAD, CANCELLED) and j.fn == action
               and j.payload.get("issue_key") == key for j in self.store.all())

⟦dim⟧# a drop or a from-scratch restart in flight pre-empts other work for the card⟦/dim⟧
_PREEMPT = ("close", "restart")

def _retire_poison(self, key, action):
    ⟦dim⟧# Newer operator feedback SUPERSEDES a failed prior attempt, so it stops
    # counting as poison and a fresh job runs. Every feedback yields a NEW job —
    # we never revive an old one.⟦/dim⟧
    ...
```

### The tracker and the code host are ports too

The reconciler reads two systems it does not own. The cards live in the tracker, and the branches and pull requests live on the code host. Neither belongs in `derive_action`. The same discipline that put `ModelProvider` in front of the agent puts a port in front of each. The pure function sees an `Issue` snapshot and returns a decision. Meanwhile the vendor's REST shapes, field ids, status names and rate limits stay on the far side of an adapter.

```code {caption="a sketch, not shipped code: two more ports, one adapter per vendor" tag="warn" tagtext="the shape it wants"}
class Tracker(Protocol):              ⟦dim⟧# the ticketing system: cards in, decisions mirrored back⟦/dim⟧
    def issues(self) -> list[Issue]: ...
    def transition(self, key: str, status: str) -> None: ...
    def comment(self, key: str, body: str) -> None: ...

class CodeHost(Protocol):             ⟦dim⟧# branches, pull requests, checks⟦/dim⟧
    def open_pr(self, branch: str, title: str, body: str) -> PR: ...
    def checks_green(self, pr: PR) -> bool: ...
    def merge(self, pr: PR) -> None: ...

TRACKERS   = {"jira": JiraTracker, "linear": LinearTracker, "gh-issues": GhIssuesTracker}
CODE_HOSTS = {"github": GitHubHost, "gitlab": GitLabHost}
⟦pass⟧FAKES      = {"tracker": InMemoryTracker, "host": InMemoryHost}   # the 193 tests run on these⟦/pass⟧
```

Each adapter absorbs the vendor-shaped part: how the vendor names and transitions a status, and whether a merge is a squash or a rebase. The same adapter owns which webhook or poll tells you a check went red, and how the vendor scopes the credential. None of them touch the pipeline. Swapping Jira for Linear, or GitHub for GitLab, is a class and its fake. The state machine, the guards and the queue do not know a substitution happened. That seam also makes *tracker and code host = whatever you already run* a claim rather than a hope. It lets the whole delivery loop run in tests against in-memory doubles, since a controller is only as testable as the seam it reads through.

### What the controller model buys

{{< sequence >}}
pass | Crash safety | Kill the daemon at any instant and it loses nothing, because it held nothing. State lives in the tracker, the code host, git and the queue's files. The next tick reads the world as it is and continues.
pass | Testability | The interesting logic is a pure function over a dataclass. Fast tests cover the entire pipeline, every transition and every route, with no daemon, no network and no model.
warn | Cost | Routing decisions cost nothing. The factory spends inference on drafting a contract, implementing a change and reviewing a diff: the three places needing judgment.
block | Idle discipline | A card mid-approval derives `NOTHING` rather than re-rendering. `_needs_refine` re-drafts only when new feedback arrives after the last render, so a waiting card is not re-spent every tick.
pass | Free observability | The same pass writes `pipeline.json`: cards grouped by stage, each with its next action. That file is the board's entire data source, and the projection is a by-product of deciding.
{{< /sequence >}}

{{< callout label="Without it" >}}

Go event-driven with state in the process and two failure modes arrive together. A missed or duplicated webhook wedges a card in a state nobody can name. And a deploy mid-run loses the only copy of "where were we". Then, because in-process state is unreliable, the natural fix is to ask the model where the card is. That fix is expensive, non-deterministic and untestable: three properties you do not want in a routing decision.

{{< /callout >}}

{{< takeaway label="For the book" >}}

Deterministic decisions stay in the harness, and a model turn goes only where the work needs inference. The test for a rule is whether you can write it as a pure function over external state. If you can, it does not belong in a prompt. **Derive, don't remember** is the same discipline at the system level that "read the file, don't recall it" is at the agent level.

{{< /takeaway >}}

## The queue is the design, not the plumbing {#rung-3}

The unit of work is a job, and the job record is the whole contract between loop and world. Every later question is a field on that record: what ran, how many times, what it cost, what it had gotten through before it died.

```code {caption="queue/job.py: the unit of work" tag="pass" tagtext="one file per job on disk"}
@dataclass
class Job:
    id: int
    fn: str                                  ⟦dim⟧# handler name in the registry⟦/dim⟧
    payload: dict = field(default_factory=dict)
    status: JobState = JobState.QUEUED
    attempts: int = 0
    max_attempts: int = 3
    idempotency_key: str | None = None
    lease_until: float = 0.0                 ⟦dim⟧# visibility timeout while leased⟦/dim⟧
    run_after: float = 0.0                   ⟦dim⟧# backoff / delayed scheduling⟦/dim⟧
    parent_id: int | None = None             ⟦dim⟧# chained job trees⟦/dim⟧
    error: str | None = None
    result: Any = None
    checkpoint: dict = field(default_factory=dict)   ⟦dim⟧# durable mid-job state⟦/dim⟧
    cost_usd: float = 0.0
    tokens: int = 0
    created_at: float = field(default_factory=now)
    updated_at: float = field(default_factory=now)
```

{{< tablewrap caption="The state machine of a job: who moves it, and what it means" >}}
| State | Set by | Meaning | Leasable |
| --- | --- | --- | --- |
| queued | enqueue · fail | ready, or waiting out a backoff (`run_after`) | yes |
| leased | lease | a worker holds it until `lease_until` | on expiry |
| done | complete | succeeded; result, cost and tokens recorded | no (final) |
| dead | lease (attempts exhausted) | dead-letter: off the main queue, kept on disk | via resume |
| paused | operator control file | held by a human; not leasable until resumed | via resume |
| cancelled | operator control file | terminated by a human | no (final) |
| ⟦row class='flag'⟧superseded | newer feedback | retired, kept for history, no longer counts as poison | no (final) |
{{< /tablewrap >}}

Copy the `superseded` state. Without it, a dead-lettered job is permanent poison. The reconciler refuses to re-enqueue that `(card, action)` pair, so nothing can retry a card that failed once. The operator's button does nothing. With it, newer human feedback retires the corpse and a fresh job runs, history intact, no zombie revived.

### Durability: write-through, not write-later

The store keeps an in-memory cache for speed and a file per job for truth. Every mutation updates the cache and immediately flushes JSON to disk; startup rehydrates the cache from the files. There is no migration, no schema and nothing to back up beyond a directory. You can read the contents with `cat` at three in the morning, which is a feature.

```code {caption="queue/file_store.py: durability in six lines" tag="pass" tagtext="state is files"}
⟦dim⟧"""Write-through queue store: in-memory cache for speed AND a file per job for
durability. Every mutation updates the cache then flushes to disk. On startup we
rehydrate the cache from the files, so a crash resumes where it left off.

Concurrency: a single re-entrant lock serializes writes. Correct and simple at
this scale. ponytail: global lock, shard by job-id if throughput ever matters."""⟦/dim⟧

def _rehydrate(self):
    for f in sorted(self.jobs_dir.glob("*.json")):
        job = Job.from_dict(json.loads(f.read_text()))
        self._cache[job.id] = job
        if job.idempotency_key:
            self._idem[job.idempotency_key] = job.id
        self._seq = max(self._seq, job.id)

def _flush(self, job):
    job.updated_at = self._now()
    (self.jobs_dir / f"{job.id}.json").write_text(json.dumps(job.to_dict(), indent=2))
```

### Leasing: crash recovery without a heartbeat

`lease()` is where four mechanisms meet in twenty lines. It hands out one ready job and reclaims leases that expired because a worker died. It also increments the attempt counter and dead-letters anything that has burned its budget. Nothing else in the system needs to know that a worker crashed.

```code {caption="file_store.py: lease, retry and dead-letter in one place" tag="block" tagtext="exhausted → dead"}
def lease(self, lease_seconds):
    with self._lock:
        self.apply_controls()                ⟦dim⟧# operator pause/cancel first⟦/dim⟧
        t = self._now()
        while True:
            candidate = self._next_ready(t)
            if candidate is None:
                return None
            candidate.attempts += 1
            if candidate.attempts > candidate.max_attempts:
                ⟦block⟧candidate.status = JobState.DEAD    # dead-letter, off the queue⟦/block⟧
                self._flush(candidate)
                self.trace(candidate.id, "error", "dead_letter", {"fn": candidate.fn})
                continue                     ⟦dim⟧# … and look at the next candidate⟦/dim⟧
            candidate.status = JobState.LEASED
            candidate.lease_until = t + lease_seconds
            self._flush(candidate)
            return candidate
```

A one-hour visibility timeout fits agent work and not a restart, so startup has its own recovery. At that moment no worker holds a lease, so every leased job is an orphan. Startup requeues those orphans at once instead of waiting the timeout out.

```code {caption="file_store.py: orphan recovery at boot" tag="pass" tagtext="no waiting out an hour"}
def recover_orphaned(self) -> int:
    ⟦dim⟧"""Requeue jobs left LEASED by a previous process (crash/restart). At startup
    no workers hold leases, so a leased job is orphaned."""⟦/dim⟧
    for job in self._cache.values():
        if job.status == JobState.LEASED:
            job.status = JobState.QUEUED
            job.run_after = self._now()
            self._flush(job)
            self.trace(job.id, "warn", "recovered_orphan", {"fn": job.fn})
```

### Checkpoints: the difference between retry and restart

A retried agent job is not a pure function. Its first attempt may already have brought up a container stack, created a branch or opened a pull request. That checkpoint is what keeps a retry from redoing the expensive, side-effecting parts. Handlers get a `Context` whose `save()` writes durable mid-job state and whose `bill()` accrues spend, and the pattern in practice is a single guard:

```code {caption="the checkpoint pattern: do the costly thing once" tag="pass" tagtext="retry-safe"}
⟦dim⟧# orchestrator._dispatch: bring the stack up ONCE, not per retry⟦/dim⟧
if self.setup_cmd and ⟦pass⟧not ctx.checkpoint.get("stack_up")⟦/pass⟧:
    ok, tail = _run_cmd(self.setup_cmd, path, env=_compose_env(key))
    ⟦pass⟧ctx.save(stack_up=True)⟦/pass⟧              ⟦dim⟧# flushed to the job file immediately⟦/dim⟧
    ctx.trace("stack_setup", {"cmd": self.setup_cmd, "ok": ok, "tail": tail})

⟦dim⟧# worker.Context — the only sanctioned way to persist mid-job state⟦/dim⟧
def save(self, **state):
    self.job.checkpoint.update(state)
    self.store.checkpoint(self.job.id, self.job.checkpoint)

def bill(self, cost_usd, tokens=0):          ⟦dim⟧# worker bills this on complete AND on fail⟦/dim⟧
    self.cost_usd += cost_usd
    self.tokens += tokens
```

Billing on failure is the small decision that makes cost data trustworthy. A failed attempt spent real money; if only successful jobs recorded their spend, the factory's own numbers would flatter it. So `fail()` takes `cost_usd` too, and the job's total is the sum of everything it ever burned.

```code {caption="worker.py: every failure routes through the queue" tag="block" tagtext="handlers never crash the loop"}
def backoff_for(attempt, base, cap):
    return min(cap, base * (2 ** max(0, attempt - 1)))   ⟦dim⟧# exponential, capped⟦/dim⟧

try:
    result = handler(ctx, job.payload)
    self.store.complete(job.id, result, cost_usd=ctx.cost_usd, tokens=ctx.tokens)
except Exception as exc:  ⟦dim⟧# noqa: BLE001 — route every failure through the queue⟦/dim⟧
    self.store.fail(job.id, f"{type(exc).__name__}: {exc}",
                    backoff=backoff_for(job.attempts, self.backoff_base, self.backoff_cap),
                    ⟦pass⟧cost_usd=ctx.cost_usd, tokens=ctx.tokens)⟦/pass⟧   ⟦dim⟧# bill the failed attempt⟦/dim⟧
```

### What each mechanism actually buys

{{< sequence >}}
pass | Idempotent enqueue | A repeated `idempotency_key` returns the original job id and traces a `dedupe`. Duplicate ticks, retried webhooks and an operator double-click are all harmless by construction.
pass | Lease + timeout | At-least-once delivery with crash recovery and no heartbeat protocol. A dead worker's job becomes leasable again on expiry; a restart shortcuts that with orphan recovery.
warn | Backoff | Capped exponential (60s base, 30min cap). A rate limit or a flaky remote costs waiting, not a tight retry loop against someone else's service.
block | Dead-letter | Three attempts and the job leaves the queue instead of retrying forever. With the reconciler's poison guard, a wedged card stops spending in a state a human can see and act on.
pass | Checkpoint | Resume rather than restart. The branch, worktree path and "stack is already up" flag survive a crash, so attempt two continues instead of re-paying.
pass | Append-only trace | Every enqueue, lease, checkpoint, failure and completion appends one JSON line to `traces.jsonl`. That file is the audit log. The dashboard's database is a projection of it, rebuildable at any time.
{{< /sequence >}}

{{< callout label="Without it" >}}

Run the same loop with in-process state and a `for` loop over cards. It breaks *invisibly and expensively*. A retry re-runs a handler whose first attempt already opened a pull request. A restart forgets a running container stack, and the next attempt collides with it. A card that fails deterministically retries forever, and you find out from the bill. None of these need a distributed system to appear; they appear on one laptop, on the first bad afternoon.

{{< /callout >}}

{{< takeaway label="For the book" >}}

Choose the durable unit first and the rest of the system hangs off it. The job record carries cost, attempts, checkpoint and result. That gives the factory pricing, observability, operator control and crash recovery without a second mechanism for any of them. **Agentic orchestration is a queue problem wearing a new hat.** The boring, decades-old answers are idempotency keys, visibility timeouts, dead-letters and capped backoff. Those four hold even when the worker is a non-deterministic agent that runs for twenty minutes.

{{< /takeaway >}}

## One writer per card, parallel everywhere else {#rung-4}

The single-writer guarantee is eight lines inside the function that picks the next job. That function skips a job carrying an `issue_key` while another job for that same key holds a live lease. Two agents therefore never write one worktree, and not because a prompt told them not to: the queue never hands the second one the work.

```code {caption="file_store._next_ready: the single-writer guarantee" tag="block" tagtext="skips a busy card"}
def _next_ready(self, t):
    ⟦dim⟧# Per-issue serialization: at most one job per issue_key runs at a time, so two
    # jobs never write the same worktree concurrently. Jobs without an issue_key
    # are not serialized.⟦/dim⟧
    ⟦block⟧active_keys = {
        self._issue_key(j) for j in self._cache.values()
        if j.status == JobState.LEASED and j.lease_until > t and self._issue_key(j)
    }⟦/block⟧
    ready = []
    for j in self._cache.values():
        if j.status == JobState.QUEUED and j.run_after <= t:
            if self._issue_key(j) and self._issue_key(j) in active_keys:
                continue                          ⟦dim⟧# another job for this card is in flight⟦/dim⟧
            ready.append(j)
        elif j.status == JobState.LEASED and j.lease_until < t:
            ready.append(j)                       ⟦dim⟧# expired lease → reclaimable⟦/dim⟧
    return min(ready, key=lambda j: j.id) if ready else None   ⟦dim⟧# FIFO by id⟦/dim⟧
```

Serializing per card is only half of it. The other half stops two *different* cards from colliding. Each card gets its own git worktree off the source repo. It shares `.git`, so it is fast and there is no full clone per card. Each card also gets its own container project namespace. So `make up` and `make down` refer to the same stack and to nobody else's.

```code {caption="isolation, twice: the tree and the stack" tag="pass" tagtext="no shared mutable ground"}
⟦dim⟧# harness/workspace.py: a worktree per card, idempotent (resume returns the existing one)⟦/dim⟧
def prepare(self, issue_key, branch, base="main") -> Path:
    dest = self._dir(issue_key)
    if dest.exists():
        return dest                                   ⟦dim⟧# resume: worktree already there⟦/dim⟧
    _git(["worktree", "prune"], cwd=self.source)      ⟦dim⟧# clear stale registrations⟦/dim⟧
    if self._branch_exists(branch):
        _git(["worktree", "add", "--force", str(dest), branch], cwd=self.source)
    else:
        _git(["worktree", "add", "--force", "-b", branch, str(dest), base], cwd=self.source)
    return dest

⟦dim⟧# orchestrator._compose_env — a container namespace per card⟦/dim⟧
def _compose_env(issue_key: str) -> dict:
    ⟦dim⟧# So N concurrent jobs don't collide on container/network/volume names — and so
    # `make down` tears down the same stack `make up` brought up.
    # ponytail: names are isolated; if the stack binds FIXED HOST PORTS, the
    # consumer repo's compose must make those per-project too.⟦/dim⟧
    slug = re.sub(r"[^a-z0-9]+", "-", issue_key.lower()).strip("-")
    return {"COMPOSE_PROJECT_NAME": f"factory-{slug}"}
```

Backpressure needs no separate mechanism. A bounded pool means the number of agents in flight is the number of workers. The ceiling the target repo can run sets the default, which is four. Stopping needs no protocol either: a file on disk, which every worker checks between jobs. That file sits outside the loop's own logic, so it works even when the loop has lost track.

```code {caption="worker.py: bounded pool, file kill switch" tag="warn" tagtext="stop is a file"}
⟦dim⟧"""Bounded pool = backpressure (N agents in flight, no more). A kill switch (a
file on disk) stops the loop cleanly mid-run, external to the loop's own logic."""⟦/dim⟧

def killed(self) -> bool:
    return self._stop.is_set() or (self.kill_switch is not None and self.kill_switch.exists())

def _loop(self, worker_id):
    while not self.killed():
        if not self.run_one():
            time.sleep(self.idle_sleep)      ⟦dim⟧# nothing ready — don't spin hot⟦/dim⟧

⟦dim⟧# halt the whole factory, from anywhere, with no signal handling:  touch state/STOP⟦/dim⟧
```

### Cross-process control: the board writes files, the daemon owns state

The dashboard and the daemon are separate processes with separate caches of the same job files. If the dashboard mutated a job directly it would race the daemon's write-through flush. So the board never writes job state. It drops a control file, and the daemon applies it on the next lease, owning every status transition. Same mechanism as the kill switch, for the same reason.

```code {caption="queue/control.py + apply_controls: one writer, again" tag="pass" tagtext="file-based IPC"}
⟦dim⟧# The dashboard and the daemon are separate processes with separate FileStore
# caches, so the dashboard must NOT mutate job files directly. It drops a control
# file here; the daemon's FileStore applies it (owning all status transitions).⟦/dim⟧

if   action == PAUSE  and job.status == QUEUED: job.status = PAUSED
elif action == RESUME and job.status == PAUSED: job.status = QUEUED
elif action == RESUME and job.status == DEAD:
    job.status, job.attempts = QUEUED, 0         ⟦dim⟧# retry with a fresh attempt budget⟦/dim⟧
elif action == CANCEL and job.status in (QUEUED, PAUSED, DEAD):
    job.status = CANCELLED                       ⟦dim⟧# … and the card's worktree gets reset⟦/dim⟧
elif action == CANCEL and job.status == LEASED:
    ⟦warn⟧self.trace(job_id, "warn", "cancel_pending_running", {})⟦/warn⟧
    ⟦dim⟧# can't preempt a running subprocess; leave pending for a requeue⟦/dim⟧
```

### Five collisions, five answers

{{< sequence >}}
block | Same card twice | Two jobs for one card: a `resume` arriving while an `execute` is mid-flight. The queue stops it in `_next_ready`: the second is not leasable until the first's lease ends.
pass | Two cards, one tree | A worktree per card prevents it. Isolated checkouts on their own branches share one `.git`, and the harness cleans them up on merge or drop.
pass | Two stacks, one name | A per-card compose project name prevents it. The code states the known ceiling: fixed host ports still need the target repo's compose to be per-project.
warn | Too many agents | The pool size prevents it. That throttle is the only one, and it is a single integer. Four is the target repo's port-slot cap, not a guess about model limits.
block | Cancel mid-run | Nothing can preempt a leased job, so the queue traces the cancel and leaves it pending. When the cancel lands, a `reset` job stops the stack and hard-resets the worktree to base. The card is then cleanly restartable.
{{< /sequence >}}

{{< callout label="Without it" >}}

Two agents in one worktree produce interleaved edits: no review can untangle them and no test can localise them. The diff is a merge of two intentions. Two container stacks under one project name mean one card's `make down` silently kills another card's database. And an unbounded pool finds its own limit the expensive way: rate limits, a saturated laptop, dead half-finished branches.

{{< /callout >}}

{{< takeaway label="For the book" >}}

Serialize where writes land; parallelize everything else. The important part is *where* the serialization lives. It lives in the queue, as a property of leasing, not as a prompt instruction an agent may reason around. **A concurrency rule an agent has to remember is not a concurrency rule.** The corollary: give each unit of work its own ground, meaning its own tree, its own stack, its own namespace. That isolation removes more coordination than any amount of locking adds.

{{< /takeaway >}}

## Lights on: gates before the action, the record after it {#rung-5}

### One card, start to finish

{{< sequence >}}
block | Draft | A model turn drafts the intent contract against a JSON schema, so the next step gets fields, not prose. The contract carries outcome, acceptance, scope in and out, and open questions. The harness writes the rendered contract back to the card, and the card moves to await approval.
pass | Dispatch | No model. Prepare the worktree, checkpoint the branch and path, bring the stack up once, assign the card, move to In Progress. Every one of those is durable, so a crash here costs seconds.
block | Execute | The agent runs inside the worktree with the contract inlined. The card is the source of truth, so the harness hands it to the executor rather than leaving it to fetch. Then commit, count added lines, and verify.
warn | Verify | The harness dispatches the *target repo's own* Stop hooks, plus its authored `make pre-commit` and test commands. If the repo has none, the harness falls back to a configured test command. Commands belong to the charter; dispatch belongs to the harness.
pass | Review | Push, open the pull request, and move to In Review. Then chain an automated review job. It returns structured findings and a suggested verdict, recorded as an artifact and mirrored as a comment.
warn | Merge | `merge_ready` is a hard precondition even on a human accept: nothing squashes a red or closed pull request. Merge, move to staging, then tear down: stop the stack, remove the worktree.
{{< /sequence >}}

Two things make that sequence auditable rather than merely automatic. Every step ends with a hard, persisted artifact: exactly what lets the queue resume it and an auditor replay it. And the audit log is the queue's own append-only `traces.jsonl`. The dashboard's sqlite database is a *projection* of that file, rebuildable at will, never the source of truth. So files are the store. The tracker and the pull request are mirrors, kept current so decisions are visible where the work lives.

### The two halves, mechanism by mechanism

{{< sequence >}}
block | Before · gate | **Approval touchpoints.** Two moves in the whole pipeline can require a recorded human approval before they happen: promoting a drafted contract, and merging a reviewed pull request. Which of them need one is the dial's only job.
block | Before · gate | **Interrupts.** The executor that hits a real decision raises a question instead of choosing. The card blocks, and nothing else happens on it, until a human answers on the board.
block | Before · gate | **Deterministic preconditions.** `merge_ready` refuses a red or closed pull request even when a human has already said accept. And at lights-out settings, a blocking review finding holds the card instead of auto-accepting it.
pass | After · record | **Traces.** Every enqueue, lease, checkpoint, model turn, failure and completion appends a line to `traces.jsonl` once the step has happened. The trace includes the agent's own step-by-step output, which flushes into the job's log as each turn lands.
pass | After · record | **Artifacts and cost.** Each phase persists its structured result. Each job carries the dollars and tokens it burned, including on failed attempts.
pass | After · record | **Provenance.** The harness mirrors contracts, interrupt answers, verdicts and review findings onto the card and the pull request. So the decision trail sits where the work lives, not in the harness's own files alone.
{{< /sequence >}}

### Ambiguity becomes a question, not a guess

An agent that hits a real decision point has two bad options, pick something or stop, and one good one. The execute schema carries a `needs_input` flag. When it comes back set, the harness files an interrupt, the card blocks, and the question goes to the board. A human writes the answer back. The reconciler then enqueues a `resume` carrying the feedback, and mirrors the answer to the card and the pull request. The decision therefore lands where the work is.

```code {caption="orchestrator._execute: the interrupt path" tag="block" tagtext="blocks, does not guess"}
data = res.data or {}
⟦dim⟧# structured signal: the model needs a human decision → raise an interrupt
# (resolved on the board), mirrored to the tracker for visibility.⟦/dim⟧
if data.get("needs_input"):
    question = data.get("question") or "The executor needs a decision to proceed."
    ⟦block⟧self.interrupts.raise_(key, question, job_id=ctx.job.id)⟦/block⟧
    self.contracts.comment(key, f"factory:interrupt {question}")
    return "interrupted"          ⟦dim⟧# stays In Progress; the reconciler blocks the card⟦/dim⟧

⟦dim⟧# … and on the way back, in the reconciler:⟦/dim⟧
if intr["status"] == RESOLVED:
    self._retire_poison(full.key, "resume")   ⟦dim⟧# a prior failed resume must not wedge this one⟦/dim⟧
    ⟦pass⟧self.store.enqueue("resume", {"issue_key": full.key, "feedback": intr["feedback"]})⟦/pass⟧
```

### The dial

Autonomy is a setting, not a rewrite. Every level runs the same handlers and writes the same audit trail. They differ only in which transitions need a recorded human approval first. Exactly two human touchpoints sit on that scale: approving a drafted contract, and merging a reviewed pull request. At the middle setting the default gate is just the merge.

{{< tablewrap caption="FACTORY_OVERSIGHT: the same factory, five amounts of human contact" >}}
| Level | Approval required | Who proposes | Audit trail |
| --- | --- | --- | --- |
| manual | every transition | a human drives | full |
| assisted *(default)* | every transition | AI proposes, human accepts | full |
| supervised | gated steps only (merge by default) | AI proposes | full |
| autonomous | none; humans notified out of band | AI | full |
| ⟦row class='flag'⟧dark | none (fully lights-out) | AI | full |
{{< /tablewrap >}}

Lights-out is not the same as ungated. At the two highest settings, a card in review auto-accepts *only* if the automated review's findings pass a deterministic gate. A blocking finding holds the card and marks it on the board. A human can still accept it in the app. The dial removes the human's obligation to touch every move, but it does not remove the gates.

### The loop that changes the rules: and the asymmetry

The factory can mine its own failures, propose a change, validate it, and adopt it. The governor decides where an adopted change lands. A charter change is authored text, cheap to review and trivial to revert, so the loop applies a validated proposal. A harness change is code, so the loop only records the proposal, which becomes a human-reviewed edit like any other.

```code {caption="orchestrator._improve: apply the charter, only record the harness" tag="warn" tagtext="asymmetric by design"}
⟦dim⟧"""Self-improvement at two levels:
  - level 'charter' (scoped to a job/card): mine that card's failures, propose a
    charter guide, validate, and APPLY it (charter is authored, reversible, cheap).
  - level 'harness' (whole system): mine across all jobs, propose changes, but
    only RECORD them — a harness/code change is a human-reviewed edit."""⟦/dim⟧

for p in proposals:
    valid = loop.validate(p)                       ⟦dim⟧# validated against evals/⟦/dim⟧
    ⟦pass⟧if valid and level == "charter":
        loop.accept(p)                             # applied to the repo's .claude/rules⟦/pass⟧
    out.append({"id": p.primitive_id, "accepted": p.accepted,
                "rationale": p.rationale, "validation": p.validation, "level": level})
```

The same split runs through the whole system. Carry that away if nothing else: *authored → charter; applied → harness.* Behaviour specifications live in the target repo: rules, gates, skills, and the commands that verify a change. The people who own that code author them. The machinery that runs specifications (the loop, the queue, dispatch, isolation, the dial) lives in the harness, and knows nothing about what it is delivering. That is why there is no domain vocabulary anywhere in these 5,300 lines. It is also why you can point the factory at a different repo on a Tuesday without a rewrite.

{{< callout label="Without it" >}}

Skip the dial and autonomy becomes all-or-nothing. Instead you get a system nobody trusts enough to leave running, or one running unattended before anyone earned the right. Skip the asymmetry and it is worse, because a harness that edits its own code from mined failures drifts unreviewed. And skip the persisted artifact at each step and nothing else here is measurable. A reported success whose write is invisible in external state did not happen.

{{< /callout >}}

{{< takeaway label="For the book" >}}

A harness by definition, a factory by operation, a queue by design, and the three are not separate claims. It is a **harness** because it applies a charter it does not author. That keeps domain knowledge out of the engine. It is a **lights-on factory** because a gate raises the decision to a human before an action. Provenance records what happened after it. So autonomy becomes a dial you can turn rather than a leap you take. And it is a **queue** because durability, retry, isolation, cost and audit are all properties of a job record. That record is what makes the other two claims survive contact with a crash at 3am.

{{< /takeaway >}}
