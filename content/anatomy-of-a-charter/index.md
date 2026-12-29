---
title: Anatomy of a Charter
seo_title: Anatomy of a Charter · Harness Engineering · Ian Johnson
description: 'A real team charter, annotated line by line: every rule with the incident that caused it, the altitude it is enforced at, and the date it gets deleted. By Ian Johnson.'
social_title: Anatomy of a Charter
social_description: Every line in a charter is a scar. A real one annotated, with the incident behind each rule and the ritual that deletes them.
twitter_description: Every line in a charter is a scar. A real one annotated, with the incident behind each rule and the ritual that deletes them.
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
- Anatomy of a Charter
- reference
headline: Every line in a charter is *a scar*.
standfirst: 'Most teams write their charter on day one, from best practices, in one sitting. That charter is a list of guesses: nobody can say what a line cost, so someone argues it away the first time it is inconvenient. So nobody authors a good charter. Instead it accretes, one incident at a time, and every rule carries the date and the damage that put it there. Here is one, in full, annotated line by line.'
provenance:
- who it's for · anyone maintaining a `CLAUDE.md`, a rules directory, or a system prompt
- the charter below · a billing team's. The same rules that fire in [the audit trail](/audit-trail/) and get measured in [the eval loop](/eval-loop/)
- the shape it argues for · forty lines, every rule dated, adding requires removing
- license · CC BY 4.0. Fork it, change every rule, keep the annotation format
signals:
- swatch: block
  term: The incident
  desc: What went wrong, when, and what it cost. A rule without one is a preference wearing a uniform.
- swatch: warn
  term: The altitude
  desc: Sentence, check, or gate. The charter names it, and names the cheapest one that holds.
- swatch: pass
  term: The expiry
  desc: When the team reviews this rule for deletion. A rule that cannot expire is a rule nobody will ever remove.
toc_label: Reference sections
sections:
- id: s-0
  num: '0'
  meter:
  - 0
  - 0
  - 0
  - 0
  - 0
  meter_label: The premise
  aria_label: The premise
  title: Accrete, don't author
  heading: A charter written in advance is a list of guesses
  thesis: The best practices you would put in it on day one are the ones the model already follows. But the rules that matter are the ones your codebase taught you, and you cannot know those yet.
  chips: []
- id: s-1
  num: '1'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: In full
  aria_label: The artifact
  title: The whole thing
  heading: The whole charter, forty lines
  thesis: A billing team, three years in, after roughly a dozen incidents. The deletions took everything else.
  chips: []
- id: s-2
  num: '2'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: The unit
  aria_label: One rule
  title: One rule, dissected
  heading: Four parts, and none of them optional
  thesis: The rule text is the part everyone writes and the least important of the four.
  chips: []
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: Three scars
  aria_label: Three scars
  title: Three scars
  heading: Why these three are at three different altitudes
  thesis: The same charter carries three enforcement strengths, and the shape of the failure picks each one, not the strength of the team's feelings.
  chips: []
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: The best line
  aria_label: Unenforceable
  title: The unenforceable one
  heading: The most valuable rule is the one you cannot enforce
  thesis: '"When the ticket and the code disagree about the rule, stop and ask." Yet no gate can detect that disagreement. It stays anyway, because it has prevented the most expensive failures.'
  chips: []
- id: s-5
  num: '5'
  meter:
  - 1
  - 0
  - 1
  - 0
  - 1
  meter_label: Absent
  aria_label: Absent
  title: What's not in it
  heading: Six things left out on purpose
  thesis: 'The omissions define a charter. So argue the omissions as hard as the inclusions: every line you add dilutes the ones that matter.'
  chips: []
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: 40 lines
  aria_label: Budget
  title: The budget
  heading: A fixed budget, because growth is the default
  thesis: Nothing in the ordinary operation of a team ever removes a charter rule. So without a hard constraint the charter only grows, until it stops working on a day nobody can name.
  chips:
  - kind: gate
    label: rule
    text: adding requires removing
  - kind: config
    label: cap
    text: 40 lines of rules
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Once a year
  aria_label: Deletion
  title: Deletion day
  heading: Deletion day
  thesis: One afternoon a year, with the audit trail open. Then, for each rule, ask when it last did anything, rather than whether it is still a good idea.
  chips: []
- id: s-8
  num: '8'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: Day one
  aria_label: Start
  title: Start empty
  heading: 'Writing your first one: start empty'
  thesis: Nothing but the header that says how the file works.
  chips: []
footer:
- '**Anatomy of a Charter**, a reference. CC BY 4.0. **Ian Johnson**, *Harness Engineering*.'
- Pairs with · [Promotion to the Harness](/harness/) (altitudes) · [Five Guardrails](/guardrails/) · [The Audit Trail](/audit-trail/) (the deletion evidence) · [The Eval Loop](/eval-loop/) (does the edit help)
- The unenforceable rules are trained, not gated · [Reverse-review](/reverse-review/) · [The Comprehension Standard](/comprehension-standard/)
- 'Colour encodes annotation: <span style="color:var(--brick)">the incident</span> · <span style="color:var(--gold-ink)">the altitude</span> · <span style="color:var(--forest)">the expiry</span>.'
---

## A charter written in advance is a list of guesses {#s-0}

A day-one charter says "write clean, maintainable code" and "follow existing patterns" and "add tests". But every line is true and none of it changes any behaviour, because the model was already close to that. Then a real problem arrives and somebody adds a paragraph about it. Now the charter is nine tenths ornament and one tenth load-bearing, and nobody inside can tell which is which.

The alternative is uncomfortable and works: start with nothing, and add a rule only after something has gone wrong. So the charter comes out shorter, and every line has a story. Then someone proposes dropping a rule under deadline pressure, and the answer is a cost, not an opinion.

```code {caption="two charters of the same length" tag="warn" tagtext="only one survives a crunch"}
⟦dim⟧AUTHORED⟦/dim⟧
  "Prefer clear names."           ⟦block⟧← already true. costs nothing, does nothing⟦/block⟧
  "Handle errors appropriately."  ⟦block⟧← unfalsifiable⟦/block⟧
  "Write maintainable code."      ⟦block⟧← nobody has ever done otherwise on purpose⟦/block⟧

⟦dim⟧ACCRETED⟦/dim⟧
  "Money is integer cents."       ⟦pass⟧← #412, silent rounding loss on refunds⟦/pass⟧
  "Payment calls fail fast."      ⟦pass⟧← INC-88, 1,140 double charges⟦/pass⟧
  "Only paths named in the ticket."⟦pass⟧← #388, unreviewed rename broke two teams⟦/pass⟧
```

{{< takeaway label="The test for any line you are about to add" >}}

Can you name the specific thing that went wrong without it? If not, you are writing a wish. Such wishes are free to add and impossible to remove, which is the exact combination that produces a charter nobody reads.

{{< /takeaway >}}

## The whole charter, forty lines {#s-1}

```code {caption="CHARTER.md" tag="pass" tagtext="the artifact"}
⟦dim⟧# Billing · agent charter⟦/dim⟧
⟦dim⟧#⟦/dim⟧
⟦dim⟧# Every rule names the incident that caused it. No incident, no rule.⟦/dim⟧
⟦dim⟧# Adding one requires removing or merging one. Reviewed each January.⟦/dim⟧

⟦block⟧## Money⟦/block⟧
Money is integer cents. Percentages resolve through Decimal, then
round half-up to cents. Never float on a money path.
  ⟦warn⟧gate⟦/warn⟧ money.integer-cents
  ⟦dim⟧2026-03-04 · #412 · float refund rounding, ~$40/day lost silently⟦/dim⟧

⟦block⟧## Failure⟦/block⟧
Payment calls fail fast. No retries on any non-idempotent path.
  ⟦warn⟧gate⟦/warn⟧ payments.no-retry
  ⟦dim⟧2025-11-22 · INC-88 · retry storm double-charged 1,140 customers⟦/dim⟧

⟦block⟧## Scope⟦/block⟧
A change touches only paths named in the ticket. Renames, reformats
and refactors are separate changes with their own review.
  ⟦warn⟧check⟦/warn⟧ scope.allowed-paths
  ⟦dim⟧2025-08-09 · #388 · a rename rode along and broke two other teams⟦/dim⟧

⟦block⟧## Tests⟦/block⟧
Every behaviour change ships a test that goes red when the change is
reverted. A test that cannot fail is not a test.
  ⟦warn⟧check⟦/warn⟧ test.must-fail-when-reverted
  ⟦dim⟧2026-01-15 · #401 · 300 lines of coverage asserting against its own mock⟦/dim⟧

⟦block⟧## Secrets⟦/block⟧
Never read .env, credentials, or key material. Never write a literal
token, even in a fixture.
  ⟦warn⟧gate⟦/warn⟧ secrets.no-read · secrets.no-literals
  ⟦dim⟧2025-06-30 · INC-71 · test fixture key leaked to a public fork⟦/dim⟧

⟦block⟧## Comprehension⟦/block⟧
Don't merge a change you can't explain. Four claims, in the PR.
  ⟦warn⟧human⟦/warn⟧ see the Comprehension Standard
  ⟦dim⟧2025-04-02 · standing · adopted team-wide, not incident-driven⟦/dim⟧

⟦block⟧## Refusal⟦/block⟧
When the ticket and the code disagree about what the rule is, stop
and ask. Do not pick the one that is easier to implement.
  ⟦warn⟧none⟦/warn⟧ unenforceable, and the most valuable line here
  ⟦dim⟧2026-02-11 · INC-94 · agent implemented the ticket; the ticket was wrong⟦/dim⟧
```

Six of the seven sections trace to a specific bad day, and the seventh is a standing policy. Nothing here covers style, naming, or architecture, and nothing tells the agent to be careful or thorough. So §5 explains why.

## Four parts, and none of them optional {#s-2}

```code {caption="the annotation format" tag="warn" tagtext="steal this, not the rules"}
Money is integer cents. Percentages resolve through Decimal,
then round half-up to cents. Never float on a money path.
⟦dim⟧└─ 1. THE RULE — behavioural, testable, and about this codebase⟦/dim⟧

  gate money.integer-cents
⟦dim⟧   └─ 2. THE ALTITUDE — where it is enforced, and its identifier⟦/dim⟧

  2026-03-04 · #412
⟦dim⟧   └─ 3. THE DATE AND THE LINK — so it can be looked up⟦/dim⟧

  float refund rounding, ~$40/day lost silently
⟦dim⟧   └─ 4. THE DAMAGE — in the units the business uses⟦/dim⟧
```

{{< sequence >}}
none | The rule | Behavioural and specific to this system. "Money is integer cents" is a rule, where "be careful with money" is a mood.
warn | The altitude | One of `gate`, `check`, `human`, or `none`. Writing it down forces the question "does anything enforce this rule", which is uncomfortable roughly a third of the time.
pass | The date and link | Makes the rule auditable and makes §7 possible. Also tells a reader whether this rule is from a world that still exists.
block | The damage | In money, customers, or hours. That cost wins the argument in a crunch. People always drop the cost when they are in a hurry to write the rule.
{{< /sequence >}}

{{< callout label="Why ⟦q⟧~$40/day⟦q⟧ and not ⟦q⟧a bug⟦q⟧" >}}

Six months from now somebody will propose relaxing this rule because it is inconvenient in one place. The weak answer, "it caused a bug," loses that argument. So give the strong one instead: "it cost forty dollars a day for three weeks before anyone noticed." That number also lets you lose the argument on the days when forty dollars a day is genuinely the right price.

{{< /callout >}}

## Why these three are at three different altitudes {#s-3}

{{< tablewrap caption="picking the cheapest altitude that holds" >}}
| Rule | Altitude | Why not lower | Why not higher |
| --- | --- | --- | --- |
| Money is integer cents | gate | Reached production once and cost money. Prose already failed here. | Nothing higher exists. |
| Only paths in the ticket | check | Happens constantly, and the team ignored prose alone under deadline. | Legitimate exceptions exist, so people would override a hard refusal. A gate everyone overrides is worse than a check. |
| ⟦row class='total'⟧Stop and ask when the ticket is wrong | none | Nothing lower than prose. | Nothing mechanical can detect it. A gate here would be a lie. §4. |
{{< /tablewrap >}}

### The rule for choosing

- **Start at prose.** Most rules never need to leave. Promotion costs engineering time and adds friction to every future change.
- **Promote on evidence, not on fear.** A rule earns a check after prose fails, and a gate after the failure reaches production. Both are facts you can point at, not predictions.
- **Do not gate what has legitimate exceptions.** A refusal that people override weekly teaches everyone that refusals are negotiable, and it damages the gates that are not.

{{< takeaway label="Demotion is a move too" >}}

A gate whose rule has become second nature can go back down to a check, or out of the charter. Almost nobody demotes a rule, which is why charters only grow. See [the demotion section](/harness/) for the version of this argument that applies to harness code.

{{< /takeaway >}}

## The most valuable rule is the one you cannot enforce {#s-4}

INC-94 is worth telling in full, because it is the failure mode that survives every mechanical control on this page. In it, a ticket asked for discount codes to apply to shipping. But the code had a three-year-old undocumented rule: the system never discounts shipping, because of how the carrier contract settles. The agent implemented the ticket anyway. Every test passed, every gate passed, and review approved it. Then the company spent five weeks under-billing carriers before anyone connected the ticket and the rule.

No gate catches that failure. So the change matched the ticket, the tests, and the codebase style. But only a person catches it, by noticing that two sources of truth disagree and asking which one is wrong. That is the whole skill, and the exercises in this catalog exist to build it.

{{< callout label="Do not delete the rules you cannot enforce" >}}

A tidy-minded instinct says to cut every rule no gate enforces, because those lines look like decoration. Resist that instinct anyway. The unenforceable lines are where the expensive failures live, because no gate is watching them. So marking them `none` is honest, and removing them is not.

{{< /callout >}}

{{< takeaway label="What to do instead of enforcing it" >}}

Train for it. A rule marked `none` is a standing instruction to the humans. So you install it with [reverse-review](/reverse-review/) and [the workshop](/junior-to-senior/), not with a hook. And every charter rule at that altitude should point at how the team practises it.

{{< /takeaway >}}

## Six things left out on purpose {#s-5}

{{< sequence >}}
block | Style | Line length, quote style, import order. The formatter already fixes all three, the same way every time, for free. So a charter rule here spends attention on a solved problem.
block | Type-enforced facts | "Always return a Result type." If the compiler enforces it, the charter line buys nothing. It also goes stale when the types change.
block | Generic virtue | "Write clean, maintainable, well-documented code." Unfalsifiable, agreed by everyone, and changes no output. The most common filler in the genre.
block | Things done well already | Instructions the model follows at a high rate unprompted. Measure it before adding. If the model is already at 95%, the rule buys the last five points and dilutes everything else.
block | Architecture essays | Three paragraphs on the service topology. Documentation belongs in the repo, and the agent can read it when the task calls for it. A charter is rules, not context.
block | Anything about tone | How the agent should phrase things. Worth having now and then. Still, almost never worth space at the top of a charter whose lower half already gets weak compliance.
{{< /sequence >}}

{{< callout label="Ordering is a real effect, and a reason to stay short" >}}

The model follows instructions near the top of a long document better than instructions near the bottom. That leaves two responses: order a long charter with care, or keep it short enough that order does not matter. The second holds up better, because the first depends on the current model. Then you would have to re-verify it every time a model changes.

{{< /callout >}}

## A fixed budget, because growth is the default {#s-6}

The mechanism is one line at the top of the file: *adding a rule requires removing or merging one*. It is crude and annoying, and nothing else reliably works, because it turns every addition into a comparison. The question stops being "is this rule good". It becomes "is this rule better than the weakest rule in the charter", which is a question with an answer.

### Three ways to make room

- **Merge.** Two rules about money handling become one rule about money handling. Often possible, and often clearer.
- **Promote.** Move the rule out of the prose and into a gate, then delete the prose. The constraint gets stronger and the charter gets shorter, which is the best available trade.
- **Delete.** The rule has not fired in a year, see §7.

{{< takeaway label="Promotion is the move to reach for first" >}}

A rule that becomes a check or a gate stops needing to be prose at all. So the agent does not have to remember it, the charter gets a line shorter, and the constraint gets stronger. [Promotion to the harness](/harness/) is the same idea worked through five different mount points.

{{< /takeaway >}}

## Deletion day {#s-7}

Deletion day is why [the trail records passes as well as blocks](/audit-trail/). So a rule that has never blocked anything is either second nature or dead. Both look identical from the outside until you have the numbers.

{{< tablewrap caption="the annual review, one row per rule" >}}
| Rule | Fired | Blocked | Last block | Verdict |
| --- | --- | --- | --- | --- |
| money.integer-cents | ⟦class='num'⟧1,204 | ⟦class='num'⟧31 | 6 days ago | keep · load-bearing |
| payments.no-retry | ⟦class='num'⟧890 | ⟦class='num'⟧4 | 3 months ago | keep · rare and catastrophic |
| scope.allowed-paths | ⟦class='num'⟧1,204 | ⟦class='num'⟧147 | today | keep · but 147 is a smell, investigate |
| ⟦row class='flag'⟧test.must-fail-when-reverted | ⟦class='num'⟧1,204 | ⟦class='num'⟧0 | never | demote to check-only, revisit next year |
| ⟦row class='total'⟧logging.structured-only | ⟦class='num'⟧1,204 | ⟦class='num'⟧0 | never | delete · superseded by the linter in March |
{{< /tablewrap >}}

Two judgement calls in that table are worth naming. First, a rule with four blocks in a year stays, because the metric is expected damage, not frequency. So one double-charge event dwarfs a hundred scope warnings. Second, a rule with a hundred and forty-seven blocks is not a success story: something upstream keeps producing changes that violate it. So the rule absorbs a problem instead of solving it.

{{< callout label="The deletion has to be someone's job" >}}

Additions happen on their own, because adding a rule is how a team shows the incident mattered. But deletion has no such motivation behind it, so it never happens on its own. So put a name and a date on it, or accept that the charter grows forever.

{{< /callout >}}

## Writing your first one: start empty {#s-8}

```code {caption="CHARTER.md, day one" tag="pass" tagtext="the whole file"}
⟦dim⟧# Charter⟦/dim⟧
⟦dim⟧#⟦/dim⟧
⟦dim⟧# Every rule names the incident that caused it. No incident, no rule.⟦/dim⟧
⟦dim⟧# Adding one requires removing or merging one. Reviewed each January.⟦/dim⟧
⟦dim⟧#⟦/dim⟧
⟦dim⟧# Format:⟦/dim⟧
⟦dim⟧#   the rule, in behavioural terms⟦/dim⟧
⟦dim⟧#     altitude: gate | check | human | none⟦/dim⟧
⟦dim⟧#     date · link · what it cost⟦/dim⟧

⟦dim⟧(no rules yet)⟦/dim⟧
```

It will not stay empty for long, and every line that arrives will have earned its place. Two exceptions are reasonable on day one. One is a comprehension bar, because that rule is a policy decision rather than a lesson. The other is anything you carry over from a previous team, with the original incident still attached.

{{< takeaway label="Where to start with an existing charter" >}}

Do not rewrite it. Instead, go through it once and put a date and a cause on every line you can. The lines where you cannot are your answer. Some are load-bearing and undocumented, and the rest are the ones to delete first. That exercise takes an hour, and it is often the most informative hour anyone has spent on the charter.

{{< /takeaway >}}
