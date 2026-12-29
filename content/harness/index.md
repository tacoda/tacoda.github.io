---
title: Promotion to the Harness
seo_title: Promotion to the Harness · Harness Engineering · Ian Johnson
description: 'Building a coding agent of your own: one rule followed up five mount points in LangChain, LangGraph, and deepagents. The predicate never changes, only where it lives. By Ian Johnson.'
social_title: Promotion to the Harness
social_description: 'Building a coding agent of your own. One rule, five mount points: injected prose, tool schema, tool-call middleware, graph node, subagent boundary.'
twitter_description: Building a coding agent of your own. One rule, five mount points, in LangChain, LangGraph, and deepagents.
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
- Promotion to the harness
- One rule, five mount points
headline: The journey of a rule that got *promoted*
standfirst: You are building your own coding agent, not configuring someone else's. That changes what a rule is. It is not a line of prose you hope the model weighs. It is a decision about *where in your own code* the constraint lives. A custom harness has five distinct places to put one. Choosing between them is the engineering. This follows a single rule up all five, in LangChain, LangGraph, and deepagents. The predicate never changes. Only its mount point does.
provenance:
- companion repo · [`github.com/tacoda/fulcorum-harness-promotion`](https://github.com/tacoda/fulcorum-harness-promotion)
- runtime · Python 3.11+ · `langchain[anthropic]` · `langgraph` · `deepagents` · one env var, `ANTHROPIC_API_KEY`
- the rule under promotion · *money is integer cents, never float* · 40 lines of predicate, 5 mount points, 1 ledger
- who it is for · engineers building a coding agent of their own, deciding where a constraint belongs
- substitutions · `money.py` = your highest-risk module · the predicate = whatever invariant you carry
signals:
- swatch: warn
  term: Feedforward
  desc: Prose the model reads before it writes. Shapes the draft. A nudge, not a guarantee.
- swatch: block
  term: Enforced
  desc: The harness refuses. It runs whether the agent read anything or not. The code is separate from the agent.
- swatch: pass
  term: Sanctioned & recorded
  desc: The escape hatch the gate leaves open on purpose. The ledger line it writes when taken.
toc_label: The promotion path
sections:
- id: rung-0
  num: '0'
  meter:
  - 0
  - 0
  - 0
  - 0
  - 0
  meter_label: The candidate
  aria_label: Before the ladder
  title: The candidate
  heading: What earns a rule a promotion, and what does not
  thesis: Most rules should stay prose forever. Promotion costs code. You have to keep that code true as the system changes. A rule earns the next rung only by failing at its current rung, in a way you can point at.
  chips:
  - kind: rule
    label: rule
    text: money is integer cents, never float
  - kind: gate
    label: predicate
    text: gate.py · check()
- id: rung-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: One sentence
  aria_label: Complexity 1 of 5
  title: Injected prose
  heading: Prose, but injected by your own code
  thesis: Where every rule starts. In a stock agent it is a static line in a charter file. In a harness you wrote, you build the system message yourself. You can decide per-turn whether the rule is worth its tokens.
  chips:
  - kind: rule
    label: surface
    text: the system message you assemble
  - kind: gate
    label: hook
    text: '@wrap_model_call'
  - kind: rule
    label: loop
    text: feedforward
- id: rung-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: Tool design
  aria_label: Complexity 2 of 5
  title: Tool design
  heading: Make the violation unrepresentable
  thesis: The cheapest enforcement in a custom harness is not a gate. It is a tool whose schema cannot express what you forbid. You only get this rung because you own the tool surface. That is also why most people skip straight past it.
  chips:
  - kind: agent
    label: surface
    text: the tools you define
  - kind: make
    label: mechanism
    text: the signature
- id: rung-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: The promotion
  aria_label: Complexity 3 of 5
  title: Middleware
  heading: 'Into the harness: a tool-call gate the agent cannot see'
  thesis: This is the actual promotion. It is a smaller code change than it sounds. The predicate moves out of the agent's environment and into the orchestration layer. There it runs on every tool call the harness brokers, in every run the harness drives.
  chips:
  - kind: agent
    label: dep
    text: langchain\[anthropic\]
  - kind: gate
    label: hook
    text: '@wrap_tool_call'
  - kind: config
    label: env
    text: ANTHROPIC_API_KEY
- id: rung-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: A graph node
  aria_label: Complexity 4 of 5
  title: Graph node
  heading: The gate becomes a node with a bounded retry
  thesis: Middleware refuses and hopes the agent recovers inside its own loop. A graph makes the recovery explicit. The gate is a node. The failure is a value in state. The retry is an edge you can count and cap.
  chips:
  - kind: agent
    label: dep
    text: langgraph
  - kind: gate
    label: node
    text: gate
  - kind: config
    label: edge
    text: add_conditional_edges
- id: rung-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Isolation & evidence
  aria_label: Complexity 5 of 5
  title: Subagent & ledger
  heading: Gate the subagent, and write the ledger
  thesis: At the top of the ladder the gate does two things it could not do below. It keeps a bad result out of the planner's context. It leaves enough evidence to decide whether the rule still deserves to be here.
  chips:
  - kind: agent
    label: dep
    text: deepagents
  - kind: agent
    label: subagent
    text: money-writer
  - kind: make
    label: evidence
    text: ledger.jsonl
- id: demotion
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Down the ladder
  aria_label: The other direction
  title: Demotion
  heading: 'The move nobody makes: demotion'
  thesis: Every team that adopts gates gets good at adding them. Almost none get good at removing them. A harness that only accumulates is a harness that eventually gets bypassed wholesale.
  chips: []
footer:
- '**Promotion to the Harness**, one rule, five mount points. **Ian Johnson**, *Harness Engineering*.'
- Companion repo · [`github.com/tacoda/fulcorum-harness-promotion`](https://github.com/tacoda/fulcorum-harness-promotion)
- Related · [Five guardrails](/guardrails/) · [The factory](/factory/) · [The Comprehension Standard](/comprehension-standard/)
- 'Colour encodes the loop: <span style="color:var(--gold-ink)">feedforward / prose</span> · <span style="color:var(--brick)">enforced / refused</span> · <span style="color:var(--forest)">sanctioned / recorded</span>.'
---

## What earns a rule a promotion, and what does not {#rung-0}

The rule this page follows is one sentence: **money is integer cents, never float.** That rule is a good candidate for three reasons. If your rule cannot make all three claims, leave it as prose. Spend the effort where it matters.

{{< sequence >}}
block | Consequential | Being wrong costs money, and it costs it silently. A float that drifts a hundredth of a cent does not raise, does not fail a test, and does not appear in a log. It appears in a reconciliation report six weeks later.
warn | Recurrent | Different people and different agents have violated the rule more than once, in the same module. A rule broken once is an incident. A rule broken four times is a rule the prose is not carrying.
pass | Decidable | A machine can settle it. "No float in the money module" is a predicate over a syntax tree. "Use ports and adapters" is not, and no amount of promotion will make it one.
{{< /sequence >}}

That third test disqualifies most candidates. No gate can decide the design rules that matter most. Layering, dependency direction, and where business logic lives stay in prose. The code the agent imitates carries them. So do the humans who review it. Promotion is not a general answer to rule-following. Treat it as a narrow tool for invariants that are expensive and mechanical.

### The predicate, once

Everything below mounts this same function. It parses a source file, walks the tree, and returns a list of strings. It knows nothing about agents, tools, graphs, or models. That is why you can mount it in five places unchanged.

```code {caption="gate.py · the whole enforceable surface" tag="block" tagtext="40 lines, no dependencies"}
import ast

ALLOW = "money-gate: allow"          ⟦dim⟧# the sanctioned escape, per line⟦/dim⟧

def check(source: str, filename: str = "<source>") -> list[str]:
    """Return one message per float-shaped money expression. Empty list = clean."""
    lines = source.splitlines()
    problems = []

    def allowed(node) -> bool:
        line = lines[node.lineno - 1] if node.lineno <= len(lines) else ""
        return ALLOW in line

    for node in ast.walk(ast.parse(source, filename)):
        if allowed(node):
            continue
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            problems.append(f"{filename}:{node.lineno}: `/` yields a float; use `//`")
        elif isinstance(node, ast.Call) and getattr(node.func, "id", None) == "float":
            problems.append(f"{filename}:{node.lineno}: float() in a money path")
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            problems.append(f"{filename}:{node.lineno}: float literal {node.value!r}")

    return problems
```

{{< callout label="Stated ceiling" >}}

This predicate is a syntactic heuristic, not a proof. It cannot see a float arriving from a JSON payload, a database driver, or a function in another module. It is crude on purpose. A gate that is hard to explain is a gate people route around. It catches the common case: someone typed `/` where they meant `//`. It costs forty lines. Anything subtler is a test's job, or a type's.

{{< /callout >}}

## Prose, but injected by your own code {#rung-1}

The rule itself is one paragraph. A capable model reading it writes `//` most of the time. **Most of the time** is the operative phrase. That is what the next four rungs are for. Owning the harness does not change the sentence. It changes when the sentence is present.

```code {caption="rung1_prompt.py · conditional feedforward" tag="warn" tagtext="shapes the draft"}
from langchain.agents.middleware import wrap_model_call
from langchain_core.messages import SystemMessage

MONEY_RULE = (
    "Money is integer cents. Never float, never Decimal, never a string. "
    "Division is `//`. If you need a fraction of a cent you need a different "
    "function and a conversation, not a `/`."
)

@wrap_model_call
def inject_money_rule(request, handler):
    ⟦dim⟧"""Append the rule to the system message, but only when it is relevant."""⟦/dim⟧
    if not touches_money(request.messages):
        return handler(request)                ⟦dim⟧# spend the budget elsewhere⟦/dim⟧

    base = request.system_message
    text = base.content if isinstance(base, SystemMessage) else (base or "")
    joined = f"{text}\n\n## Money\n{MONEY_RULE}".strip()
    return handler(request.⟦warn⟧override⟦/warn⟧(system_message=SystemMessage(content=joined)))
```

A charter file is unconditional. Every rule pays for itself in context on every turn, including the turns about CSS. Assembling the prompt in code lets a rule cost nothing until it is relevant. That saving keeps a growing rule set from crowding out the task. The win is small. It is all rung 1 gains from being in a custom harness.

### What rung 1 buys

- **Universality.** It applies to every task, including the ones you did not anticipate. A gate only fires where you mounted it. Prose reaches everywhere the prompt goes.
- **The *why*.** A gate says no. Prose says why. The why stops the agent from working around the no.
- **Zero maintenance drift.** A sentence cannot break when you rename a module.

### What it cannot buy

- **A guarantee.** The rule competes for attention with everything else in the prompt. It loses that competition on long tasks.
- **Reach past the context window.** If the rule is not in what the model read, the rule does not exist for that turn.
- **Any force at all against the code.** If the tree is full of `/`, imitation beats instruction. The rule loses to the surrounding code every time.

{{< takeaway label="Promotion trigger" >}}

You wrote the rule clearly. It reaches the model. It was violated anyway. Not once under time pressure, but repeatedly, on a module where the cost is real. That pattern is the only evidence that justifies the next rung. Ask for it before you climb. That avoids a harness made entirely of gates.

{{< /takeaway >}}

## Make the violation unrepresentable {#rung-2}

Two tools do the same job. One needs every rung above it. The other needs none.

```code {caption="rung2_tools.py · the same job, two surfaces" tag="pass" tagtext="the rule is the type"}
@tool
def write_file(path: str, content: str) -> str:
    """Write content to a path in the working tree."""
    ⟦block⟧# `content` is a string, so any rule about what may be inside it⟦/block⟧
    ⟦block⟧# has to be enforced somewhere else. This tool forces rung 3.⟦/block⟧

@tool
def set_price(sku: str, ⟦pass⟧cents: int⟦/pass⟧) -> str:
    """Set a product's price, in integer cents."""
    ⟦pass⟧# There is no float-shaped argument to pass. The violation this⟦/pass⟧
    ⟦pass⟧# page is about cannot be expressed. No middleware, no ledger,⟦/pass⟧
    ⟦pass⟧# no retry loop, nothing to keep true as the code changes.⟦/pass⟧
    if cents < 0:
        raise ValueError("price cannot be negative")
```

A narrow tool is enforcement that costs nothing to run. It cannot drift out of sync with the rule. It produces a validation error the model can act on. No code of yours fires. Before you write a gate, ask whether the tool that permits the violation needed to be that wide. Often `write_file` exists because it was easy, not because the agent needs arbitrary writes.

### Where the ceiling is

{{< sequence >}}
warn | Coercion | A schema is not a proof. `cents: int` rejects `1080.5`. But validation silently coerces a whole-valued float like `1080.0` to `1080`. The coercion is harmless here. It would not be in every domain. Check what your validator does rather than assuming.
block | Irreducible width | Some tools have to take arbitrary text. No schema can express "valid money code" for a coding agent that edits source. Rung 3 exists for that case.
block | Not retrofittable | Narrowing a tool changes the agent's whole vocabulary. It changes every prompt that assumed the old one. Cheap when you are designing the surface. Expensive once a system depends on it.
{{< /sequence >}}

{{< callout label="The trigger for rung 3" >}}

You reach rung 3 the moment you cannot narrow the tool further and still have it do its job. For a coding agent, that moment comes almost immediately. The whole point of the tool is to write arbitrary source. Every rung above this one addresses the case where the schema has run out. For agents that edit code, that case is normal, not exceptional.

{{< /callout >}}

## Into the harness: a tool-call gate the agent cannot see {#rung-3}

LangChain's agent middleware wraps the tool-call boundary. A decorated function receives the request and a `handler`. It decides whether to call it. Refusing means returning a different `ToolMessage` instead of invoking the handler. The reason travels back to the model as an ordinary tool result. The model keeps working with the specifics.

```code {caption="rung3_middleware.py" tag="block" tagtext="the tool call never happens"}
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain_core.messages import ToolMessage

from gate import check, guards
from ledger import record
from rung2_tools import write_file

@wrap_tool_call
def money_gate(request, handler):
    ⟦dim⟧"""Refuse a write that puts a float in a money path."""⟦/dim⟧
    call = request.tool_call                   ⟦dim⟧# {"name", "args", "id"}⟦/dim⟧
    if call["name"] != "write_file":
        return handler(request)

    path = call["args"].get("path", "")
    if not guards(path):
        return handler(request)

    problems = check(call["args"].get("content", ""), path)
    if problems:
        record("blocked", rule="money-cents", path=path, detail=problems)
        return ⟦block⟧ToolMessage(⟦/block⟧
            content=(f"REFUSED by money-gate: {'; '.join(problems)}. "
                     "Money is integer cents. Use `//`, not `/`."),
            tool_call_id=call["id"],
            ⟦block⟧status="error",⟦/block⟧
        )

    record("passed", rule="money-cents", path=path)
    return handler(request)                    ⟦pass⟧# clean; let the write happen⟦/pass⟧

agent = create_agent(model="claude-opus-5",    ⟦dim⟧# reads ANTHROPIC_API_KEY⟦/dim⟧
                     tools=[write_file], middleware=[money_gate])
```

Read the refusal branch again. The whole rung is in it. The gate does not warn the model. It does not ask it to reconsider. It does not add a line to a system prompt hoping it lands. It returns before `handler(request)` is ever called. There is no write to undo. There was no write. The bad state never existed.

### What promotion bought

{{< tablewrap caption="the same rule, at the three rungs so far" >}}
| Property | 1 · Prose | 2 · Tool schema | 3 · Middleware |
| --- | --- | --- | --- |
| Holds when the model ignores it | No | Yes | Yes |
| Works on arbitrary source edits | Yes, weakly | No. A schema cannot express "valid money code" | Yes |
| Survives a model swap | Depends on the new model | Yes | Yes. It is not in the prompt, so the model is irrelevant to it |
| Reachable by prompt injection | Yes | No | No |
| Explains itself | Yes, that is its whole job | Only as a validation error | Yes, in the refusal text |
| ⟦row class='flag'⟧Cost | Tokens | Free, where it fits at all | Code to keep true as the rule changes |
{{< /tablewrap >}}

{{< takeaway label="The property worth naming" >}}

At rung 3 the constraint stops being part of the conversation. Prompt injection cannot reach it. A long context cannot crowd it out. A persuasive intermediate step cannot talk it down. The constraint is not a claim the model weighs. It is a branch in your code. That difference separates a rule the agent follows from an invariant the system has.

{{< /takeaway >}}

## The gate becomes a node with a bounded retry {#rung-4}

```code {caption="rung4_graph.py" tag="block" tagtext="fail closed after N attempts"}
from typing import Annotated, TypedDict
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import AnyMessage, add_messages

from gate import check
from ledger import record

MAX_ATTEMPTS = 3

class State(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    draft: str            ⟦dim⟧# the candidate source⟦/dim⟧
    problems: list[str]   ⟦dim⟧# why the gate refused, fed back to the writer⟦/dim⟧
    attempts: int

def write(state: State) -> dict:
    ⟦dim⟧"""Ask the model for money.py. state["problems"] is the feedback channel."""⟦/dim⟧
    ...

def gate(state: State) -> dict:
    problems = check(state["draft"], "money.py")
    record("blocked" if problems else "passed", rule="money-cents",
           path="money.py", detail=problems)
    return {"problems": problems, "attempts": state["attempts"] + 1}

def route(state: State) -> str:
    if not state["problems"]:
        return "accept"                       ⟦pass⟧# clean⟦/pass⟧
    if state["attempts"] >= MAX_ATTEMPTS:
        return "give_up"                      ⟦block⟧# fail closed, do not ship⟦/block⟧
    return "write"                            ⟦warn⟧# retry with the reason in state⟦/warn⟧

builder = StateGraph(State)
builder.add_node("write", write)
builder.add_node("gate", gate)
builder.add_node("give_up", lambda s: {"messages": ["money-gate: unresolved"]})

builder.add_edge(START, "write")
builder.add_edge("write", "gate")
builder.add_conditional_edges("gate", route, {
    "accept": END,
    "write": "write",
    "give_up": "give_up",
})
builder.add_edge("give_up", END)

graph = builder.compile()
```

Three things changed. Only one is about enforcement.

{{< sequence >}}
warn | The loop is bounded | An agent left to recover on its own can retry the same wrong idea until it exhausts a budget. `MAX_ATTEMPTS` is a number in your code. A persuasive model cannot renegotiate it.
block | Failure is a route | Giving up is a node, not an exception. It can notify, open a ticket, hand to a human, or write a record. The factory's governance gates are the same idea at a larger grain.
pass | The loop is legible | Someone can read the graph and see how many times a violation can recur before the system stops. At rung 3 that behavior existed, but only in the agent's judgment.
{{< /sequence >}}

{{< callout label="Do not climb here by default" >}}

Rung 4 buys control over the *recovery*, not stronger enforcement. Rung 3 already made the violation impossible. The graph makes the response to it explicit and bounded. If your agents recover on their own and you have never watched one thrash against a gate, this rung is ceremony. Climb it when you have seen the thrash. Or when the give-up path needs to do something other than stop.

{{< /callout >}}

## Gate the subagent, and write the ledger {#rung-5}

A subagent is a context boundary. Work happens in its own window. Only a summary returns to the planner. That boundary is a mount point. Gate what the subagent *returns*, and a violating result never enters the planner's history. The planner cannot later imitate a mistake it never saw.

```code {caption="rung5_deepagent.py" tag="block" tagtext="gated at the boundary"}
from deepagents import create_deep_agent

from rung2_tools import write_file
from rung3_middleware import money_gate       ⟦dim⟧# the same gate object, unchanged⟦/dim⟧

money_writer = {
    "name": "money-writer",
    "description": "Writes and edits anything under the money module.",
    "system_prompt": (
        "Money is integer cents. Never float. Division is `//`. "     ⟦warn⟧# rung 1 is still here⟦/warn⟧
        "A money-gate refusal names the exact line; fix that line."
    ),
    "tools": [write_file],
}

agent = create_deep_agent(
    model="anthropic:claude-opus-5",           ⟦dim⟧# reads ANTHROPIC_API_KEY⟦/dim⟧
    tools=[write_file],
    subagents=[money_writer],
    middleware=[money_gate],
)
```

The system prompt still carries the rule in prose. Rung 1 never stopped being useful. A gated agent that has not been told the rule burns turns rediscovering it by trial and error. **The rungs accumulate. They do not replace.** By rung 5 the harness states the same invariant in prose and enforces it at the tool boundary. It bounds the retry in the graph. It records every firing in the ledger. Each of those four mounts does a different job.

### The ledger, which is the actual point of rung 5

Every firing appends one line. The ledger is deliberately boring. Nothing else on this page tells you whether the work above was worth doing.

```code {caption="ledger.jsonl · one line per decision" tag="pass" tagtext="evidence"}
{"ts":"2026-08-18T14:02:11Z","rule":"money-cents","outcome":"⟦block⟧blocked⟦/block⟧","path":"billing/money.py",
 "detail":["billing/money.py:14: `/` yields a float; use `//`"],"run":"a41f"}
{"ts":"2026-08-18T14:02:19Z","rule":"money-cents","outcome":"⟦pass⟧passed⟦/pass⟧","path":"billing/money.py","run":"a41f"}
{"ts":"2026-08-18T16:40:03Z","rule":"money-cents","outcome":"⟦pass⟧allowed⟦/pass⟧","path":"billing/report.py",
 "detail":["line 88 carries `# money-gate: allow`"],"run":"b07c"}
```

{{< sequence >}}
block | blocked | The gate refused. A rule with a healthy block rate is doing work. A rule that has never blocked anything is a candidate for demotion.
pass | passed | The gate ran and found nothing. Counting the passes is what turns "it feels like this fires a lot" into a rate you can act on.
pass | allowed | Someone took the `money-gate: allow` escape, and that line is the most valuable one in the file. A rising allow rate means the rule no longer matches the code, so the rule is what needs fixing.
{{< /sequence >}}

{{< takeaway label="Why evidence is the top rung" >}}

Rungs 1 through 4 add constraint. Rung 5 adds the only thing that lets you ever take constraint away. Without a ledger, every gate you write is permanent by default. Nobody can argue it is not pulling its weight. That default is how a harness silently accretes into something nobody wants to touch.

{{< /takeaway >}}

## The move nobody makes: demotion {#demotion}

Read the ledger quarterly. It takes ten minutes. It answers a question the team is otherwise guessing at.

{{< tablewrap caption="reading the ledger, and what each pattern means" >}}
| Pattern over a quarter | What it means | Move |
| --- | --- | --- |
| Blocks steady, allows near zero | The rule is live and correctly scoped, catching real attempts. | Leave it. That gate is earning its keep. |
| Zero blocks, many passes | Nothing has tried to violate it in months. The code and the models have both settled. | **Demote to prose.** Delete the mount, keep the sentence. Re-promote if it comes back. |
| ⟦row class='flag'⟧Allows climbing | The predicate no longer matches how the code legitimately works. People are routing around it correctly. | Fix the predicate, or narrow its scope. Do not tighten the gate. |
| Blocks on the same line repeatedly | The gate is fighting the tree. Some existing code teaches the pattern the gate refuses. | Fix the code. A gate cannot out-argue imitation forever. |
| Never fired at all | The mount point is wrong, or the path filter never matches. The gate is decorative. | Verify with a deliberate violation, then fix the mount or delete it. |
{{< /tablewrap >}}

That second row is the one worth internalizing. It is the one people resist. A gate that has not blocked anything in a quarter is not proof the gate is working. The same silence is equally consistent with the gate being unnecessary. To tell the two apart, remove the gate and watch. Demotion is cheap and reversible. The sentence stays in the charter. The predicate stays in the repo. Re-promoting is a three-line change you have already done once.

### Where this page sits

Two other write-ups here overlap deliberately. They are not three points on one ladder. They are three different questions about whose code the constraint lives in.

{{< sequence >}}
warn | Guardrails | **Constraining a stock coding agent.** [Five guardrails](/guardrails/) covers someone else's agent. You shape it through the surfaces it exposes: its charter, its rules, its hook contract. You are a configurer.
block | This page | **Building a coding agent of your own.** No hook contract to conform to, because the loop is yours. The constraint is a branch in your code, and the engineering is choosing which of five mount points it belongs at.
pass | The factory | **Running any coding agent.** [A lights-on factory](/factory/) sits above both: it takes a tracker card and returns a merged pull request. The factory does not care whether the agent inside is stock or custom. Its gates are at the grain of whole jobs, not single tool calls.
{{< /sequence >}}

The rungs on this page have no equivalent in the other two. A stock agent gives you rung 1 and a hook, and nothing between them. A factory gates the job, not the `write_file` call inside it. Owning the loop puts tool schemas, tool-call interception, graph topology, and the subagent boundary on the table.

{{< takeaway label="The short version" >}}

Promote a rule only when its rung has demonstrably failed, and mount the same predicate rather than a new one. Keep every rung below it in place, and record enough to argue for taking it back down.

{{< /takeaway >}}
