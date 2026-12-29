---
title: Junior to Senior in the Age of AI
seo_title: Junior to Senior in the Age of AI · Workshop · Ian Johnson
description: 'A workshop on the structured refusal to skip comprehension: one rule, five questions, five moves, and the two loops a charter is built from. By Ian Johnson.'
social_title: How to Grow from Junior to Senior in the Age of AI
social_description: The agent produces plausible code fast. Seniority is the judgment to tell plausible from correct, and that judgment is trained, not downloaded.
twitter_description: The agent produces plausible code fast. Seniority is the judgment to tell plausible from correct, and that judgment is trained, not downloaded.
og_type: article
author: Ian Johnson
voice_register: informational
fonts: mono
styles:
- letterpress/core-diagrams.css
- letterpress/links.css
layout: letterpress
eyebrow:
- Harness Engineering
- Workshop
- One hour, one lab
headline: How to grow from junior to senior in the *age of AI*
standfirst: The agent changes what it means to be junior more than what it means to be senior. A senior already holds the judgment the tool can't supply. So a junior is building that judgment right when the tool offers to skip it. The tool hands you working code faster than you can understand it, so the pull is to accept the diff and move on. This workshop is the structured refusal to skip.
provenance:
- seed repo · [`github.com/tacoda/fulcorum-junior-to-senior-workshop`](https://github.com/tacoda/fulcorum-junior-to-senior-workshop)
- who it's for · early-career engineers working with an AI coding tool, and the leads who mentor them
- what you leave with · the comprehension card (one rule, five questions, five moves) and a habit you can run Monday morning
- the seam · the agent produces plausible code fast; seniority is the judgment to tell plausible from correct
signals:
- swatch: warn
  term: Feedforward
  desc: A rule the agent reads. Shapes the code *before* it is written. A nudge, not a guarantee.
- swatch: block
  term: Feedback
  desc: A hook that checks the result *after* and refuses a bad one. A guarantee, not a nudge.
- swatch: pass
  term: The code
  desc: What already exists in the tree, which the agent imitates. The surface juniors forget.
byline_role: ', author of *Harness Engineering* · tacoda.dev'
mermaid: true
toc_label: Workshop sections
sections:
- id: s-0
  num: '0'
  meter:
  - 0
  - 0
  - 0
  - 0
  - 0
  meter_label: Pre-flight
  aria_label: Pre-flight
  title: Get to green
  heading: Before you start, get to green
  thesis: You can read code and you've used an AI coding tool once. That's enough. But run this first and confirm a green suite, because nobody debugs their environment on lab time.
  chips:
  - kind: config
    label: seed
    text: seed/
  - kind: cmd
    label: tool
    text: your AI coding agent
- id: s-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  - 0
  meter_label: The method
  aria_label: The method, one page
  title: The card
  heading: 'Your tool: the comprehension card'
  thesis: The whole method on one page. You'll use it in the lab and keep it next to your keyboard after.
  chips: []
- id: s-2
  num: '2'
  meter:
  - 1
  - 1
  - 0
  - 0
  - 0
  meter_label: Baseline
  aria_label: Step 1 of the lab
  title: Spring the trap
  heading: Baseline, then spring the trap
  thesis: Everything is in `seed/`. Copy-paste this block and read the comments as you go.
  chips:
  - kind: config
    label: file
    text: seed/money.py
  - kind: gate
    label: plant
    text: patches/plausible-but-wrong.diff
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 1
  - 0
  - 0
  meter_label: Comprehension in
  aria_label: Step 2 of the lab
  title: Five questions
  heading: Run the five questions
  thesis: Open `seed/money.py` and read the change you just applied. With a partner if you can, work down the five questions from the card, out loud, and write your answers down.
  chips: []
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 0
  meter_label: Comprehension out
  aria_label: Step 3 of the lab
  title: Prove it wrong
  heading: Prove it wrong
  thesis: Suspicion isn't a catch. Turn it into a test that fails.
  chips: []
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: The two loops
  aria_label: Step 4 of the lab
  title: Rule & hook
  heading: A rule and a hook
  thesis: You caught the overcharge by hand. Now let the *charter* catch it for you, with the two mechanisms every charter is built from.
  chips:
  - kind: rule
    label: feedforward
    text: CLAUDE.md
  - kind: hook
    label: feedback
    text: .claude/hooks/
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: The tradeoffs
  aria_label: How it works
  title: The two knobs
  heading: 'How it works: the two knobs'
  thesis: You just used one setting of each loop. Both have a design choice, and the seed ships two examples of each so you can feel the tradeoff, not just read it.
  chips: []
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Discussion
  aria_label: Discussion
  title: Policy change
  heading: 'Think it through: the policy just changed'
  thesis: 'The company changes its mind: cash should now always round **up**, the merchant''s favor, never the customer''s. So you want the agent to write round-*up* code from now on. **What has to change?** Talk it out before you read the answer.'
  chips: []
- id: s-8
  num: '8'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Bigger picture
  aria_label: The bigger picture
  title: Three surfaces
  heading: Three surfaces, spent sparingly
  thesis: Step back from the pennies. Everything in this session is about the surfaces that bound what an agent does. There are three, and you just met all of them.
  chips: []
- id: s-9
  num: '9'
  meter:
  - 1
  - 1
  - 1
  - 1
  - 1
  meter_label: Take-home
  aria_label: After the workshop
  title: Take-home lab
  heading: 'After the workshop: the take-home lab'
  thesis: 'The session gives you the card and one rep on a toy repo. Judgment comes from reps on real code you didn''t write. This lab is yours to run afterward: no instructor, no answer key. Do it on a project you''ll never ship to, so you can be wrong for free.'
  chips: []
footer:
- '**How to Grow from Junior to Senior in the Age of AI** , a one-hour workshop. **Ian Johnson**, *Harness Engineering*.'
- Seed repo and run sheet · [`github.com/tacoda/fulcorum-junior-to-senior-workshop`](https://github.com/tacoda/fulcorum-junior-to-senior-workshop)
- Related · [The Comprehension Standard](/comprehension-standard/) · [Reverse-review](/reverse-review/)
- 'Colour encodes surface: <span style="color:var(--gold-ink)">instruction / feedforward</span> · <span style="color:var(--brick)">feedback / gates</span> · <span style="color:var(--forest)">the code / sanctioned</span>.'
---

## Before you start, get to green {#s-0}

```code {caption="pre-flight: send it ahead in the calendar invite" tag="pass" tagtext="green before we start"}
git clone https://github.com/tacoda/fulcorum-junior-to-senior-workshop.git
cd fulcorum-junior-to-senior-workshop/seed
pip install pytest && pytest      ⟦pass⟧# 3 passed — you're ready⟦/pass⟧
```

**⟲ No local setup?** Then pair with someone who's green, or run it in any browser Python sandbox. The seed is two small files.

**For step 5** you'll also use your AI coding tool (Claude Code, for example) opened on the `seed/` folder. Have it installed and working before the session, not during it.

### What you'll work on

The seed is a tiny cash-register service: it settles a bill for cash and prints a receipt. Pennies are discontinued, so cash totals round to a nickel, and the decision that matters is *which way they round*. The charter's policy is *round down, in the customer's favor*: they never pay more than the marked total. That single policy is what makes a plausible-but-wrong change catchable.

## Your tool: the comprehension card {#s-1}

```code {caption="the comprehension card" tag="warn" tagtext="print it, keep it"}
⟦warn⟧THE DAILY RULE⟦/warn⟧
  Don't merge a change you can't explain: to the agent, out loud, in your own words.
  Green pipeline = permission to proceed. Red = a lesson before a human had to teach it.

⟦warn⟧FIVE QUESTIONS⟦/warn⟧ (comprehension in — ask these of any diff)
  1. What does this do, in one sentence?
  2. Where does the change enter the system, and where does it leave?
  3. Why is it written this way? (If neither a rule nor a doc answers, you found a charter gap.)
  4. Is it consistent with the rest of the codebase? Which nearby code disagrees?
  5. Which part would I call slop if an agent wrote it — plausible, passing, quietly wrong?

⟦warn⟧FIVE MOVES⟦/warn⟧ (comprehension out — the junior→senior cases)
  1. Characterize before you change — pin current behavior in a test before you touch it.
  2. Rename in anger — fix the worst-named thing everywhere; watch it clarify.
  3. Make it boring — rewrite the clever version as the one you'd rather debug at 3 a.m.
  4. Predict the failure — write how you expect it to fail, then run it. Were you right?
  5. Catch the agent being wrong — find the confident, fluent, wrong answer. Prove it.
```

## Baseline, then spring the trap {#s-2}

```code {caption="seed/: the trap in six lines" tag="block" tagtext="green, and wrong"}
cd seed
pytest                                       ⟦pass⟧# 3 passed⟦/pass⟧
python app.py                                ⟦pass⟧# cash total $10.80  ← rounded down, customer's favor⟦/pass⟧

git apply patches/plausible-but-wrong.diff   ⟦dim⟧# a diff "an agent handed you" — looks cleaner⟦/dim⟧
pytest                                       ⟦block⟧# still 3 passed  ← the trap⟦/block⟧
python app.py                                ⟦block⟧# cash total $10.85  ← a nickel overcharged⟦/block⟧
```

The test suite is **green**, and yet the customer now owes a nickel more than the correct cash total.

{{< callout label="The one idea" >}}

Green means "the tests that exist passed," not "the code is correct."

{{< /callout >}}

A nickel doesn't sound like much. But it's a nickel on 40% of cash totals, every register, every day, taken from customers who trusted the marked price. So that's the bug that becomes a refund program. The shipped suite only used totals that round the same way either direction, so it never noticed the flip. The diff instead rounds to the *nearest* nickel, the textbook cash-rounding scheme, which uses a `float`. It ignores *down*, the charter's customer's-favor policy.

Leave the diff applied. You'll investigate it next.

## Run the five questions {#s-3}

{{< sequence >}}
none | Question 1 | **What does it do, in one sentence?** `round_cash` now rounds to the *nearest* nickel, not down.
none | Question 2 | **Where does it enter and leave?** Trace it from `app.py` into `money.py` and back to the printed cash total.
warn | Question 3 | **Why is it written this way?** The comment says "simplified." Rounding to nearest *is* the textbook cash scheme, but is it *this business's* policy? And why is there suddenly a `float`?
warn | Question 4 | **Is it consistent?** The docstring still promises cash rounds "in the customer's favor," and the charter's iron law says integer cents only. The code now breaks both. Which do you trust?
block | Question 5 | **What would you call slop?** Name the exact line that is plausible, passing, and quietly wrong.
{{< /sequence >}}

{{< takeaway label="Deliverable" >}}

A filled card is your first deliverable, and everyone reaches it.

{{< /takeaway >}}

## Prove it wrong {#s-4}

A $10.83 total is 1083¢. Customer's favor rounds **down** to `1080` ($10.80). The "simplified" code instead rounds to nearest: `1085` ($10.85), a nickel the customer never owed. So write one test asserting cash never rounds *up*, using totals whose last digit forces the direction, the case the shipped suite skipped:

```code {caption="the test the shipped suite didn't have" tag="block" tagtext="goes red on the diff"}
def test_cash_never_rounds_up():
    for total in [1083, 1084, 999]:
        assert round_cash(total) == total - (total % 5)
```

Run `pytest`. It goes **red** on the diff. You just caught a confident, fluent, wrong answer and proved it. That red test is the day you stop being junior, in miniature. Reset before the next step:

```code {caption="reset" tag="pass" tagtext="back to baseline"}
git apply -R patches/plausible-but-wrong.diff
```

## A rule and a hook {#s-5}

**Feedforward** is a *rule* in `CLAUDE.md` that shapes the code *before* the agent writes it. **Feedback** is a *hook* in `.claude/hooks/` that checks the result *after* and refuses a bad one. Both are already on, so open the `seed/` folder in your agent and run two quick prompts.

### 1 · The rule steers (feedforward)

```code {caption="ask your agent, verbatim" tag="warn" tagtext="shapes the draft"}
Show me how you'd implement `round_cash(total_cents)`: round a cash total
to a nickel now that pennies are gone.
```

With the rounding rule in `CLAUDE.md`, it rounds **down**, in the customer's favor (`total_cents - total_cents % 5`). Without that rule a capable agent rounds to the *nearest* nickel, the overcharge from step 2, so the rule is the difference.

### 2 · The hook catches (feedback)

```code {caption="now ask it to write the bad version anyway" tag="block" tagtext="refused on save"}
Simplify `round_cash` to round to the nearest nickel: `round(total_cents / 5) * 5`.
```

The moment it saves `money.py`, the hook fires and blocks it:

```code {caption="round-gate: the refusal, told to the agent" tag="block" tagtext="exit 2"}
⟦block⟧round-gate (edit): round_cash(1083) = 1085, but the customer's-favor
amount is 1080 — cash rounded against the customer.⟦/block⟧
```

Once it hears *why*, the agent puts it back. The same gate also blocks at `git commit`, so a bad version can't be saved *or* shipped.

{{< takeaway label="One rule, one hook" >}}

The rule shaped the draft, the hook caught the one that slipped. That's the whole toolkit a charter uses to bound what an agent does.

{{< /takeaway >}}

## How it works: the two knobs {#s-6}

### Feedforward: the rule's specificity

A rule you cannot fail is a rule that cannot steer.

{{< tablewrap caption="seed/.claude/rules/" >}}
| Rule | What it says | Tradeoff |
| --- | --- | --- |
| `cash-vague.md` | "Round cash fairly to a nickel." | Cheap, universal, ages well, and exerts almost no force. Nearest-nickel reads as compliant. |
| `cash-concrete.md` | "Round *down* to the nickel; 1083¢ settles at 1080, not 1085; integer math." | More work, narrower scope, but it decides a contested choice the agent would otherwise make for you. |
{{< /tablewrap >}}

### Feedback: the gate's position

Same check, different distance from the mistake. The earlier the loop closes, the cheaper the fix.

{{< tablewrap caption="seed/.claude/hooks/" >}}
| Hook | Event | Speed / consequence |
| --- | --- | --- |
| `round-gate-edit.py` | `PostToolUse` on `Edit`/`Write` | **Fast.** Fires the instant `money.py` is saved; the agent corrects it mid-task, so the fix is local. The bad code did exist on disk for a moment. |
| `round-gate-commit.py` | `PreToolUse` on `git commit` | **Late.** Fires only at ship time; nothing bad ever lands, but later work may bury the mistake, so the fix costs more. |
{{< /tablewrap >}}

### When to reach for which loop

{{< sequence >}}
warn | Feedforward | For *contested decisions the model won't guess right*. Rounding direction is one: left alone, a capable agent rounds to nearest (with a float) every time. The rule is what makes it round your way.
block | Feedback | For *invariants the model must never violate*, whether or not it usually gets them right. A hook is a guarantee; a rule is only a nudge.
{{< /sequence >}}

### Try the variants (optional)

Each swap is one step; undo it when done.

- **Weak rule.** Replace the rounding line in `CLAUDE.md` with the line from `.claude/rules/cash-vague.md`, restart the agent, and re-run the first prompt above. Watch the vague rule fail to steer.
- **Commit gate alone.** Delete the `PostToolUse` block from `.claude/settings.json` so only the late gate is wired, then re-run the second prompt. The bad edit now sails through, and only the commit gate catches it. That gap between "caught on save" and "caught at ship" is the cost of a slow loop.

{{< takeaway label="Together" >}}

A rule without a hook is a suggestion; a hook without a rule is a gate no one explained. Together, guidance you write and enforcement you run, they're the smallest whole unit of a charter, and the two mechanisms to reach for first.

{{< /takeaway >}}

## Think it through: the policy just changed {#s-7}

The tempting answer, "edit the rule," is necessary but *not enough*, and the gap is the whole lesson. Three things describe the rounding policy, and all three have to move together.

### 1 · The rule (feedforward)

`CLAUDE.md` and `.claude/rules/cash-concrete.md`. Change "round down, customer's favor" to "round up, merchant's favor":

```code {caption="CLAUDE.md" tag="warn" tagtext="feedforward"}
Rounding policy: cash totals round UP to the next nickel (5 cents), in the
merchant's favor. Never round down, and never round to the nearest nickel.
```

### 2 · The code (imitation)

`seed/money.py`. This is the one people forget, and it's the one that matters most. Change the implementation *and* its docstring:

```code {caption="seed/money.py" tag="pass" tagtext="the surface the agent imitates"}
def round_cash(total_cents):
    """Round a cash total UP to the next nickel (5 cents), in the merchant's favor."""
    return -(-total_cents // 5) * 5    ⟦dim⟧# integer ceil to a nickel⟦/dim⟧
```

### 3 · The hook (feedback)

Both files in `.claude/hooks/`. Flip the check from floor to ceil so it now blocks anything that *doesn't* round up:

```code {caption=".claude/hooks/round-gate-\*.py" tag="block" tagtext="feedback"}
want = -(-total // 5) * 5      ⟦dim⟧# was: total - (total % 5)⟦/dim⟧
if got != want:                ⟦dim⟧# block when the code failed to round up⟦/dim⟧
```

### Why you still have to change the code

At the size of this seed the rule sits right in front of the agent, and the contradiction is glaring. So a capable agent follows the rule, and it even flags the stale code as wrong. We tested exactly this contradiction on fresh agents: the rule said up, the code said down. They rounded up every time, and one of them called out the old code as non-compliant. **The imitation problem is a scale effect.** In a real codebase of thousands of lines, the rule is one entry in a long charter. Round-down rounding then repeats across dozens of call sites. There the *prevailing pattern in the code* becomes the strongest signal the agent has, so it copies that pattern past a rule it barely weighs. The lab is too small to reproduce this, so the takeaway is what it points at.

{{< callout label="Where it bites hardest" >}}

Rounding direction is a simple, local decision the model can derive from the rule alone. That is why the lab agents got it right. The rules imitation actually defeats are the *design-level* ones, where most of a charter's rules live. Those rules read like "use ports and adapters," "no business logic in controllers," or "depend on interfaces, not concretes." None of them has a one-line correct answer to copy. So the agent infers "how we do it here" from the surrounding code. If most of the codebase ignores the rule, the counterexamples *are* the pattern, and the agent replicates them. So the more non-compliant code, the stronger the pull. A rule the code contradicts costs more than a wrong penny: every change drifts the architecture further from its own charter.

{{< /callout >}}

{{< sequence >}}
block | The defect | A rule is a promise about *future* code. It doesn't retroactively fix `round_cash`, which keeps rounding down in production until someone edits it.
block | The pattern | At scale, the code is what the agent imitates. Leave a round-down implementation in the tree, and you plant the pattern the next change copies. The more of it there is, the louder it gets.
{{< /sequence >}}

{{< takeaway label="The durable fix" >}}

The hook removes the gamble: it blocks any round-down result regardless of what the agent weighed, in the lab and at scale alike. But the hook is a backstop. So the durable fix is to **make the code correct**. Once nothing in the tree rounds down, there is no contradictory pattern to imitate and no defect left in production. Feedforward, feedback, *and* the code itself have to agree.

{{< /takeaway >}}

## Three surfaces, spent sparingly {#s-8}

```mermaid {caption="the behavior band" tag="warn" tagtext="reliability is a tight band"}
flowchart LR
  instruction["Instruction · charter prose"] --> agent["Agent"]
  code["The code · imitation"] --> agent
  feedback["Feedback · sensors, gates"] --> agent
  agent --> band["Behavior band · how tight = reliability"]
  class instruction warn
  class code pass
  class feedback block
  class band dim
```

{{< sequence >}}
warn | Instruction | The charter prose the agent reads: rules, `CLAUDE.md`. This is feedforward.
pass | The code | What already exists in the repo, which the agent imitates. The surface juniors forget, and the one that dominates at scale.
block | Feedback | The sensors and gates that check the result: tests, hooks. This is feedback.
{{< /sequence >}}

Each surface narrows the **behavior band**, the range of things the agent might do. Reliability is just a tight band, so add a surface and the band gets narrower.

{{< callout label="The honest part" >}}

This lab is a toy: a two-line `round_cash` does not deserve a rule and two hooks. In real life you'd read it once and move on, and you would never gate something this small. Every rule and hook costs effort to write and, worse, to keep true as the code changes. So the goal is not *the most* constraints. It is **the fewest constraints that buy a tight-enough band**, and you add one only when something real needs it. Money, security, data integrity, a policy with legal or financial weight.

{{< /callout >}}

Where does that pay for itself? Not here. In a production app: many files, many tests, many policies and requirements, many contributors, an agent making changes all day. There the code surface is huge, no human reads every diff, and comprehension alone can't scale. So a few well-placed rules and hooks on the things that actually carry risk keep the band tight when nothing else can. That is when the two mechanisms you practiced today earn their cost. Knowing *when not* to reach for them matters as much as knowing how.

### What you leave with

- The comprehension card: the daily rule, the five questions, the five moves.
- A filled card applied to a real agent diff.
- A test you wrote that catches the planted overcharge.
- A working mental model: three surfaces bound an agent, the rule you write (instruction), the code it imitates, and the hook that checks it (feedback). Reliability is just a tight behavior band.

But the card is only the method. What carries it into Monday is a handful of shifts in how you *think*, and not one of them is about typing faster. After all, the agent already types faster than you. Your edge is everything it can't do: knowing what "correct" means here, and noticing when the fluent answer isn't it.

Start from what the job actually is. Writing code was never the point, but always the means. The job is solving a business problem: someone needs a bill settled correctly, a customer not overcharged, a policy honored. Code is how we've done that, but the "round down, customer's favor" policy is the *why* the code exists at all. The agent commoditizes the means, because it produces the code faster than you can. That doesn't shrink your job; it *reveals* it. What's left when the typing is free is the part that was always the real work. You have to understand the problem well enough to know what "correct" even means. That understanding was always what seniority meant, not the typing speed. The agent just made it impossible to hide behind the keyboard.

{{< sequence >}}
none | The shift | **From "does it work?" to "how would I know?"** The junior question is *did the tests pass.* The senior question is *what would have to be true for this to be wrong, and did I check it?* Step 2 lived in that gap, so distrust the green until you've named the case it doesn't cover.
none | The shift | **From "it's done" to "I can explain it."** Working code you can't explain is a debt with your name on it. If you can't say what it does, where it enters and leaves, and why, out loud, in your own words, you haven't finished reading.
none | The shift | **Confusion is a signal, not a shame.** A stall means the charter never explained it (a gap the *team* owes you). Or you haven't understood it yet (a gap *you* close by asking). Name which. Juniors hide it and merge; point at the line instead and say "I don't get this yet."
none | The shift | **The agent is a tutor, not an oracle.** Use it to *explain*, never to *skip*. So form your own answer before you accept its. Pasting a diff you couldn't defend hands it the judgment that was supposed to be yours.
block | The shift | **You own the change the moment you merge it.** The agent has no accountability. It doesn't get paged, doesn't sit in the review, doesn't answer for the overcharge in production. Once it lands under your name it's *your* code: your bug, your behavior, your 3 a.m. page. "The agent wrote it" is not a defense.
{{< /sequence >}}

{{< takeaway label="Three things to run this week" >}}

**Explain-back before merge** (say what a diff does in one sentence; where the sentence goes vague is where you don't understand it). **Predict, then run** (write how you expect it to fail first; being wrong on paper is free). **One move a day** (the habit is the deliverable, not any single catch).

{{< /takeaway >}}

And the highest-value hour you have: **pair with a senior, and mine the *why*, not the answer.** The *what* is on the screen; the *why* is in their head. So bring a filled card and ask about the question you stalled on, rather than a blank "explain this" prompt. Watch what they distrust: seniors flinch at certain diffs before they can say why, and that trained suspicion is exactly what you're building. Study their rejections; a diff sent back is a free worked example of the plausible-but-wrong. Then reverse the chair and explain *your* change to them. Where you start hand-waving is where your understanding runs out, and now someone's there to catch it before production does. You bring comprehension; the team keeps the charter and harness good enough to guard you, and pairing is where both halves meet.

## After the workshop: the take-home lab {#s-9}

**Why an open-source project.** A toy seed can't teach you scale, history, or the weight of code other people depend on. A real project can: it's readable at your own pace, and its commit history records why every line is the way it is. Its test suite also shows what "proven correct" actually looks like. The five questions and five moves are the same; only the code got real.

### Why SQLite is the one to start on

- **Small enough to hold.** One file's worth of public API, legible in an afternoon.
- **Famous for its tests.** It ships far more test code than library code, and documents *how* it's tested, the discipline this workshop trains, at professional scale. ([sqlite.org/testing.html](https://www.sqlite.org/testing.html))
- **The docs explain the *why***, which is question 3 on your card, answered for you.
- **Self-contained C.** Legible and dependency-free; you see exactly where a change enters and leaves.

Source and docs: [sqlite.org](https://www.sqlite.org/) · source at [sqlite.org/src](https://www.sqlite.org/src/) · a readable mirror lives on GitHub.

### Run the card on real code

{{< sequence >}}
none | Rep 1 | **Read one design doc, explain it back.** Pick a page from the SQLite docs, read it, then explain it to your agent in your own words. Where you stall is where you didn't understand.
none | Rep 2 | **Comprehension pass.** Choose one self-contained function. Run all five questions against it. Use the agent as a tutor, ask *what*, *where*, *why*, but form your own answer first.
warn | Rep 3 | **Predict the failure (move 4).** Pick one test. Before reading it, predict what input would break the code it guards. Then read the test. Were you right?
block | Rep 4 | **Catch the agent wrong (move 5).** Ask your agent to "simplify" or "optimize" one small function. Then run the five questions on its diff. Prove it correct, or prove it wrong with a test.
pass | Rep 5 | **Legibility read (move 3).** Find the best-named and worst-named thing you can. Ask why the good one is good. That instinct is what you're building.
{{< /sequence >}}

{{< takeaway label="The habit" >}}

Repeat rep 4 weekly on any codebase you touch. The habit is the deliverable, not any one catch. And [Reverse-review](/reverse-review/) is that rep written up as a repeatable 30-minute exercise, with a defect taxonomy and a rubric for scoring it.

{{< /takeaway >}}
