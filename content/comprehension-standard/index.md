---
title: The Comprehension Standard v0.1
seo_title: The Comprehension Standard v0.1 · Ian Johnson
description: 'A short, forkable standard for teams shipping agent-written code: one law, four claims, four levels, and a merge bar. By Ian Johnson.'
social_title: The Comprehension Standard
social_description: Don't merge a change you can't explain. One law, four claims, four levels, and a merge bar a team can adopt in an afternoon.
twitter_description: Don't merge a change you can't explain. One law, four claims, four levels, and a merge bar a team can adopt in an afternoon.
og_type: article
author: Ian Johnson
voice_register: informational
fonts: mono
styles:
- letterpress/core.css
- letterpress/links.css
layout: letterpress
eyebrow:
- Harness Engineering
- The Comprehension Standard
- v0.1, forkable
headline: Don't merge a change you can't *explain*
standfirst: An agent can produce more correct-looking code in a day than a team can understand in a week. Nothing stops that except a rule about what you may merge. Every team says it wants to understand its own code. Then a standard turns that wish into something you can adopt, cite in a policy, and check in a pull request. It also gives you something to argue about when it gets inconvenient. This is that document, and it is deliberately short.
provenance:
- spec and reference implementation · [`github.com/tacoda/fulcorum-comprehension-standard`](https://github.com/tacoda/fulcorum-comprehension-standard)
- who it's for · any team merging agent-written code, and the lead who has to set the bar
- adoption cost · one afternoon to wire up, then the ongoing cost of meaning it
- license · CC BY 4.0. Fork it, rename it, change the fields. Keep the law.
signals:
- swatch: warn
  term: The claim
  desc: What the person merging asserts about the change. A human writes four fields in a pull request.
- swatch: block
  term: The gate
  desc: What the harness refuses. It can check that a claim was made. It cannot check that the claim is true.
- swatch: pass
  term: The evidence
  desc: The test that goes red if the claim is wrong. A red test turns an opinion into a fact.
toc_label: Standard sections
sections:
- id: s-0
  num: '0'
  meter:
  - 0
  - 0
  - 0
  - 0
  - 0
  meter_label: Adoption
  aria_label: Adoption
  title: Adopt it
  heading: Adopt it in an afternoon
  thesis: The whole standard is one law, one block of four fields, and a bar for when it's enforced. Three moves put it into a repo, and you can read the rest of the page afterward for the reasoning.
  chips:
  - kind: config
    label: file
    text: .github/pull_request_template.md
  - kind: hook
    label: gate
    text: hooks/comprehension-gate.py
  - kind: rule
    label: charter
    text: CLAUDE.md
- id: s-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: The law
  aria_label: The law
  title: The law
  heading: One law, and it is not negotiable
  thesis: Everything below is machinery for enforcing a single sentence.
  chips: []
- id: s-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: The claims
  aria_label: The claims
  title: Four claims
  heading: Four claims, made in the pull request
  thesis: '"I understand it" is unfalsifiable. Four short fields are not. The person asking for the merge writes this block in the pull request body.'
  chips: []
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: The levels
  aria_label: The levels
  title: Four levels
  heading: Four levels of comprehension
  thesis: Understanding is not binary, so the standard grades it. Each level rests on evidence somebody else can check, not on how confident the author feels.
  chips: []
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: The bar
  aria_label: The bar
  title: The merge bar
  heading: The merge bar, and its exemptions
  thesis: A standard that demands maximum rigor everywhere gets ignored everywhere. Set the bar at L2, raise it to L3 where being wrong is expensive, and write the exemptions down before you need them.
  chips: []
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Conformance
  aria_label: Conformance
  title: Conformance
  heading: What it means to conform
  thesis: Conformance is a property of a team's process. There is no auditor, no badge, and no way to fail it other than by not doing it.
  chips: []
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Reference impl
  aria_label: Reference implementation
  title: Reference impl
  heading: Reference implementation
  thesis: A template asks for the claim. A gate refuses a pull request without one. Both are short enough to read in full, which is deliberate.
  chips:
  - kind: config
    label: template
    text: .github/pull_request_template.md
  - kind: gate
    label: gate
    text: comprehension-gate.py
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Non-goals
  aria_label: Non-goals
  title: Non-goals
  heading: Scope, non-goals, and known weaknesses
  thesis: What this standard refuses to be, and where it is most likely to fail you, both stated before you adopt it rather than after.
  chips: []
- id: s-8
  num: '8'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Version
  aria_label: Version and fork
  title: Version & fork
  heading: Version, license, and how to fork it
  thesis: v0.1, CC BY 4.0. Forking is the expected case, not the exception.
  chips: []
footer:
- '**The Comprehension Standard**, v0.1, CC BY 4.0. **Ian Johnson**, *Harness Engineering*.'
- Spec and reference implementation · [`github.com/tacoda/fulcorum-comprehension-standard`](https://github.com/tacoda/fulcorum-comprehension-standard)
- Related · [Reverse-review](/reverse-review/) · [Junior to senior in the age of AI](/junior-to-senior/)
- 'Colour encodes role: <span style="color:var(--gold-ink)">the claim</span> · <span style="color:var(--brick)">the gate</span> · <span style="color:var(--forest)">the evidence</span>.'
---

## Adopt it in an afternoon {#s-0}

```code {caption="the three moves" tag="pass" tagtext="one afternoon"}
git clone https://github.com/tacoda/fulcorum-comprehension-standard.git

⟦dim⟧# 1. the claim: every PR now asks for four fields⟦/dim⟧
cp fulcorum-comprehension-standard/.github/pull_request_template.md .github/

⟦dim⟧# 2. the gate: refuse a PR whose block is missing or unfilled⟦/dim⟧
cp fulcorum-comprehension-standard/hooks/comprehension-gate.py .github/scripts/

⟦dim⟧# 3. the law: put it where the agent reads it, not just where people do⟦/dim⟧
cat fulcorum-comprehension-standard/LAW.md >> CLAUDE.md
```

Then decide one thing as a team and write it down: **which changes require which level** (section 4). That decision is the standard. Everything else is plumbing.

{{< callout label="The honest cost" >}}

Wiring this up takes an afternoon. Meaning it takes longer, because the first week it will block a change somebody wants merged. So the standard is only worth anything if it holds that week. A gate the team waves through is worse than no gate, because it teaches people that written rules here are decorative.

{{< /callout >}}

## One law, and it is not negotiable {#s-1}

{{< callout label="The law" >}}

**Don't merge a change you can't explain.** Not to a reviewer, not to the agent, not out loud in your own words. If you cannot say what it does, you have not finished reading it.

{{< /callout >}}

"Explain" is doing real work in that sentence, so pin it down. Explaining is not summarizing the diff back. A diff summary is a restatement of syntax, and the agent will write you a beautiful one on request. Explaining means you can say what the change *does to the system*, where it enters and where it leaves, and what rule it obeys. Then the hard one: what would have to be true for it to be wrong. Those four things are section 2.

The law binds the person who merges, not the person or process that wrote the code. That distinction is the point. When an agent writes the change, authorship stops being a useful place to put accountability. The author has none: it doesn't get paged, doesn't sit in the postmortem, doesn't answer for the outage. Merging is the last human decision in the chain, so that is where the obligation lands.

{{< takeaway label="Why a law and not a guideline" >}}

Guidelines lose to deadlines, quietly and every time. Understanding is the one obligation a team cannot hand to a tool. So the standard states it as an absolute and writes the exceptions down in advance (section 4), not under pressure.

{{< /takeaway >}}

## Four claims, made in the pull request {#s-2}

```code {caption="the comprehension block" tag="warn" tagtext="written by a human, in the PR"}
⟦warn⟧comprehension:⟦/warn⟧
  does:      <what this change does to the system, in one sentence>
  seam:      <where it enters> -> <where it leaves>
  policy:    <the rule or doc this obeys>   | CHARTER-GAP
  falsifier: <the case that would make this wrong>
             covered by: <test name>         | NONE
```

{{< sequence >}}
none | does | **One sentence, about behavior, not about code.** "Adds a helper and updates two callers" is a description of the diff. "Cash totals now round down to the nickel instead of to the nearest one" is a description of the change. If the sentence needs an "and" you may be merging two changes.
none | seam | **Entry and exit.** Where does data reach this code, and where does the effect land: a response, a row, a file, a charge. This field catches the author who read the function but not its callers. That is the most common way a change looks understood and is not.
warn | policy | **Cite the rule this obeys.** A charter rule, a doc, a ticket, an ADR. If nothing in the repo answers "why is it written this way," write `CHARTER-GAP` and open an issue. That is a finding, not a failure, and it is one of the more valuable things a junior produces.
block | falsifier | **Name the case that would make this wrong, then name the test that covers it.** That pairing separates reading from understanding. If you cannot describe a world in which this change is incorrect, you don't yet know what it does. The standard allows `NONE`, and it means you shipped a declared risk instead of a hidden one.
{{< /sequence >}}

Four fields, well under a minute when you actually understand the change, and genuinely hard when you don't. That asymmetry is the entire mechanism. The block is not paperwork about the work. It is the shortest test that the work was understood.

{{< callout label="Don't let the agent fill this in" >}}

Asking the agent to write your comprehension block produces four fluent, plausible, often correct sentences. It also teaches you nothing, which inverts the whole exercise. Write it first, in your own words. Then, if you like, ask the agent to argue with it. Getting corrected after you have committed to an answer is how the judgment actually forms.

{{< /callout >}}

## Four levels of comprehension {#s-3}

{{< tablewrap caption="CS v0.1 comprehension levels" >}}
| Level | The claim | Observable evidence |
| --- | --- | --- |
| **L0** Passing | "The tests passed." | A green pipeline. It makes no claim about the change itself, and nobody should read one into green. |
| **L1** Restatement | "I can say what it does and where it lands." | `does` and `seam` filled and accurate. The author can restate both without opening the diff again. |
| **L2** Falsification | "I can say how it would be wrong, and I checked." | All four fields filled. A named test covers the `falsifier`, and that test goes red if you revert or break the change. |
| **L3** Defense | "I can say why this way and not the other way." | L2, plus the author names the alternative not taken and why this one is the choice the codebase's policy requires. The change survives a reviewer who argues the alternative. |
{{< /tablewrap >}}

The jump from L1 to L2 is the one that matters and the one people skip. L1 is a description, and an agent can hand you a correct description of code that is quietly wrong. L2 requires you to have imagined the failure and gone looking for it. That is the habit the whole standard exists to install, and it is exactly the habit that shipping-fast erodes first.

L3 is where architecture lives. Most contested engineering decisions have several answers that all work, and the right one is the one consistent with how this system already does things. An agent optimizes for a working answer and has no stake in that consistency, which is why drift compounds silently in agent-heavy codebases.

{{< takeaway label="Levels grade diffs, not people" >}}

A level describes a change at merge time, not an engineer's seniority. A staff engineer merges an L1 dependency bump on Tuesday. A first-year engineer merges an L3 change to a pricing rule on Wednesday. Read the levels as a career ladder, and you turn a useful tool into an insult.

{{< /takeaway >}}

## The merge bar, and its exemptions {#s-4}

{{< sequence >}}
pass | Default | **L2 for ordinary changes.** All four fields, a real falsifier, a test that covers it. That is the working bar, and it should feel routine, not ceremonial.
block | Raise to L3 | **Money, security and authorization, data integrity and migrations, anything with a written policy, and anything you cannot cheaply roll back.** These are the changes where a plausible answer and a correct answer diverge quietly and expensively.
warn | Drop to L1 | **Changes with no semantics:** formatting, generated files, copy edits, dependency bumps with an unchanged lock. Name the categories explicitly in your charter, because an unwritten exemption list expands to fit the deadline.
none | Never L0 | L0 describes what green means, not a bar anyone may merge at. It exists in this document so that "the tests passed" has a name, and so a reviewer can call it the non-claim it is.
{{< /sequence >}}

One rule of thumb keeps the L3 list honest: ask what the cost is of being confidently wrong. If the answer is a refund program, an incident, a regulator, or a migration you cannot reverse, it is L3. If the answer is a follow-up commit, it is L2.

{{< callout label="The failure mode to watch" >}}

The bar does not erode because somebody argued it down. It erodes by exemption creep: one urgent change waved through, then the next one citing the first as precedent. If you skip the bar, record that skip and its reason in the PR, in the same block. A logged exception is a decision. An unlogged one is a new default.

{{< /callout >}}

## What it means to conform {#s-5}

A team conforms to **CS v0.1** if all five of these hold:

{{< sequence >}}
warn | 1 · The law | The law lives in the charter *the agent reads*, not only in a wiki page humans have bookmarked. If the agent never sees it, it is not part of the system.
warn | 2 · The claim | Every merged pull request carries a filled comprehension block. The person requesting the merge writes it.
block | 3 · The bar | The team writes the merge bar down, including the L3 list and the exemption list. Exceptions go in the PR, never silently.
block | 4 · The gaps | `CHARTER-GAP` reaches a human who owns and answers it. If people only type it into a box and never read it, field three of the block is theater.
pass | 5 · The review | Reviews examine the claims, not only the diff, and a reviewer who never disputes a `falsifier` is not reviewing comprehension. [Reverse-review](/reverse-review/) is the exercise that trains this.
{{< /sequence >}}

{{< takeaway label="Team-level, on purpose" >}}

Every conformance item describes something the team does, never something a person scores. None of this is politeness. A standard that produces per-person numbers becomes a performance instrument within a quarter. Then people optimize the number instead of the understanding, and you have paid for the ceremony without buying the comprehension.

{{< /takeaway >}}

## Reference implementation {#s-6}

### 1 · The template asks

````code {caption=".github/pull_request_template.md" tag="warn" tagtext="the claim"}
## What and why

<!-- Required by the Comprehension Standard v0.1. Write this yourself,
     before you ask the agent for anything. Level: L2 default, L3 for
     money, security, data integrity, or a written policy. -->

```comprehension
does:
seam:
policy:
falsifier:
           covered by:
```

level: L2
exception: none
````

### 2 · The gate refuses

````code {caption="hooks/comprehension-gate.py, run in CI on the PR body" tag="block" tagtext="exit 1 blocks the merge"}
import re, sys

REQUIRED = ("does", "seam", "policy", "falsifier")
PLACEHOLDER = re.compile(r"^(todo|tbd|n/?a|\.+|\?+)$", re.I)

def check(body):
    block = re.search(r"```comprehension\n(.*?)```", body, re.S)
    if not block:
        return ["no comprehension block in the PR body"]

    text = block.group(1)
    ⟦dim⟧# [ \t] not \s: \s spans newlines, so an empty field eats the next one⟦/dim⟧
    fields = dict(re.findall(r"^[ \t]*(\w+):[ \t]*(.*)$", text, re.M))
    problems = []
    for name in REQUIRED:
        value = fields.get(name, "").strip()
        if not value:
            problems.append(f"{name}: empty")
        elif PLACEHOLDER.match(value):
            problems.append(f"{name}: placeholder ({value!r})")

    falsifier = fields.get("falsifier", "").strip()
    if falsifier and falsifier.upper() != "NONE":
        if not re.search(r"covered by:[ \t]*\S+", text):
            problems.append("falsifier: named, but no covering test")
    return problems

if __name__ == "__main__":
    found = check(sys.stdin.read())
    for p in found:
        print(f"⟦block⟧comprehension-gate: {p}⟦/block⟧")
    sys.exit(1 if found else 0)
````

Roughly twenty-five lines, and that is the whole enforceable surface. Everything else in this document is a decision a team makes. That split is the right division of labor: machines are good at insisting a step happened, and bad at judging whether it happened well.

{{< callout label="What this gate cannot do" >}}

It checks that four fields exist and are not placeholders. It has no opinion about whether they are true. So a confident, articulate, entirely wrong block passes cleanly, and any honest description of this standard must say so. The gate buys one thing: nobody merges without *making* the claim, and a claim on the record invites dispute. Disputing it is human work. [Reverse-review](/reverse-review/) is how a team gets good at that work.

{{< /callout >}}

## Scope, non-goals, and known weaknesses {#s-7}

### Non-goals

- **Not a certification.** No badge, no exam, no auditor, no registry. If someone sells you compliance with this, they made that up.
- **Not a performance metric.** Block fill rate never belongs in a review packet: score it and you will get four true sentences guarding a change nobody read.
- **Not a replacement** for tests, types, static analysis, or review. It sits on top of those and assumes they exist.
- **Not a maturity model.** There are no organizational tiers to ascend. A team either does the five things in section 5 or does not.
- **Not anti-agent.** Use the agent for everything, including as a tutor on the code it just wrote, because the standard governs what you merge, not what you generate.

### Where it is weakest

- **`falsifier` is the field people fake first.** The tell is a falsifier restating the happy path inverted ("it would be wrong if it returned the wrong value"). A real falsifier, by contrast, names a specific input and a specific wrong outcome.
- **The standard is uncomfortable on very large diffs.** One sentence for a 900-line change is either a lie or an argument for splitting the change. Usually the second.
- **It does nothing for code already merged.** This is a bar on new changes. Comprehension debt already in the tree needs a different instrument.
- **v0.1 is small-team evidence.** It has been used on small teams. There is no data on how it behaves across a large organization, and claiming otherwise would be exactly the kind of plausible, unfalsifiable statement this document exists to catch.

{{< takeaway label="The one thing it does grade" >}}

Diffs and reviews. Never people. If your adoption ends with a dashboard ranking engineers, you have built something else and should stop calling it this.

{{< /takeaway >}}

## Version, license, and how to fork it {#s-8}

### Forking

- **Keep the law.** Everything else is implementation. A fork that drops the law is a different document and should have a different name.
- **Change the fields to fit your domain.** A team shipping infrastructure might swap `seam` for `blast-radius`. A team on regulated data might add `data-class`. Four to five fields is the working range, and past that people stop reading them.
- **Set your own L3 list.** The one in section 4 is a starting point, not a claim about your business.
- **Version your fork and date it.** A standard nobody can cite by version cannot be argued with, and being arguable is most of the value.

### What would move this to v0.2

- Field names that survived contact with teams that did not write them.
- An exemption list that stopped needing constant patching, which is the signal it finally describes reality.
- Actual evidence about faking: how often blocks are filled fluently and wrongly, and whether reviewers catch it. That number decides whether this standard does anything at all.

{{< takeaway label="Where to go next" >}}

The standard sets the bar. [Reverse-review](/reverse-review/) is the weekly exercise that trains people to clear it and to dispute a claim that only looks cleared. [The junior-to-senior workshop](/junior-to-senior/) is the one-hour lab where the whole idea starts, with a green test suite and a customer quietly overcharged a nickel.

{{< /takeaway >}}
