---
title: The Narrow Door
seo_title: The Narrow Door · Harness Engineering · Ian Johnson
description: 'Tool permissions, and why the list is long because the toolchain is. The two failure modes, the rule syntax that bites, and the move that collapses an allowlist to one screen: make as the only door, Docker as the floor. Rejecting php artisan test and accepting make test, end to end, including the holes make leaves open. By Ian Johnson.'
social_title: The Narrow Door
social_description: A permission list is a toolchain decision wearing a config file. Shorten the toolchain and the list shortens itself.
twitter_description: Too loose is a blast radius. Too tight gets switched off. One door in, and a container underneath.
og_type: article
author: Ian Johnson
voice_register: argument
voice_english: ste
fonts: mono
styles:
- letterpress/core-parts.css
- letterpress/parts-links.css
- letterpress/parts-extra-narrow.css
layout: letterpress
eyebrow:
- Harness Engineering
- Tool Permissions
- design standard
headline: Permissions are the mechanism. *Intent* is what you meant to model.
standfirst: 'A permission rule answers one question: may this string run? The question you actually have is a different one: is this work permitted? Every allowlist is a lossy translation between the two, and the loss is where the accidental grants live. Wrap the work in named tasks and the two questions become one question, because a task is a unit of intent somebody decided on. The list stops approximating what you meant and starts enumerating it.'
provenance:
- the argument · a permission rule models a command string. You meant to model a piece of work
- the collapse · a `make` target *is* the unit of intent. Point the list at targets and the two become one thing
- the stack · Docker holds the toolchain, `make` is the only way in, and the allowlist names `make`
- substitutions · `make` = your task runner, `just` or `npm run` if you prefer · `docker compose` = your isolation
- 'the worked charter · one production Laravel and React portal of mine: 40 rules, a locked toolchain rule, four hook events, 78 `make` targets. Its allowlist is quoted verbatim, and audited'
- the syntax · Claude Code's, checked against the current permissions reference. The posture applies to any harness that gates tool calls
- what is honest · that charter is one of the better ones I have, and {{< xref "#s-3" >}}section 3{{< /xref >}} finds seven accidental grants in twenty-four lines of it. {{< xref "#s-12" >}}Section 12.3{{< /xref >}} is what I have not fixed
- reads alongside · [Five Guardrails](/guardrails/) (rung 1 is this page's example, in one screen) · [The Capability Ladder](/capability-ladder/) · [Constraint Engineering](/constraint-engineering/) · [Prompt Injection](/prompt-injection/)
- license · CC BY 4.0. Take the posture, not the vocabulary
signals:
- swatch: block
  term: Deny
  desc: The harness evaluates deny first, from any settings scope, and it cannot carry an exception. It returns the refusal to the agent as the result of its call.
- swatch: warn
  term: Ask
  desc: A prompt, every time, even when a narrower allow rule matches. The middle setting, and the one that decides whether the posture survives the week.
- swatch: pass
  term: Allow
  desc: The work that runs without interrupting anyone. The sanctioned path, and the shorter it is the more of it you can read.
- swatch: dim
  term: Floor
  desc: 'What holds when the list is wrong: the container, the sandbox, the credential that is not on the machine.'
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
  meter_label: Two failure modes
  aria_label: Two failure modes
  title: Two failure modes
  heading: Too loose is a blast radius. Too tight is a bypass flag by Thursday
  thesis: Both ends of the dial fail, and they fail asymmetrically. A loose list fails once, loudly, on the day an ambiguous prompt meets a general tool. A tight list fails quietly and continuously, by generating so many prompts that somebody turns the whole thing off. The second failure is the common one, it does not look like a security event, and the team reads it as productivity.
  chips:
  - kind: gate
    label: too loose
    text: one bad afternoon
  - kind: rule
    label: too tight
    text: prompt fatigue, then bypass
  - kind: make
    label: the fix
    text: fewer things to permit
  part_before: I · the dial
- id: s-1
  num: '1'
  meter:
  - 1
  - 0
  - 0
  - 0
  meter_label: What a rule is
  aria_label: What a rule is
  title: What a rule is
  heading: Three lists, one order, and a deny that cannot carry an exception
  thesis: A permission rule is `Tool` or `Tool(specifier)`. The harness keeps three lists, evaluates them in a fixed order, and lets the first match decide. Specificity does not enter into it. Almost every confused permission setup I have read comes from a person expecting the narrow rule to win.
  chips:
  - kind: gate
    label: deny
    text: first
  - kind: rule
    label: ask
    text: second
  - kind: make
    label: allow
    text: last
- id: s-2
  num: '2'
  meter:
  - 1
  - 0
  - 0
  - 0
  meter_label: Where rules bite
  aria_label: Where rules bite
  title: Where rules bite
  heading: Six places the syntax does something other than what you meant
  thesis: The rule language is small and it is not intuitive. Wildcard position changes the blast radius. A missing space changes which programs match. And of the wrappers, the harness strips some and leaves others to run arbitrary commands. Every one of these has cost somebody a wider grant than they thought they were writing, including me.
  chips:
  - kind: gate
    label: position
    text: of the star
  - kind: rule
    label: spaces
    text: are part of the rule
  - kind: hook
    label: runners
    text: are not stripped
- id: s-3
  num: '3'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: The gap, in one real file
  aria_label: The gap, in one real file
  title: The gap, in one real file
  heading: Twenty-four entries, seven of which grant more than the person writing them meant
  thesis: Below is the allow list from a production charter of mine, verbatim. It is one of the better charters I have. It holds forty rules, a locked rule that says drive everything through `make`, hooks on four events, and seventy-eight targets. The rule layer models the intent correctly. The permission layer does not, and it cannot, because I wrote it in a language that has no word for intent.
  chips:
  - kind: rule
    label: intent
    text: what you meant to permit
  - kind: config
    label: pattern
    text: what the rule matches
  - kind: gate
    label: gap
    text: everything in between
  part_before: II · the collapse
- id: s-4
  num: '4'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: The target is the intent
  aria_label: The target is the intent
  title: The target is the intent
  heading: Restrict the permissions to the allowable set of intents, and give every intent a name
  thesis: This is the whole move. A `make` target is a unit of intent. It is a name a person chose, for work the project has decided it does, in a file that gets reviewed. Point the permission list at targets and it stops being an approximation of what you meant. It becomes an enumeration of it, and the surface area falls out of that rather than being the goal.
  chips:
  - kind: make
    label: one target
    text: one intent
  - kind: rule
    label: ARGS=
    text: the variation, not a wider grant
  - kind: config
    label: one entry
    text: pointing at the set
- id: s-5
  num: '5'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: Docker is the floor
  aria_label: Docker is the floor
  title: Docker is the floor
  heading: The allowlist decides what may run. The container decides what it can touch
  thesis: 'Two gates, deliberately, because a single line of defense is a single point of failure. The permission rule is a check the harness performs on a string. The container is the operating system refusing. They fail differently, which is the only reason to have both. Together they produce the property the whole stack is for: the wrong command is not merely refused, it could not have worked.'
  chips:
  - kind: gate
    label: gate one
    text: may this run
  - kind: hook
    label: gate two
    text: what can it reach
  - kind: make
    label: result
    text: no host toolchain to reach for
- id: s-6
  num: '6'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: One refusal, end to end
  aria_label: One refusal, end to end
  title: One refusal, end to end
  heading: '`php artisan test` is refused, `make test` is not, and the agent works it out unaided'
  thesis: One command, three artifacts, six steps. The refusal is the least interesting part of the sequence. It is readable, the sanctioned path is discoverable, and the agent recovers inside the same turn without interrupting a human. A guardrail that costs nobody an interruption is a guardrail that is still there next month.
  chips:
  - kind: gate
    label: denied
    text: php artisan test
  - kind: make
    label: permitted
    text: make test
  - kind: rule
    label: explained
    text: in always-on prose
- id: s-7
  num: '7'
  meter:
  - 1
  - 1
  - 0
  - 0
  meter_label: What you delete
  aria_label: What you delete
  title: What you delete
  heading: Thirteen of those twenty-four entries should not be in the file
  thesis: 'Five were free all along, seven were standing in for an intent nobody had named, and one could rewrite the file itself. What remains falls into three groups: the entries a target replaces, the entries that were never doing anything, and the entries that stay. Those stay because they were never going through `make` in the first place. Only the third group needs judgment.'
  chips:
  - kind: make
    label: replaced
    text: by a target
  - kind: config
    label: dead
    text: already free
  - kind: rule
    label: kept
    text: and narrowed
- id: s-8
  num: '8'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: The holes make leaves
  aria_label: The holes make leaves
  title: The holes make leaves
  heading: A door is only as narrow as the file behind it, and the agent can edit that file
  thesis: '`Bash(make *)` is a runner grant. It differs from `Bash(docker compose exec *)` in one way that matters. What it runs is enumerated in a reviewed file rather than supplied per call. That difference collapses when the file stops being reviewed. It also collapses when the flags that redirect `make` at another file stay open, or the agent can write the file itself.'
  chips:
  - kind: gate
    label: -f and -C
    text: another makefile
  - kind: hook
    label: ARGS=
    text: a shell string
  - kind: rule
    label: Edit(Makefile)
    text: the door writes itself
  - kind: cmd
    label: make shell
    text: a target that means anything
  part_before: III · the residue
- id: s-9
  num: '9'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: What deny is not
  aria_label: What deny is not
  title: What deny is not
  heading: A deny list stops an accident and teaches a habit. It does not stop an adversary
  thesis: The harness enforces permission rules against a command string it can parse. That is enough to stop a confused agent, which is the failure mode you actually have. It is not enough to stop content that is trying to get out. A team that believes otherwise has bought one layer and stopped building.
  chips:
  - kind: rule
    label: accident
    text: what deny is for
  - kind: gate
    label: adversary
    text: what the sandbox is for
  - kind: config
    label: absence
    text: what the missing credential is for
- id: s-10
  num: '10'
  meter:
  - 1
  - 1
  - 1
  - 0
  meter_label: When a list cannot say it
  aria_label: When a list cannot say it
  title: When a list cannot say it
  heading: Some rules are not patterns, and a hook is where they go
  thesis: A permission list matches strings. Plenty of real rules are conditional on something a string does not carry. They ask which branch you are on, what the argument resolves to, whether the target is inside the high-risk module, whether a human is watching. Those compile into a hook, which is code the model cannot reach and cannot talk out of it.
  chips:
  - kind: hook
    label: PreToolUse
    text: runs before the prompt
  - kind: gate
    label: exit 2
    text: blocks before rules
  - kind: rule
    label: deny still wins
    text: over an allowing hook
- id: s-11
  num: '11'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: Sizing and auditing
  aria_label: Sizing and auditing
  title: Sizing and auditing
  heading: Five passes over a list you already have, and a rule about where entries live
  thesis: You do not need to design a permission list. You need to audit the one that accumulated. Four passes, in this order, remove most of it, and each pass is mechanical enough to hand to somebody who did not write the file.
  chips:
  - kind: config
    label: one screen
    text: the target size
  - kind: rule
    label: one reason
    text: per entry, sayable out loud
  part_before: IV · the practice
- id: s-12
  num: '12'
  meter:
  - 1
  - 1
  - 1
  - 1
  meter_label: The artifact
  aria_label: The artifact
  title: The artifact
  heading: The pair of files, fifteen rules, and where a live charter fails them
  thesis: 'Copy the pair, delete what your project does not have, and add a target rather than an entry the first time something is refused. The checklist below is checkable by reading two files. That is the property I care about most: an intent catalog, and the entry that points at it.'
  chips: []
footer:
- '**The Narrow Door**, a design standard for tool permissions. CC BY 4.0. **Ian Johnson**, *Harness Engineering*.'
- Drawn from a Laravel and TypeScript charter of mine, and from the Makefiles of two projects where `make` is the whole operator surface.
- Reads alongside · [Five Guardrails](/guardrails/) (the same example in one screen, then four rungs above it) · [The Capability Ladder](/capability-ladder/) (grants, per rung) · [Keeping Capabilities Honest](/keeping-capabilities-honest/) (what a grant costs) · [Constraint Engineering](/constraint-engineering/) (where a constraint belongs) · [Prompt Injection](/prompt-injection/) (why egress is the entry that matters)
- 'Color is semantic: <span style="color:var(--brick)">brick blocks</span> · <span style="color:var(--gold-ink)">gold warns</span> · <span style="color:var(--forest)">forest passes</span>.'
---

{{< part kicker="Part I" title="The dial" >}}

Three sections before any of my opinions. First, what goes wrong at each end of the dial. Then, what a permission rule actually is. Finally, the six places the syntax does something other than what the writer expected.

{{< /part >}}

## Too loose is a blast radius. Too tight is a bypass flag by Thursday {#s-0}

*Harness Engineering* tells this the long way in the chapter on bounding tools. A staff engineer wires up a server exposing a `runSql` tool that takes a string and runs it. No allowlist of statement types, no dry run, no confirmation. The task is a schema cleanup, but the planning doc has moved. The agent infers intent from stale schema comments and runs `DROP TABLE` on the wrong table. Somebody restores staging from the previous night's snapshot, and nothing ships that day.

He was not embarrassed about the model. He was embarrassed about the charter. The model did what the tool let it do. The tool let it drop a table because nobody had told it that dropping tables was special. That is the loose end of the dial, and it is the one everybody writes about.

### 0.1 · The other end, which is where teams actually live

Picture the strict charter instead. One broad rule, and a prompt on every tool call. The agent works and every fifteen seconds a dialog interrupts. Over an afternoon the engineer spends as much time answering prompts as the agent spends writing code, and the team blames the agent. The agent did what the charter asked. The charter asked too often.

Then somebody finds the bypass mode, and the strictness converts to zero enforcement in one keystroke. **A list too strict to work inside does not produce caution. It produces a session with no checks at all.** So the failure mode of over-restriction is under-restriction, arriving later and unlogged.

{{< callout label="The mode that has exactly one legitimate home" >}}

The bypass posture belongs in a disposable sandbox where the engineer is training trust with a new agent and intends to throw the work away. In a production-adjacent repository, with secrets, deploy access and migration scripts, it is the charter saying *I have given up on this discipline*. If you cannot get through an afternoon without it, the list is the problem and {{< xref "#s-4" >}}section 4{{< /xref >}} is the repair.

{{< /callout >}}

### 0.2 · The postures, and what each one is for

Modern harnesses ship more than one dial position, and knowing the ends is not enough. These are Claude Code's, and the shape generalizes: one posture per level of human attention.

{{< tablewrap caption="permission modes, by how much attention a human is paying" tag="warn" tagtext="pick the mode, then size the list for it" class="xwide" >}}
| Mode | What it does | The human is | Right when |
| --- | --- | --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧default · manual | prompts on first use of each tool | watching every step | a new repository, a new agent, or work you do not trust yet |
| ⟦row data-signal='pass'⟧⟦class='k'⟧plan | reads and runs read-only commands, edits nothing | waiting for a proposal | you want the approach before anything moves |
| ⟦row data-signal='pass'⟧⟦class='k'⟧acceptEdits | auto-accepts edits and common filesystem commands in the working directories | watching the room | the loop is edit-heavy and the diff is your review surface |
| ⟦row data-signal='warn'⟧⟦class='k'⟧auto | auto-approves with background safety checks against your request | reading outcomes, not calls | the work is routine and the floor underneath is real |
| ⟦row data-signal='block'⟧⟦class='k'⟧dontAsk | auto-*denies* anything not pre-approved. No prompts at all | absent, on purpose | unattended runs. This is the posture the whole page is built for |
| ⟦row data-signal='block'⟧⟦class='k'⟧bypassPermissions | skips prompts | gone, and so are the checks | a throwaway container. Lock it off everywhere else |
{{< /tablewrap >}}

Read the `dontAsk` row twice, because it is the one that changes how you write a list. A posture that denies anything unlisted and never prompts is only usable if the list is complete. Completeness is impossible while the project can be run eleven ways, and straightforward when it can be run one way. That is the whole argument of Part II, arrived at from the strict end rather than the loose one.

{{< takeaway label="The reframe this page runs on" >}}

Stop asking *how permissive should this list be*. Ask *what work do I mean to permit*. The first question has no stable answer and gets renegotiated every week. The second has a finite answer that a person can write down. Once a person writes it down, the list becomes a transcription of it rather than a negotiation.

{{< /takeaway >}}

## Three lists, one order, and a deny that cannot carry an exception {#s-1}

{{< tablewrap caption="the three lists, in evaluation order" tag="block" tagtext="first match wins, and specificity is not consulted" class="xwide" >}}
| List | Effect | The consequence people miss |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧deny | refuses the call | a broad deny cannot hold an exception. `Bash(aws *)` in deny blocks `Bash(aws s3 ls)` in allow |
| ⟦row data-signal='warn'⟧⟦class='k'⟧ask | prompts every time | it beats a narrower allow. A matching ask prompts even when an exact allow also matches |
| ⟦row data-signal='pass'⟧⟦class='k'⟧allow | runs without a prompt | it is a capability grant, so in project settings it waits for the workspace-trust dialog. Deny and ask do not |
{{< /tablewrap >}}

The same order runs across settings scopes. A deny anywhere beats an allow anywhere: user settings, project settings, local settings, command-line flags. Managed settings sit above all of it and cannot be overridden even from the command line. So the deny list is the one place a platform team can write something a project cannot argue with. The allow list is the place a project describes its own work.

### 1.1 · Two ways to say no, and they are not the same tool

A deny rule that names a bare tool removes that tool from the model's context. It does not exist; nothing is refused, because nothing is attempted. A deny rule with a specifier leaves the tool in place and refuses the matching calls when the agent tries them.

{{< tablewrap caption="bare name versus scoped pattern" tag="warn" tagtext="choose by whether you want the agent to learn" class="wide" >}}
| Rule | What happens | Use it when |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧deny `Bash` | the tool is gone from context. The agent cannot want it | the capability has no place in this repository at all |
| ⟦row data-signal='warn'⟧⟦class='k'⟧deny `Bash(php *)` | the tool stays. The call is refused and the refusal comes back as the result | the command is wrong *here* and there is a right one to learn instead |
{{< /tablewrap >}}

The second row is the one that teaches. The harness returns that refusal as the result of the call, so the agent can read it. It sees that the rule denied `php artisan test`, reads what to run instead, and runs that. A capability quietly absent from context produces no learning and no confusion either. Both are fine. Confusing them produces a charter that explains a rule the agent has no way to encounter.

{{< callout label="The line the book keeps drawing" >}}

The harness enforces permission rules, not the model. `CLAUDE.md` shapes what the agent *tries*; the rules decide what *runs*. A bound that lives only in prose is a suggestion. The model is free to misread it, be talked out of it, or forget it thirty tool calls deep. That is why the charter states the intent and the config does the refusing, and why [Five Guardrails](/guardrails/) pairs them in every example.

{{< /callout >}}

### 1.2 · The specifier forms worth knowing

{{< tablewrap caption="one rule shape per surface" tag="pass" tagtext="the shapes differ, and mixing them silently fails" class="xwide" >}}
| Surface | Form | Note |
| --- | --- | --- |
| ⟦class='k'⟧shell | `Bash(make test)` · `Bash(make *)` | matches the whole command text. `*` stands in for any text |
| ⟦class='k'⟧files, read | `Read(./.env)` · `Read(~/.ssh/**)` | gitignore syntax. A read deny also blocks edits and writes to the path |
| ⟦class='k'⟧files, write | `Edit(/src/**)` | use `Edit` for every writing tool. A `Write(...)` path rule is accepted and never consulted |
| ⟦class='k'⟧network | `WebFetch(domain:example.com)` | hostname match. `*.example.com` covers subdomains, not the apex |
| ⟦class='k'⟧servers | `mcp__github` · `mcp__github__get_*` | an allow glob must sit after a literal server prefix |
| ⟦class='k'⟧sub-agents | `Agent(Explore)` | deny to switch one off. See {{< xref "/capability-ladder/#s-10" >}}grants, in the ladder{{< /xref >}} |
| ⟦row data-signal='warn'⟧⟦class='k'⟧parameters | `Agent(model:opus)` · `Bash(run_in_background:true)` | deny and ask only, one parameter per rule, and never the tool's main content field |
{{< /tablewrap >}}

The last row has a reason worth carrying into {{< xref "#s-2" >}}section 2{{< /xref >}}. You cannot write `Bash(command:rm *)`, and the harness ignores it with a warning. A rule matching only the `command` parameter would be defeated by a compound command. So the surface that decides has to be the surface the shell will actually execute.

## Six places the syntax does something other than what you meant {#s-2}

### 2.1 · The star, and everything before it

Everything before the first `*` matches as written, so the words in front of the star are the entire constraint. Put the star after the subcommand, because the subcommand is the word that decides what the program does.

{{< tablewrap caption="what each rule shape actually matches" tag="block" tagtext="row three is the one that surprises people" class="xwide" >}}
| You write | It matches | It does not match |
| --- | --- | --- |
| ⟦class='k'⟧`Bash(npm run build)` | `npm run build`, exactly | `npm run build --watch` |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(npm run *)` | `npm run build`, `npm run test --watch`, and bare `npm run` | `npm install` |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Bash(git * main)` | `git merge main`, `git push origin main`, and `git -c core.fsmonitor=<script> diff main` | `git log` |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Bash(ls*)` | `ls -la` and `lsof` | *the space is part of the rule, and it is missing* |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(ls *)` | `ls -la`, `ls` | `lsof` |
{{< /tablewrap >}}

Row three is not a curiosity. `git -c` makes git run a program you name. So any rule whose star sits before the git subcommand is a general execution grant with a git-shaped label on it. The harness also warns at startup about an allow rule with a star before the subcommand, and that warning is worth reading.

The `:*` suffix is the same thing as a trailing space-star, and only at the end. `Bash(ls:*)` and `Bash(ls *)` are one rule written two ways. In the middle of a pattern the colon is a literal character, so `Bash(git:* push)` matches nothing you intended.

### 2.2 · Compound commands, which the harness handles

This one is good news, and it is worth knowing so you stop writing defensive rules against it. The harness understands shell separators. A rule must match each subcommand independently, so an allow of `Bash(safe-cmd *)` does not authorize `safe-cmd && other-cmd`. Deny and ask rules go the other way. They fire if *any* subcommand matches, including one nested in a subshell, a command substitution, or a loop body.

{{< sequence >}}
pass | allow side | Every subcommand needs its own match. The recognized separators are `&&`, `⟦pipe⟧⟦pipe⟧`, `;`, `⟦pipe⟧`, `⟦pipe⟧&`, `&` and newlines.
block | deny side | One matching subcommand anywhere is enough. `echo "$(git clean -f)"` trips a `Bash(git clean *)` rule.
warn | unparseable | A dangling operator such as `npm test &&` is not split at all, and allow rules do not approve it. It prompts.
{{< /sequence >}}

### 2.3 · Wrappers: some are stripped, and the dangerous ones are not

Before it matches, the harness strips a fixed set of wrappers, so `Bash(npm test *)` also covers `timeout 30 npm test`. The stripped set is `timeout`, `time`, `nice`, `nohup`, `stdbuf`, the builtins `command` and `builtin`, zsh's `noglob`. It also includes a leading assignment of certain known-safe environment variables, and bare `xargs`.

The list is built in and not configurable, so the runners are not on it.

{{< callout label="An environment runner in an allow rule is an execution grant" >}}

`docker exec`, `npx`, `devbox run`, `mise exec` and `direnv exec` execute whatever follows them, and the harness does not strip them. So `Bash(devbox run *)` matches `devbox run rm -rf .`. Likewise, `Bash(docker compose exec *)` matches `docker compose exec web sh -c 'anything at all'`. To approve work inside a runner, name the runner *and* the inner command: `Bash(devbox run npm test)`, one rule per inner command. The charter in {{< xref "#s-3" >}}section 3{{< /xref >}} gets this wrong, in the line directly above its own deny list, and it is mine.

{{< /callout >}}

Two smaller relatives. The harness cannot prefix-approve exec wrappers such as `watch`, `setsid`, `ionice` and `flock`, so in manual mode they always prompt. And `Bash(find *)` does not cover `find` with `-exec` or `-delete`, so those forms need an exact-match rule for the whole command string.

### 2.4 · Rules that constrain arguments are fragile

A rule like `Bash(curl http://github.com/ *)` looks like a domain restriction and is not one. Options before the URL miss it. A different protocol misses it. A redirect through a shortener defeats it. `URL=http://github.com && curl $URL` defeats it. Two spaces instead of one defeats it.

The working shape is to deny the network tools in the shell. Allow the fetch tool with an explicit domain list, and put anything more specific in a hook. The general rule underneath: **constrain the program, not its arguments.** Argument shapes are an unbounded space and a permission pattern is a finite guess at it.

All six of these traps share one shape, and it is the argument of the rest of the page. Every one of them is the gap between what the rule *matches* and what the author *meant*. Nobody writing `Bash(git *)` meant *may execute arbitrary programs*; they meant *may do the git work this project involves*. The pattern language cannot say the second thing, so it says the first thing and the difference is a grant nobody reviewed. Part II is about closing that gap by changing what the list points at.

### 2.5 · Path rules, and the single-slash trap

{{< tablewrap caption="four path forms, and only one of them is absolute" tag="block" tagtext="a single leading slash is not the filesystem root" class="wide" >}}
| Pattern | Anchored at | Example |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`//path` | the filesystem root | `Read(//Users/alice/secrets/**)` |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`~/path` | the home directory | `Read(~/.ssh/**)` |
| ⟦row data-signal='block'⟧⟦class='k'⟧`/path` | *the settings source*, not the root | `Edit(/src/**)` in project settings means the working directory's `src` |
| ⟦class='k'⟧`path` or `./path` | the current directory | `Read(./.env)` |
{{< /tablewrap >}}

The third row bites in user settings, where `Read(/secrets/**)` resolves under `~/.claude/` rather than into any project. If you want a rule in user settings to apply inside every project, write it absolute or home-relative.

### 2.6 · The read-only set you are already getting for free

The harness treats a built-in set of shell commands as read-only, and they run without a prompt in every mode. The set holds `ls`, `cat`, `echo`, `pwd`, `head`, `tail` and `grep`. It also holds `find`, `wc`, `which`, `diff`, `stat`, `du` and `cd`, plus the read-only forms of `git`. Redirection changes that, because the harness checks the target of a `>` against your `Edit` rules as if the agent had written the file directly.

Which means a large fraction of the entries in a typical allowlist are doing nothing at all. {{< xref "#s-7" >}}Section 7{{< /xref >}} counts them in my own repositories.

{{< part close="1" kicker="Part II" title="The collapse" >}}

Why a list grows on its own, and the move that makes it small. One entry point into the project, a container holding the toolchain, and a rule that names the entry point. Five sections, one of them a worked refusal from a real charter.

{{< /part >}}

## Twenty-four entries, seven of which grant more than the person writing them meant {#s-3}

```code {caption=".claude/settings.json · a real allow list, unedited" tag="block" tagtext="read it as twenty-four attempts to say something the language cannot say" plain="1"}
"allow": [
  ⟦pass⟧"Bash(make *)"⟦/pass⟧,
  ⟦block⟧"Bash(git *)"⟦/block⟧, ⟦block⟧"Bash(gh *)"⟦/block⟧, ⟦block⟧"Bash(jira *)"⟦/block⟧,
  ⟦warn⟧"Bash(ls *)"⟦/warn⟧, ⟦warn⟧"Bash(wc *)"⟦/warn⟧, ⟦warn⟧"Bash(find *)"⟦/warn⟧, ⟦warn⟧"Bash(grep *)"⟦/warn⟧, ⟦warn⟧"Bash(echo *)"⟦/warn⟧,
  ⟦block⟧"Bash(docker compose exec *)"⟦/block⟧,
  ⟦block⟧"Bash(curl *)"⟦/block⟧, ⟦block⟧"Bash(xargs *)"⟦/block⟧, ⟦block⟧"Bash(tee *)"⟦/block⟧,
  ⟦pass⟧"mcp__puppeteer__puppeteer_navigate"⟦/pass⟧,
  ⟦pass⟧"mcp__puppeteer__puppeteer_screenshot"⟦/pass⟧,
  ⟦pass⟧"mcp__puppeteer__puppeteer_fill"⟦/pass⟧,
  ⟦pass⟧"mcp__puppeteer__puppeteer_click"⟦/pass⟧,
  ⟦pass⟧"mcp__puppeteer__puppeteer_evaluate"⟦/pass⟧,
  ⟦pass⟧"mcp__puppeteer__puppeteer_hover"⟦/pass⟧,
  ⟦pass⟧"mcp__puppeteer__puppeteer_select"⟦/pass⟧,
  ⟦pass⟧"mcp__…__createJiraIssue"⟦/pass⟧, ⟦pass⟧"mcp__…__editJiraIssue"⟦/pass⟧, ⟦pass⟧"mcp__…__createIssueLink"⟦/pass⟧,
  ⟦block⟧"Skill(update-config)"⟦/block⟧
],
"deny": [
  "Bash(php *)", "Bash(php artisan *)", "Bash(npm *)",
  "Bash(npx *)", "Bash(composer *)", "Bash(./vendor/bin/*)"
]

```

The bottom half of that file is the toolchain deny list from {{< xref "#s-6" >}}section 6{{< /xref >}}, and it works. The top half is where the intent gap lives. Read the next table one row at a time. The middle column is what somebody was trying to say, and the right column is what the rule says instead.

{{< tablewrap caption="the same twenty-four entries, as intents" tag="block" tagtext="the right column is what a reviewer is actually approving" class="xwide" >}}
| Entry | The intent behind it | What it permits |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(make *)` | run this project's tasks | the seventy-eight named targets. An *enumerated* set, in a reviewed file |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Bash(git *)` | commit, branch, read history | any program on the machine. `git -c core.fsmonitor=<script>` executes what you name |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Bash(gh *)` | open and read pull requests | every subcommand, including arbitrary authenticated API calls, secrets, and workflow runs |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Bash(jira *)` | move the ticket I am working on | every mutation the tracker credential can perform, on any project |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Bash(docker compose exec *)` | run one thing inside the container | every program in the container. It reopens all six deny entries below it |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Bash(curl *)` | hit the local API while developing | arbitrary egress, unboundable by pattern. {{< xref "#s-2" >}}Section 2.4{{< /xref >}} |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Bash(xargs *)` | feed a file list into a command | `xargs sh -c`, which is arbitrary execution, and with flags it is not stripped |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Bash(tee *)` | capture output while still seeing it | a write to any path, through a program the file rules do not recognize as a file command |
| ⟦row data-signal='warn'⟧⟦class='k'⟧`ls` `wc` `find` `grep` `echo` | let the agent look around without prompting | nothing. All five are in the read-only set already. {{< xref "#s-2" >}}Section 2.6{{< /xref >}} |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Skill(update-config)` | let it fix a hook when I ask it to | edits to the settings file that contains this list. The grant can rewrite the grant |
| ⟦row data-signal='pass'⟧⟦class='k'⟧the ten MCP tools | drive a browser; file and link tickets | exactly those ten operations. One entry, one intent, ten times over |
{{< /tablewrap >}}

### 3.1 · The two rows that are already right

Look at the first and last rows before the eight in the middle, because they are the answer and they are already in the file. The MCP entries name one operation each: navigate, screenshot, fill, click. Nobody wrote `mcp__puppeteer__*`, because the tools have names and naming them was easy. And `Bash(make *)` is one line standing in for seventy-eight named tasks, which is the same trick performed on the shell.

Both are cases where the thing being permitted *had a name*, and that is the whole difference. Where the unit of permission has a name, the list enumerates intents and reads correctly. Where it does not, the author reaches for the program name and a wildcard. That wildcard grants the program's entire surface, because that is all the language lets them say.

{{< tablewrap caption="five kinds of junk, and what each one is a symptom of" tag="warn" tagtext="every row is the same missing thing" class="wide" >}}
| Kind | In this file | Symptom of |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧the program grant | `git *`, `gh *`, `jira *` | the intent had no name, so the program's name was used instead |
| ⟦row data-signal='block'⟧⟦class='k'⟧the runner | `docker compose exec *`, `xargs *` | a general execution grant wearing a specific label. {{< xref "#s-2" >}}Section 2.3{{< /xref >}} |
| ⟦row data-signal='block'⟧⟦class='k'⟧the reopener | `docker compose exec *` above a deny list for `php` and `npm` | two layers written at different times by the same person, and never read together |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the dead entry | five read-only commands | a default nobody rechecks. It costs nothing and it hides the real entries |
| ⟦row data-signal='block'⟧⟦class='k'⟧the self-grant | `Skill(update-config)` | the enforcement sitting inside its own blast radius. {{< xref "#s-8" >}}Section 8{{< /xref >}} |
{{< /tablewrap >}}

{{< takeaway label="The diagnosis, and it is structural rather than personal" >}}

I did not write that file carelessly. The charter it belongs to has a rule marked `locked` that says drive everything through `make`. It has a hook on every write, and a target for every task. The *rule* models the intent exactly right. The allowlist still drifted, because a rule speaks about work and an allowlist speaks about strings, and nothing keeps the two in agreement. The next section is what happens when you make them the same artifact.

{{< /takeaway >}}

## Restrict the permissions to the allowable set of intents, and give every intent a name {#s-4}

A target carries four things a command pattern cannot. A **name**, chosen by a person, in the vocabulary of the work rather than the vocabulary of the tool. A **recipe**, which says exactly what the intent expands to. A **place** in a tracked file, so adding one is a diff and a reviewer. And a **help line**, so the permitted set is discoverable instead of guessable. That is the smallest artifact I know of that carries *we decided the project does this*.

So the principle, stated once: **permit the allowable set of intents, and nothing else.** Every entry in the allow list names one intent, or names a file that enumerates them. An entry that grants a program's whole surface is not a stricter or looser version of that principle. It is a different thing, standing in for an intent that was never written down.

### 4.1 · The seven accidental grants, resolved

Each row takes one entry from {{< xref "#s-3" >}}section 3{{< /xref >}} and names the intent it was standing in for. The right column is what replaces it, and in five of the seven the varying part becomes an argument rather than a wider pattern.

{{< tablewrap caption="from program grant to named intent" tag="pass" tagtext="the middle column is the sentence somebody should have written down" class="xwide" >}}
| Was | The intent, named | Becomes |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(git *)` | commit the current work; start a branch for a ticket | `make commit MSG="…"` and `make branch NAME=…`, or two narrow git entries and no wildcard |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(gh *)` | open a pull request; read the one under review | `make pr ARGS=…`, `make pr-view ARGS=…` |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(jira *)` | file, edit and link a ticket | the three tracker tools already in the list, named one at a time |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(docker compose exec *)` | run an artisan command; open a console; get a shell | `make artisan ARGS=…`, `make tinker ARGS=…`, `make shell` |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(curl *)` | call this app's own API while developing | `make api ARGS=…` against the container, plus `WebFetch(domain:…)` for the real web |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(xargs *)` · `Bash(tee *)` | run a check over a file list; keep the output | the target takes the file list (`FILES="a.php b.php"`) and writes its own report |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Skill(update-config)` | fix a hook when I ask | a human edit, enforced from a scope the agent cannot write. Removing the entry is not enough, and {{< xref "#s-8" >}}section 8.3{{< /xref >}} is why |
{{< /tablewrap >}}

The `FILES=` row is not hypothetical. That charter already has `make psalm-files FILES="a.php b.php"`, written because a full analysis run was too slow. It is the exact shape the argument needs. The parameterized target was already there, and the allowlist never caught up with it.

### 4.2 · Arguments are what keep a parameterized intent a single intent

This is the part that makes the strict posture livable, and it is why the answer is not simply *write narrower patterns*. Work varies. You want style fixed in one directory today and another tomorrow; a migration rolled back one step, then three. A pattern-shaped list handles variation by widening until it covers the family, which is how the author ends up writing `Bash(./vendor/bin/*)`. A target handles it by taking an argument, and the permitted set does not move.

```code {caption="one intent, four invocations, no new permission entries" tag="pass" tagtext="the grant did not widen; the argument did the varying" plain="1"}
make pint-fix
make pint-fix ARGS=app/Services/Billing
make migrate-rollback ARGS=--step=1
make psalm-files FILES="app/Actions/Approve.php app/Http/Api.php"

⟦dim⟧# Every one of these is Bash(make *). The list is unchanged.⟦/dim⟧
⟦dim⟧# A pattern-shaped list would have grown a rule for each shape,⟦/dim⟧
⟦dim⟧# then one wildcard that swallowed all four.⟦/dim⟧

```

There is a bill for this and {{< xref "#s-8" >}}section 8{{< /xref >}} is where it comes due: an argument interpolated into a shell recipe can carry shell. The charter above interpolates `$(ARGS)` unquoted in about a dozen recipes. One of them is `make tinker ARGS=--execute='…'`, which is arbitrary code execution by documented design. Arguments are the right mechanism and they are the part of the door that needs a lock.

### 4.3 · Why one entry for seventy-eight intents is not cheating

`Bash(make *)` is one rule standing in for a large set, which looks like exactly the move the eight bad rows made. The difference is where the set is written down. A program grant stands in for a set nobody has ever listed. It is the union of everything `git` or `gh` can do, discovered at the moment it matters. A door stands in for a set that exists as text, in the repository, with a name and a recipe per member. That set sits in front of a reviewer.

{{< tablewrap caption="two ways to permit the same work" tag="pass" tagtext="the difference is whether the set is written down anywhere" class="xwide" >}}
|  | A pattern per command | One entry, and a target per intent |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧the permitted set is | implied by the patterns, and nobody has listed it | the target list. `make help` prints it |
| ⟦row data-signal='pass'⟧⟦class='k'⟧entries to write | one per invocation shape, forever | one: `Bash(make *)` |
| ⟦row data-signal='pass'⟧⟦class='k'⟧adding a capability is | a click on a prompt, in an untracked file | a target, in a diff, with a reviewer |
| ⟦row data-signal='pass'⟧⟦class='k'⟧when the toolchain changes | every entry churns | `make test` keeps its name; the recipe changes |
| ⟦row data-signal='pass'⟧⟦class='k'⟧how the agent discovers it | trial, refusal, retry | `make help`, and one always-on rule pointing at it |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the residual grant is | whatever nobody noticed in a program's surface | the recipes, plus the flags that redirect `make`. {{< xref "#s-8" >}}Section 8{{< /xref >}} |
{{< /tablewrap >}}

### 4.4 · A name beats a command, for a second reason

`make test` is a stable name for an unstable thing. Underneath it may be `pest`, then `phpunit`, then two tiers run concurrently by `paratest` inside a container. Each of those rewrites a command-shaped allowlist and none of them touch a target-shaped one. The charter's instruction to the agent (*run `make test`, run `make lint`*) also stops going stale. That is the same benefit arriving in the prose layer.

And a target records a decision, where an allowlist entry records a click. A command in an allowlist means a prompt fired and a human said yes once. A target means a person decided this is a thing the project does, wrote it down, and named it. Those are different artifacts with different review paths, and only one of them is legible six months later.

### 4.5 · Three artifacts pointing the same direction

A rule states the intent, the config makes it non-negotiable, and the `Makefile` makes compliance the easy path. [Five Guardrails](/guardrails/) works this trio in one screen as the cheapest guardrail there is; here it is as the shape:

{{< sequence >}}
warn | the rule | Always-on prose: use `make` targets, never the raw tool, and here is what to do when no target fits. This is the part that teaches, and it enforces nothing. In the charter above it is marked `locked`, with a `why` field recording the incident that produced it.
block | the config | A deny list for the raw tools and an allow for the door. This is the part that refuses, and it explains nothing.
pass | the Makefile | The enumeration of intents, self-documenting, so the permitted set is discoverable rather than guessable. This is the part that makes the other two survivable.
{{< /sequence >}}

Miss the third and you have built the strict charter from {{< xref "#s-0" >}}section 0{{< /xref >}}: a wall with no gate. It lasts until somebody finds the bypass flag. The escape hatch in the rule text matters as much as the wall does, and the real one says it in two lines. First, *no appropriate target exists, add one to the Makefile and document it*. Second, *an existing target is not flexible enough, add `ARGS=` support rather than reaching for the raw tool*.

```code {caption="make help · the intent catalog, printed" tag="pass" tagtext="a reviewer reads the permitted surface in ten seconds" plain="1"}
test                 ⟦pass⟧## both PHP test tiers concurrently — the pre-commit gate⟦/pass⟧
test-parallel        ⟦pass⟧## use-case tier via paratest, no database⟦/pass⟧
test-adapter         ⟦pass⟧## adapter tier against an in-memory database⟦/pass⟧
pint-fix             ⟦pass⟧## fix PHP code style (ARGS= for extra flags)⟦/pass⟧
psalm-files          ⟦pass⟧## analyse a specific file set: FILES="a.php b.php"⟦/pass⟧
migrate-rollback     ⟦pass⟧## roll back the last batch (ARGS=--step=1)⟦/pass⟧
tinker               ⟦pass⟧## a Laravel console (ARGS=--execute='…')⟦/pass⟧
shell                ⟦pass⟧## bash in the app container⟦/pass⟧

⟦dim⟧# Seventy-eight of these. Two — tinker and shell — are general⟦/dim⟧
⟦dim⟧# execution, which means they are not intents at all. Section 8.1⟦/dim⟧
⟦dim⟧# is what to do about that, and it is not "decide carefully".⟦/dim⟧

```

## The allowlist decides what may run. The container decides what it can touch {#s-5}

A project that runs entirely inside Docker still leaves a trap. An agent that types `php artisan migrate` runs it on the host, which has no PHP extension set and no database. Then, being helpful, the agent invents a workaround. **The wrong command was available in the first place, and that availability was the real failure.**

Move the toolchain into the container and that availability goes away as a matter of fact rather than policy. There is no host `php` to run. The deny rule is then a courtesy that returns a readable refusal instead of a confusing environment error. That courtesy is worth having, but it is no longer the thing holding the line.

```mermaid {caption="the stack, and what each layer can still get wrong" tag="block" tagtext="brick is the layer that holds when the layer above is wrong" plain="1"}
flowchart TD
  A["the agent proposes a command"] --> R{"permission rules · deny, ask, allow"}
  R -->|"not make"| X["refused, with a readable reason"]
  R -->|"make target"| M["make · the only door"]
  M --> C["docker compose · the container"]
  C --> T["the toolchain, which exists only here"]
  C --> B["filesystem bound · no host credentials · ephemeral"]
  X --> L["the agent reads the rule and runs make instead"]
  class A dim
  class R warn
  class X warn
  class L dim
  class M pass
  class C pass
  class T pass
  class B block
```

{{< tablewrap caption="what each layer decides, and what it cannot" tag="warn" tagtext="neither row is enough alone" class="xwide" >}}
| Layer | Decides | Cannot | Fails when |
| --- | --- | --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧permission rules | whether a command string may run at all | see what the command *does*; a target, a script or an exec runs whatever it likes | the pattern is wider than you read it as. {{< xref "#s-2" >}}Section 2{{< /xref >}} |
| ⟦row data-signal='pass'⟧⟦class='k'⟧make | which named tasks exist | stop `make -f`, `make -C`, or a hostile `ARGS=` | the `Makefile` is not reviewed, or the escape hatches are open. {{< xref "#s-8" >}}Section 8{{< /xref >}} |
| ⟦row data-signal='block'⟧⟦class='k'⟧the container | what any of it can touch: files, network, processes | protect what you mounted, or a secret you put inside it | the repository is bind-mounted with a `.env` in it, which is the normal case |
| ⟦row data-signal='block'⟧⟦class='k'⟧the missing credential | what is reachable at all, from anywhere | be undone by any config mistake, which is its whole appeal | somebody puts a production credential in the dev environment |
{{< /tablewrap >}}

Read the last row as the strongest control on the page. The cheapest way to bound exposure to production is to have none. There is no write access, no read access, and no credential on the machine that could become either. Production deploys, production data and production migrations sit behind a human. That is not least privilege applied carefully. It is a line drawn before the privilege question is asked, and it is the one grant I do not make.

### 5.1 · The harness has a sandbox too, and it is not the same boundary

Claude Code can enforce filesystem and network bounds at the OS level for Bash commands and their children. It merges those bounds with your `Read` and `Edit` deny rules and your `WebFetch` domain rules. That is a real floor and it is worth turning on. It is also not your container: it bounds the shell the agent runs, while the container bounds the environment your project runs in.

Two honest notes about the overlap. Path deny rules cover the built-in file tools and the file commands the harness recognizes in Bash. They do *not* cover an arbitrary subprocess that opens files itself, which a test suite does constantly. For that you need OS-level enforcement, container or sandbox. And a container with your repository bind-mounted does not protect a secret that lives in the repository. Both layers leave a gap the other one covers, so run both and know which one you are relying on for what.

{{< takeaway label="The division, in one line each" >}}

`make` is the interface: it decides what the project can be asked to do. Docker is the floor: it decides what any of that can reach. The permission list is neither. Once the first two are in place, it becomes a short, boring file. It names one door and a handful of things that never went through it.

{{< /takeaway >}}

## `php artisan test` is refused, `make test` is not, and the agent works it out unaided {#s-6}

```code {caption=".claude/rules/toolchain.md · the always-on rule" tag="warn" tagtext="it teaches, and it enforces nothing" plain="1"}
⟦warn⟧**Always use `make` targets.**⟦/warn⟧ Never run `npm`, `npx`, `php`,
`php artisan`, `composer`, `vite`, or similar tools directly — they
execute on the host, not in the container, and bypass the project's
environment.

- No appropriate target exists → ⟦pass⟧add one to the `Makefile`⟦/pass⟧ and
  document it in `.claude/features/common-commands.md`.
- An existing target is not flexible enough → ⟦pass⟧add `ARGS=` support⟦/pass⟧
  rather than reaching for the raw tool.
- Coreutils (`ls`, `grep`, `tail`, `git`, etc.) are fine to run directly.

```

```code {caption=".claude/settings.json · the enforcement" tag="block" tagtext="deny is evaluated first, from any scope" plain="1"}
"permissions": {
  "allow": [
    ⟦pass⟧"Bash(make *)"⟦/pass⟧,
    "Bash(git diff *)", "Bash(git commit *)",
    "Bash(gh pr *)"
  ],
  "ask": [
    ⟦warn⟧"Bash(git push *)"⟦/warn⟧
  ],
  "deny": [
    ⟦block⟧"Bash(php *)"⟦/block⟧, ⟦block⟧"Bash(composer *)"⟦/block⟧, ⟦block⟧"Bash(npm *)"⟦/block⟧,
    ⟦block⟧"Bash(npx *)"⟦/block⟧, ⟦block⟧"Bash(./vendor/bin/*)"⟦/block⟧,
    "Bash(git push --force *)", "Bash(git push -f *)",
    "Read(./.env)", "Read(~/.aws/**)", "Read(~/.ssh/**)"
  ]
}

```

```mermaid {caption="the six steps, and the one that does the teaching" tag="pass" tagtext="no human is interrupted anywhere in this sequence" plain="1"}
sequenceDiagram
  participant A as the agent
  participant P as the permission gate
  participant M as make
  participant D as the container
  A->>P: php artisan test
  P-->>A: denied by Bash(php *)
  Note over A: the refusal is the result of the call, so the agent reads it
  A->>A: re-reads the always-on rule: use a make target
  A->>P: make test
  P-->>M: allowed by Bash(make *)
  M->>D: docker compose exec app pest
  D-->>A: 214 passed, 2 failed, with file and line
```

### 6.1 · The consequence of deny-first, which changes how you write the escape

Somebody will want `php artisan tinker` next week. You cannot get it by adding an allow rule, because the harness evaluates `Bash(php *)` in deny first and that deny cannot carry an exception. That constraint is a feature, and it leaves exactly three moves:

{{< tablewrap caption="three ways to permit one exception" tag="pass" tagtext="the first one is the only one that leaves the list short" class="xwide" >}}
| Move | What it costs | What it produces |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧add a target | a line in the `Makefile` and a review | `make tinker`. The list does not change at all, and the capability is now documented |
| ⟦row data-signal='warn'⟧⟦class='k'⟧move the family to ask | a prompt every time, for every `php` call | a human decides per call. Honest, and it does not scale to unattended runs |
| ⟦row data-signal='block'⟧⟦class='k'⟧narrow the deny | one deny per dangerous subcommand, forever | the sprawl from {{< xref "#s-3" >}}section 3{{< /xref >}}, rebuilt on the deny side |
{{< /tablewrap >}}

The first move is the one that compounds, and notice what it does to the argument. A request to widen the agent's capability has become a pull request against a file, with a name, a recipe and a reviewer. That is the same shape as every other change to how the project is built, which is the point. Permission decisions stop being a private settings file and start being engineering.

### 6.2 · And when the work varies

The next request will not be `make test`. It will be the test suite over one directory, or style fixed in one module, or a rollback of exactly one migration batch. That is the same intent with a parameter, and {{< xref "#s-4" >}}section 4.2{{< /xref >}} is where it goes. Put it into `ARGS=` or a named variable, not into a wider entry. The allowlist stays one line, and {{< xref "#s-8" >}}section 8{{< /xref >}} is the bill for interpolating a variable into a shell recipe.

## Thirteen of those twenty-four entries should not be in the file {#s-7}

### 7.1 · Replaced by the door

{{< tablewrap caption="toolchain entries the door removes" tag="pass" tagtext="each becomes a target, and moves to the deny side" class="xwide" >}}
| Delete | Because | Now |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(php *)` · `Bash(php artisan *)` | there is no PHP on the host to run | `make test`, `make migrate`, and a deny for the raw tool |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(composer *)` · `Bash(./vendor/bin/*)` | same, and the second one is a directory of arbitrary programs | `make install`, `make lint` |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(npm *)` · `Bash(npx *)` · `Bash(vite *)` | same. `npx` is also an unstripped runner, so it was an execution grant | `make build`, `make dev` |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(bundle *)` · `Bash(rails *)` · `Bash(rake *)` | the Ruby version of the same list, one framework over | `make test`, `make console` |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(python3 *)` · `Bash(pytest *)` | a general interpreter grant, which is every capability at once | a target, or a bundled script the skill runs by name |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Bash(docker compose exec *)` | an unstripped runner: `exec web sh -c '…'` is arbitrary code | targets. Keep `Bash(docker compose logs *)` and `ps` if you want them |
{{< /tablewrap >}}

### 7.2 · Dead on arrival

These were never doing anything, because the read-only set runs without a prompt in every mode. Five of the twenty-four entries in {{< xref "#s-3" >}}section 3{{< /xref >}} are in this category. That is how you know the pattern is not a beginner's mistake but a default nobody rechecks.

```code {caption="the five free entries, and the four that are not" tag="block" tagtext="two thirds of this block can go, and one line is the whole machine" plain="1"}
"allow": [
  ⟦warn⟧"Bash(ls *)"⟦/warn⟧,     ⟦dim⟧// already free⟦/dim⟧
  ⟦warn⟧"Bash(wc *)"⟦/warn⟧,     ⟦dim⟧// already free⟦/dim⟧
  ⟦warn⟧"Bash(find *)"⟦/warn⟧,   ⟦dim⟧// already free, and -exec was never covered anyway⟦/dim⟧
  ⟦warn⟧"Bash(grep *)"⟦/warn⟧,   ⟦dim⟧// already free⟦/dim⟧
  ⟦warn⟧"Bash(echo *)"⟦/warn⟧,   ⟦dim⟧// already free⟦/dim⟧
  ⟦block⟧"Bash(git *)"⟦/block⟧,    ⟦dim⟧// git -c core.fsmonitor=<script> runs anything⟦/dim⟧
  ⟦block⟧"Bash(xargs *)"⟦/block⟧,  ⟦dim⟧// xargs sh -c runs anything⟦/dim⟧
  ⟦block⟧"Bash(tee *)"⟦/block⟧,    ⟦dim⟧// writes any path, unseen by the file rules⟦/dim⟧
  ⟦block⟧"Bash(curl *)"⟦/block⟧    ⟦dim⟧// unbounded egress⟦/dim⟧
]

```

`Bash(git *)` is the one to look at twice, because it is the most reasonable-looking line in the file. It reads as a convenience, and it is a general execution grant, since `git -c` runs a program you name. The read-only git forms are already free. So the honest version of this entry is two rules for the writing subcommands, or a `make commit` target, and no wildcard at all.

### 7.3 · Kept, and narrowed

{{< tablewrap caption="what stays after the collapse" tag="warn" tagtext="these are the entries that deserve the argument" class="xwide" >}}
| Keep | Why it is not a target | Narrow it to |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`make` | it is the door | `Bash(make *)`, with the {{< xref "#s-8" >}}section 8{{< /xref >}} denies beside it |
| ⟦row data-signal='warn'⟧⟦class='k'⟧git, the writing half | the agent's work *is* commits and branches | `Bash(git commit *)`, `Bash(git checkout -b *)`. Never `Bash(git *)` |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the code host CLI | it reaches a system outside the container by design | `Bash(gh pr view *)`, `Bash(gh pr create *)`, by subcommand |
| ⟦row data-signal='warn'⟧⟦class='k'⟧the tracker CLI | same, and it holds a credential | one entry per subcommand you actually use |
| ⟦row data-signal='pass'⟧⟦class='k'⟧fetching | the network is not a task runner | `WebFetch(domain:…)` per host, plus a deny for `curl` and `wget` |
| ⟦row data-signal='pass'⟧⟦class='k'⟧servers | MCP tools are not shell at all | `mcp__server__tool`, per tool. {{< xref "/capability-ladder/#s-4" >}}the ladder, §4{{< /xref >}} |
{{< /tablewrap >}}

{{< takeaway label="The arithmetic, on the real charter this page is drawn from" >}}

Before: twenty-four allow entries. Five were free, seven granted more than they named, one could rewrite the file itself, and eleven were already right. After: the door, two narrow git entries, three code-host entries, the ten MCP tools by name, and a deny list. That deny list *grew*, because it is now where the interesting decisions live. The reviewable surface stopped being a file nobody read and became a `Makefile` that somebody does.

{{< /takeaway >}}

{{< part close="1" kicker="Part III" title="The residue" >}}

One door is not one lock. Three sections on what the collapse leaves open: the holes `make` itself brings, and what a deny list is and is not for. The last is the point where a list cannot express the rule, and code has to.

{{< /part >}}

## A door is only as narrow as the file behind it, and the agent can edit that file {#s-8}

{{< tablewrap caption="six holes, and the narrower rule for each" tag="block" tagtext="the last row is the one that undoes everything above it" class="xwide" >}}
| The hole | What it gives back | The rule |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧`make -f /tmp/x.mk` | a makefile the agent wrote, run through the door | deny `Bash(make -f *)` and `Bash(make --file *)` |
| ⟦row data-signal='block'⟧⟦class='k'⟧`make -C ../other` | another project's targets, outside this repository's review | deny `Bash(make -C *)` and `Bash(make --directory *)` |
| ⟦row data-signal='block'⟧⟦class='k'⟧`make test ARGS='; curl …'` | arbitrary shell, if the recipe interpolates the variable unquoted | quote it in the recipe, validate it, or accept only an enumerated set |
| ⟦row data-signal='block'⟧⟦class='k'⟧`make test PHP=/tmp/evil` | a substituted program name, if a recipe takes its interpreter from a variable | never name a program with an overridable variable, or mark it `override` |
| ⟦row data-signal='block'⟧⟦class='k'⟧`make shell` · `make tinker ARGS=--execute='…'` | everything the container can do. A target whose intent is *run what I say* is not an intent | deny them by name, and enumerate the operations people reached for them with. {{< xref "#s-8" >}}Below{{< /xref >}} |
| ⟦row data-signal='block'⟧⟦class='k'⟧`Edit(Makefile)` | everything. The agent adds a target, then runs it through the allowed door | deny `Edit(/Makefile)` and `Edit(/.claude/**)`, *from a scope the agent cannot write* {{< xref "#s-8" >}}Below{{< /xref >}} |
{{< /tablewrap >}}

The last row is the load-bearing one, and it is the same lesson the measured work on rule placement produced. **Never let the thing that enforces a rule sit inside the thing it enforces against.** A `Makefile` the agent can edit is not a permission boundary. It is a suggestion with extra steps. The path from *I need a capability* to *I have it* is two tool calls and no human.

```code {caption="the denies that keep the door a door" tag="block" tagtext="without these, Bash(make \*) is Bash(\*)" plain="1"}
"deny": [
  ⟦block⟧"Bash(make -f *)"⟦/block⟧, ⟦block⟧"Bash(make --file *)"⟦/block⟧,
  ⟦block⟧"Bash(make -C *)"⟦/block⟧, ⟦block⟧"Bash(make --directory *)"⟦/block⟧,
  ⟦block⟧"Edit(/Makefile)"⟦/block⟧,
  ⟦block⟧"Edit(/.claude/**)"⟦/block⟧
]
⟦dim⟧# Changing what the project can do is now a human's edit and a⟦/dim⟧
⟦dim⟧# reviewer's read. That is the whole security property of the stack.⟦/dim⟧

```

### 8.1 · The target that means “anything”

Two targets in that catalog are general execution: `make shell` opens a shell in the container, and `make tinker ARGS=--execute='…'` evaluates whatever you hand it. Both are useful. Both are also the exact thing the door was built to prevent. Having them inside the door is worse than having them outside it, because the one entry that looks safe now covers them.

Say it in the vocabulary of {{< xref "#s-4" >}}section 4{{< /xref >}} and the problem is obvious. The permitted set is supposed to be the allowable set of intents. An intent of *run arbitrary code in the app container* swallows that set whole rather than joining it. One such target collapses seventy-eight named intents back down to `Bash(*)`, and the allowlist still reads like one tidy line.

{{< tablewrap caption="what a general target is actually granting" tag="block" tagtext="these are the rows that make the door decorative" class="xwide" >}}
| Target | What somebody uses it for | What it grants |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧`make shell` | poking at a failing test, reading a log, checking a file in the container | every binary in the image, the mounted repository, and whatever the container can reach on the network |
| ⟦row data-signal='block'⟧⟦class='k'⟧`make tinker ARGS=--execute='…'` | inspecting a record, clearing a cache, retrying a job | arbitrary code inside the application, with its database credentials and its full object graph |
| ⟦row data-signal='block'⟧⟦class='k'⟧`make artisan ARGS=…` | a migration, a queue command, a cache flush | every framework command, including the destructive ones and any package's own |
| ⟦row data-signal='warn'⟧⟦class='k'⟧any target with free-form `ARGS=` | scoping a check to one path | whatever the flag surface of the underlying tool allows, plus shell if the variable is unquoted |
{{< /tablewrap >}}

### 8.2 · Restrict the targets by operation instead

The repair is the same move applied one level down. Those targets exist because people had specific operations to perform and no named target for them, so they reached for the general one. Name the operations. Then the general targets are not load-bearing and can be refused.

```code {caption="Makefile · one target per operation, with typed parameters" tag="pass" tagtext="each recipe quotes its variable and accepts one kind of value" plain="1"}
⟦dim⟧# instead of: make tinker ARGS=--execute='User::where(...)->first()'⟦/dim⟧
user-show:      ⟦pass⟧## one user record as JSON. EMAIL=⟦/pass⟧
	@$(EXEC_T) php artisan app:user-show ⟦warn⟧"$(EMAIL)"⟦/warn⟧

queue-retry:    ⟦pass⟧## retry one failed job. ID=⟦/pass⟧
	@$(EXEC_T) php artisan queue:retry ⟦warn⟧"$(ID)"⟦/warn⟧

cache-clear:    ⟦pass⟧## clear application cache. No parameters⟦/pass⟧
	@$(EXEC_T) php artisan cache:clear

migrate-rollback: ⟦pass⟧## roll back one batch. STEP= (an integer)⟦/pass⟧
	@test "$(STEP)" -gt 0 2>/dev/null || { echo "STEP must be a positive integer"; exit 2; }
	@$(EXEC_T) php artisan migrate:rollback --step=⟦warn⟧"$(STEP)"⟦/warn⟧

⟦dim⟧# instead of: make shell⟦/dim⟧
logs:           ⟦pass⟧## tail container logs. SERVICE= (app|queue|db)⟦/pass⟧
db-console:     ⟦pass⟧## a read-only psql session against the dev database⟦/pass⟧

```

Three properties changed there and each one matters. The parameter is **named for what it is**. So `EMAIL=` cannot carry a flag, and `STEP=` is checked to be an integer before anything runs. The variable is **quoted**, so it cannot carry shell. And the operation is **one operation**. So the help line is an honest description of what the agent is permitted to do rather than a category.

```code {caption="the denies that carve the general targets out of the door" tag="block" tagtext="deny is evaluated first, so a narrow deny beats the broad allow" plain="1"}
"allow": [ ⟦pass⟧"Bash(make *)"⟦/pass⟧ ],
"deny": [
  ⟦block⟧"Bash(make shell*)"⟦/block⟧,        ⟦dim⟧// interactive container shell⟦/dim⟧
  ⟦block⟧"Bash(make tinker*)"⟦/block⟧,       ⟦dim⟧// arbitrary application code⟦/dim⟧
  ⟦block⟧"Bash(make artisan*)"⟦/block⟧,      ⟦dim⟧// the whole framework CLI⟦/dim⟧
  ⟦block⟧"Bash(make -f *)"⟦/block⟧, ⟦block⟧"Bash(make --file *)"⟦/block⟧,
  ⟦block⟧"Bash(make -C *)"⟦/block⟧, ⟦block⟧"Bash(make --directory *)"⟦/block⟧
]

```

This is the one place on the page where the precedence rule from {{< xref "#s-1" >}}section 1{{< /xref >}} pays for itself. The harness evaluates deny before allow and never consults specificity, so a narrow deny reliably carves a hole out of a broad allow. The general targets stay in the `Makefile` for the humans who type them in their own terminal, where no permission rule applies. They are unavailable to the agent. One artifact, two audiences, and the difference expressed in the config rather than in a comment.

The deny list now holds five or six entries about `make` itself, which is the right shape. Once the allow side names one door, the deny side is where the interesting decisions live, and each entry reads as a sentence about intent. One says *the agent does not get an interactive shell*. Another says *the agent does not evaluate arbitrary application code*.

{{< callout label="Three of these are live in the charter from section 3" >}}

`Bash(docker compose exec *)` sits directly above a deny list refusing `php`, `npm`, `composer` and `./vendor/bin/*`. It reopens every one of them, because that runner is not stripped. About a dozen recipes interpolate `$(ARGS)` unquoted, and one of them is `make tinker ARGS=--execute='…'`, which is arbitrary code execution as the documented usage. And `Skill(update-config)` grants edits to the settings file that holds the grant. Three holes, in the file whose rule layer gets all of this right, and I wrote all three.

{{< /callout >}}

Two of the three have ordinary fixes and one does not. The runner entry becomes three targets. The unquoted variables get quotes, or a validating hook. The two deliberately-general targets (`tinker`, `shell`) stay in the catalog and out of unattended profiles. The self-editing grant has no safe narrow form: a capability that can rewrite the permission file is the permission file. It comes out, and a human edits config.

### 8.3 · Why removing `Skill(update-config)` does not fix it

I said earlier that the self-editing grant comes out and a human edits config. That is the right instinct, and it does not work. The reason it does not work is worth more than the fix, because the same shape defeats several other repairs on this page.

{{< sequence >}}
block | the skill was never the capability | It is a wrapper over the `Edit` tool on a path. Deny the skill and the agent edits `.claude/settings.json` directly, with the tool it already has for editing files in the repository.
block | so deny the path | `Edit(/.claude/**)`. Now the door is the way in: a new `Makefile` target whose recipe runs `sed` or a script over the settings file. Path rules cover the built-in file tools and the file commands the harness recognizes in a shell command. They do not cover a subprocess that opens a file itself.
block | so deny that too | `Edit(/Makefile)`. Both denies now live in `.claude/settings.json`, which is the file they protect. The rule guarding the file is inside the file, so any path to writing that file is also a path to deleting the rule.
block | and the config is bigger than the file | A project skill can carry its own `allowed-tools` frontmatter, which pre-approves tools for that skill, and workspace trust never gates it. So `.claude/skills/` is a permission surface too. An agent that can write files under `.claude/` can then grant itself tools without touching `settings.json`.
{{< /sequence >}}

That is the circularity, and it is why the measured work on rule placement treats this as a law rather than a tip. **Never let the rung that enforces a rule sit inside the rung it enforces against.** A deny rule protecting its own file is an enforcer inside its own blast radius. It stops an incurious agent, which is worth something, and it stops nothing that is actually trying.

### 8.4 · Where the rule has to live instead

Deny rules from any scope beat allow rules from any scope, and nothing overrides managed settings, not even the command line. So move the self-protection *up*, out of the workspace the agent works in. Back it with the one control that is not a runtime check at all.

{{< tablewrap caption="four places to put the rule, and what each one survives" tag="pass" tagtext="the bottom two are the only ones outside the agent's write path" class="xwide" >}}
| Where | Written as | Survives |
| --- | --- | --- |
| ⟦row data-signal='block'⟧⟦class='k'⟧project settings | `Edit(/.claude/**)` | nothing. The agent can edit the file that holds it |
| ⟦row data-signal='warn'⟧⟦class='k'⟧user settings | `Edit(//**/.claude/**)`, `Edit(//**/Makefile)` | anything the agent does inside a repository. Note the `//`: a single-slash `/.claude/**` in user settings resolves under `~/.claude/` and protects nothing. {{< xref "#s-2" >}}Section 2.5{{< /xref >}} |
| ⟦row data-signal='pass'⟧⟦class='k'⟧managed settings | the same rules, plus `disableBypassPermissionsMode` | every other scope, including command-line flags. The correct home in an organization |
| ⟦row data-signal='pass'⟧⟦class='k'⟧the review path | code owners on `.claude/**` and the `Makefile`, and a branch that cannot be pushed to directly | everything, because it is not a runtime check. A change to the permitted set becomes a human's approval |
{{< /tablewrap >}}

The last row is the one that actually closes it, and it closes it for the `Makefile` at the same time. Every control in this article can be edited by whoever can write the repository; the question is only whether writing it requires a person. Runtime rules make the agent's path expensive. Code owners on those two paths make the agent's path go through a reviewer. Use both, and stop expecting a config file to defend itself.

{{< callout label="One honest exception" >}}

The harness itself writes `settings.local.json` when a human clicks *do not ask again*. That write does not go through the `Edit` tool, so a path deny does not block it. And it should not: it is a human decision being recorded. It is also why {{< xref "#s-11" >}}section 11{{< /xref >}} treats that file as a queue rather than as config. The agent cannot write it. It can, however, benefit from what a tired human clicked into it, which is a slower version of the same loop.

{{< /callout >}}

### 8.5 · What the door still buys, honestly stated

With those denies in place, `Bash(make *)` grants exactly the set of targets in a reviewed file, plus whatever a recipe's own escape hatches allow. That is a real and checkable bound, and it is weaker than a per-command allowlist would be in theory. In practice it is stronger, for one reason: it is short enough that somebody reads it. A forty-line allowlist nobody reviews grants whatever nobody noticed.

So the claim is not airtightness. A door moves the enumeration from a file written by clicking into a file written by deciding. It puts that file in front of a reviewer. Then {{< xref "#s-5" >}}section 5{{< /xref >}}'s container catches what the review misses, and {{< xref "#s-9" >}}section 9{{< /xref >}} is about what to do with the layer underneath that.

## A deny list stops an accident and teaches a habit. It does not stop an adversary {#s-9}

Two facts bound what a rule can do. Path denies cover the built-in file tools and the file commands the harness recognizes in a shell command. They do not cover a subprocess that opens files itself, which is what every test suite and every script does. And the read side of the boundary is not the interesting one anyway. A secret that reaches the model's context can leave it, in a PR description, in a quoted error, in a sub-agent's report.

So the deny list is a short list of things it is worth being categorical about, and the floor under it is somewhere else.

{{< tablewrap caption="what belongs in deny, and what each entry is actually protecting against" tag="warn" tagtext="if a row's real answer is the sandbox, put it there too" class="xwide" >}}
| Entry | Protects against | Real floor |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Read(./.env)`, `Read(~/.aws/**)`, `Read(~/.ssh/**)` | a curious agent reading a credential into context | the credential not being on the machine, and OS-level path enforcement |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(git push --force *)` | a rewrite of shared history during a helpful cleanup | branch protection on the remote, which does not depend on your laptop |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Bash(rm -rf *)` | the overnight run that reads a stale TODO literally | a fresh clone per run, and a container that owns nothing you need |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`Edit(/Makefile)`, `Edit(/.claude/**)` | the agent widening its own grant. {{< xref "#s-8" >}}Section 8{{< /xref >}} | review. There is no runtime substitute for a human reading the diff |
| ⟦row data-signal='warn'⟧⟦class='k'⟧`Bash(curl *)`, `Bash(wget *)` | exfiltration by the most convenient tool, and argument patterns that cannot bound a URL | network isolation in the sandbox or the container, plus a fetch allowlist |
| ⟦row data-signal='block'⟧⟦class='k'⟧anything production-shaped | the unbounded, irreversible mistake | no credential, no route, and a human at the last step |
{{< /tablewrap >}}

### 9.1 · The injection case, where deny earns more than its keep

There is one place a deny list does real security work rather than habit work. Untrusted content that reaches the context can ask the agent to run something. The agent has no reliable way to tell that request from yours. A deny rule refuses it without the agent's cooperation. Deny rules fire on any subcommand, including one hidden in a command substitution or a loop body. So the list is exactly the layer that turns *the model was persuaded* into *the call did not run*.

That is the argument [Prompt Injection](/prompt-injection/) develops properly, and the short version here is that the entries that matter for it are the egress ones. Deny the shell network tools, allowlist fetch by host, and treat everything that comes back through either as data rather than instruction.

{{< callout label="Two settings to lock, not to argue about" >}}

Set `disableBypassPermissionsMode` so the strict posture cannot be discarded by a keystroke, and keep the protected paths protected. Bypass mode skips prompts even for writes to `.git` and `.claude`. Both work from any settings scope, so you can lock yourself out of your own escape hatch, which is the correct use of the feature. In an organization they belong in managed settings, where a project cannot override them.

{{< /callout >}}

## Some rules are not patterns, and a hook is where they go {#s-10}

A `PreToolUse` hook runs before the permission prompt for every tool call. Its output can deny the call, force a prompt, or skip the prompt. The precedence is worth memorizing because it is not symmetric. A hook that returns *allow* does not defeat a deny or ask rule: the harness evaluates those regardless. A hook that exits with code 2 stops the call before the harness consults the rules, so a block beats an allow rule. That is why refusal composes and permission does not.

{{< tablewrap caption="four rules a list cannot express" tag="pass" tagtext="each one is a few lines of shell in a hook" class="xwide" >}}
| The rule | Why a pattern cannot say it |
| --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧no `make deploy` from a branch that is not `main` | the branch is not in the command string |
| ⟦row data-signal='warn'⟧⟦class='k'⟧`ARGS=` must be a path inside the repository | the pattern cannot resolve a path or reject shell metacharacters |
| ⟦row data-signal='warn'⟧⟦class='k'⟧edits to the billing module need a human, everything else does not | a path pattern can say it, but not the *why*, and the refusal should name the reason |
| ⟦row data-signal='warn'⟧⟦class='k'⟧everything is allowed except these six commands | allow-all plus exceptions is exactly what precedence forbids, so the exceptions go in a hook |
{{< /tablewrap >}}

That last row is a legitimate and underused posture. Put the whole tool in the allow list and register a hook that rejects the specific commands you care about. It inverts the default, which is usually wrong. And it is occasionally exactly right for a sandboxed throwaway environment where you want speed with a handful of absolute stops.

[Five Guardrails](/guardrails/) works the whole ascent, from a rule and a deny entry up to a hook. That hook compiles the same rule into a sensor and returns a refusal the agent can act on. The relevant design decision from it, restated for this page: **a refusal should name the rule, the reason, and the sanctioned path.** A hook can do that in a sentence. A deny rule can only say no, which is why the always-on prose from {{< xref "#s-6" >}}section 6{{< /xref >}} has to carry the rest.

{{< part close="1" kicker="Part IV" title="The practice" >}}

Two sections. How to audit a list you already have and keep it at a reviewable size. And the artifact: a complete pair of files, then the conformance checklist and the rule I fail.

{{< /part >}}

## Five passes over a list you already have, and a rule about where entries live {#s-11}

{{< sequence >}}
pass | pass 1 · free | Delete every entry for a command the harness already treats as read-only. The set starts with `ls`, `cat`, `grep`, `find`, `wc`, `head` and `tail`. It continues with `which`, `diff`, `stat`, `du`, `echo`, `pwd` and `cd`, plus the read-only git forms. They ran without a prompt anyway.
pass | pass 2 · shadowed | Sort the list and look for a broad entry above narrow ones. `Bash(python3 *)` makes every specific python entry dead. Delete the narrow ones, then decide whether you actually meant the broad one. Usually you meant a target.
warn | pass 3 · runners | Find every entry whose program executes its arguments. The list includes `docker exec`, `npx`, `devbox run`, `mise exec` and `direnv exec`. It also covers `python3 -c`, `sh -c`, `git *` and `find *` with `-exec`. Each one is an execution grant wearing a specific label. Replace it with a target, or name the runner *and* the inner command.
block | pass 4 · frozen | Every remaining entry: say out loud why it is there. An entry whose reason is *a prompt fired once in July* is not a decision. Delete it and let the prompt fire again, once, with a person present to make the call properly.
block | pass 5 · intent | For each survivor, name the <b>one intent</b> it permits, in the vocabulary of the work rather than the tool. If the sentence needs an *and*, the entry stands in for several intents. At least one of them is not the one you wanted. Give that intent a target and point the entry at the door instead. This is the pass that shortens the list permanently; the four above it only tidy.
{{< /sequence >}}

```code {caption="the two commands the audit actually needs" tag="pass" tagtext="one reads the resolved state, one reads the file" plain="1"}
⟦dim⟧# In session: every rule, and which settings file it came from.⟦/dim⟧
⟦dim⟧# This is the resolved view, across user, project and local scope.⟦/dim⟧
⟦pass⟧/permissions⟦/pass⟧

⟦dim⟧# On disk: the allow list of every project, longest first. The ones⟦/dim⟧
⟦dim⟧# at the top of this output are the ones to read this afternoon.⟦/dim⟧
for f in */.claude/settings*.json; do
  printf '%3d  %s\n' \
    "$(python3 -c "import json,sys;print(len(json.load(open('$f')).get('permissions',{}).get('allow',[])))")" \
    "$f"
done | sort -rn

```

### 11.1 · Where an entry lives is a statement about who decided it

{{< tablewrap caption="three files, three meanings" tag="warn" tagtext="the middle row is where junk accumulates, by design" class="xwide" >}}
| File | What an entry there means | Treat it as |
| --- | --- | --- |
| ⟦row data-signal='pass'⟧⟦class='k'⟧`.claude/settings.json` | the team decided this is how the project is run | config. Reviewed in a pull request like any other file |
| ⟦row data-signal='warn'⟧⟦class='k'⟧`.claude/settings.local.json` | somebody clicked *do not ask again* | a queue of pending decisions, not configuration. Drain it weekly |
| ⟦row data-signal='warn'⟧⟦class='k'⟧`~/.claude/settings.json` | this is true of me in every project I open | rare. Almost nothing is actually true across all your repositories |
{{< /tablewrap >}}

The local file is the one that matters for hygiene, because its whole purpose is to absorb clicks. Reading it once a week is the cheapest audit in this article. Each entry either becomes a target in the `Makefile`, gets promoted into the tracked settings file with a reason, or goes away. An entry that survives three of those reviews without becoming either is telling you the toolchain has a door you have not built yet.

Two mechanics worth knowing while you move entries around. Allow rules in a project's settings are capability grants, so they apply only after you accept the workspace-trust dialog for that folder. Deny and ask rules are not gated that way, because they only restrict. And the harness treats a `settings.local.json` tracked in git as repository-supplied rather than yours. It waits for the same trust step. If you check the local file in, you have made it project config with a misleading name.

{{< takeaway label="The size test" >}}

The allow list fits on one screen and every entry has a reason a colleague would accept. If it does not fit, ask which door you have not built. A list that long describes a project with many entrances, so cutting entries treats the symptom.

{{< /takeaway >}}

## The pair of files, fifteen rules, and where a live charter fails them {#s-12}

```code {caption=".claude/settings.json · the whole permission surface" tag="pass" tagtext="one door, and a deny list that is now where the decisions are" plain="1"}
{
  "permissions": {
    "defaultMode": "default",
    "allow": [
      ⟦pass⟧"Bash(make *)"⟦/pass⟧,
      "Bash(git commit *)", "Bash(git checkout -b *)",
      "Bash(gh pr view *)", "Bash(gh pr create *)", "Bash(gh pr diff *)",
      "WebFetch(domain:docs.internal.example.com)"
    ],
    "ask": [
      ⟦warn⟧"Bash(git push *)"⟦/warn⟧
    ],
    "deny": [
      ⟦dim⟧// the toolchain: it lives in the container, not on the host⟦/dim⟧
      ⟦block⟧"Bash(php *)"⟦/block⟧, ⟦block⟧"Bash(composer *)"⟦/block⟧, ⟦block⟧"Bash(npm *)"⟦/block⟧, ⟦block⟧"Bash(npx *)"⟦/block⟧,
      ⟦block⟧"Bash(./vendor/bin/*)"⟦/block⟧, ⟦block⟧"Bash(docker compose exec *)"⟦/block⟧,
      ⟦dim⟧// the door stays a door: no redirecting it at another file⟦/dim⟧
      ⟦block⟧"Bash(make -f *)"⟦/block⟧, ⟦block⟧"Bash(make --file *)"⟦/block⟧,
      ⟦block⟧"Bash(make -C *)"⟦/block⟧, ⟦block⟧"Bash(make --directory *)"⟦/block⟧,
      ⟦dim⟧// the targets that are not intents: general execution⟦/dim⟧
      ⟦block⟧"Bash(make shell*)"⟦/block⟧, ⟦block⟧"Bash(make tinker*)"⟦/block⟧, ⟦block⟧"Bash(make artisan*)"⟦/block⟧,
      ⟦dim⟧// the irreversible and the secret⟦/dim⟧
      ⟦block⟧"Bash(git push --force *)"⟦/block⟧, ⟦block⟧"Bash(git push -f *)"⟦/block⟧,
      ⟦block⟧"Bash(rm -rf *)"⟦/block⟧, ⟦block⟧"Bash(curl *)"⟦/block⟧, ⟦block⟧"Bash(wget *)"⟦/block⟧,
      ⟦block⟧"Read(./.env)"⟦/block⟧, ⟦block⟧"Read(~/.aws/**)"⟦/block⟧, ⟦block⟧"Read(~/.ssh/**)"⟦/block⟧
    ],
    "disableBypassPermissionsMode": "disable"
  }
}

```

```code {caption="~/.claude/settings.json · or managed settings, in an organization" tag="block" tagtext="the self-protection cannot live in the file it protects" plain="1"}
{
  "permissions": {
    "deny": [
      ⟦dim⟧// note the double slash: a single slash in user settings⟦/dim⟧
      ⟦dim⟧// resolves under ~/.claude/ and protects nothing. §2.5⟦/dim⟧
      ⟦block⟧"Edit(//**/.claude/**)"⟦/block⟧,
      ⟦block⟧"Edit(//**/Makefile)"⟦/block⟧
    ],
    "disableBypassPermissionsMode": "disable"
  }
}
⟦dim⟧# Plus code owners on those two paths, because a runtime rule makes⟦/dim⟧
⟦dim⟧# the agent's route expensive and review is what makes it human.⟦/dim⟧

```

Three notes on reading those files. The comments are for you, not for the parser: strip them before you use them, because the settings format is JSON. The `Edit` denies sit in the second file rather than the first, for the reason {{< xref "#s-8" >}}section 8.3{{< /xref >}} works through. And the `docker compose exec` entry in the deny list is not a contradiction of the `Makefile` below, which runs that exact command. Permission rules match what the *agent* asks the shell to run. What a permitted program then spawns is invisible to them, which is the mechanism the whole door depends on. The agent cannot type `docker compose exec`, and `make test` can.

```code {caption="Makefile · the enumeration the allowlist points at" tag="pass" tagtext="docker underneath, one name per task, help for free" plain="1"}
.PHONY: help test lint lint-fix migrate build dev shell

COMPOSE := docker compose
EXEC    := $(COMPOSE) exec -T app

help:          ⟦pass⟧## this list⟦/pass⟧
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) \
	  | sed 's/:.*## /\t/' | expand -t22

test:          ⟦pass⟧## the whole suite, in the container⟦/pass⟧
	@$(EXEC) ./vendor/bin/pest

lint:          ⟦pass⟧## static analysis and style, check only⟦/pass⟧
	@$(EXEC) ./vendor/bin/pint --test
	@$(EXEC) ./vendor/bin/phpstan analyse

lint-fix:      ⟦pass⟧## fix style. ARGS=path to scope it⟦/pass⟧
	@$(EXEC) ./vendor/bin/pint ⟦warn⟧"$(ARGS)"⟦/warn⟧   ⟦dim⟧# quoted, on purpose⟦/dim⟧

migrate:       ⟦pass⟧## migrations, dev database only⟦/pass⟧
	@$(EXEC) php artisan migrate

shell:         ⟦pass⟧## interactive shell in the container. A deliberate grant⟦/pass⟧
	@$(COMPOSE) exec app bash

```

### 12.1 · Fifteen rules

{{< standard >}}
Every allow entry names <b>one intent</b>, in the vocabulary of the work. An entry standing in for a program's whole surface is a bug, however convenient. | §3 · §4
The project has <b>one entry point</b> for work, and the allow list names it. The intents are enumerated behind it, as targets. | §4
Work that <b>varies</b> takes an argument. Widening a pattern to cover a family is the failure this replaces. | §4.2
No target grants the agent <b>general execution</b>. A shell, a language console and the framework CLI are denied by name. The operations people reached for them with become named targets with typed parameters. | §8.1 · §8.2
The toolchain lives in a container. There is <b>no host copy</b> of it to reach for. | §5
Adding a capability is a <b>target and a review</b>, never a settings entry and a click. | §6
The agent cannot write the door's own files, which are the `Makefile` and the whole settings directory. The rule saying so lives in a <b>scope the agent cannot write</b>, backed by code owners on both paths. | §8.3 · §8.4
Redirecting flags are denied: `make -f`, `make -C`, and their long forms. | §8
Every variable a recipe interpolates is <b>named for its value, quoted, and validated</b>, and no recipe takes a program name from an overridable variable. | §8.2
No entry names a program that <b>executes its arguments</b> unless the inner command is named too. | §2 · §11
No allow entry duplicates the <b>read-only set</b>, and no allow entry is shadowed by a broader one. | §11
Wildcards sit <b>after the subcommand</b>, and the startup warnings about rule shape are read, not dismissed. | §2
The shell's network tools are denied and fetching is <b>allowlisted by host</b>. | §9
The bypass posture is <b>locked off</b>, and production has no credential on the machine. | §9
The local settings file is <b>drained weekly</b>: every entry becomes a target, a reviewed entry, or nothing. | §11
{{< /standard >}}

### 12.2 · Three levels

{{< tablewrap caption="conformance levels" tag="warn" tagtext="level 2 is where unattended runs become reasonable" class="wide" >}}
| Level | Rules | What it gets you |
| --- | --- | --- |
| ⟦row data-signal='warn'⟧⟦class='k'⟧1 · one door | 1, 2, 5, 6, 11, 12 | every entry names an intent, and a reviewer can read the whole permitted surface |
| ⟦row data-signal='pass'⟧⟦class='k'⟧2 · the door holds | level 1, plus 3, 4, 7, 8, 9, 10 | the catalog and the list cannot drift apart, and the agent can edit neither. Unattended runs stop being reckless |
| ⟦row data-signal='pass'⟧⟦class='k'⟧3 · the floor holds | level 2, plus 13, 14, 15 | a list that stays short, egress that is bounded, and no credential that could become an incident |
{{< /tablewrap >}}

### 12.3 · Where I fail it

The charter in {{< xref "#s-3" >}}section 3{{< /xref >}} is mine and it is running. It fails rule 1 seven times over. It fails rule 4 three times (`make shell`, `make tinker` and `make artisan` are all reachable through the door). It fails rule 7 through `Skill(update-config)` and a self-protecting deny that would sit in the file it protects. Rule 9 fails in about a dozen recipes that interpolate `$(ARGS)` unquoted, rule 10 twice, and rule 13 outright: it allows `Bash(curl *)`. What it gets right is the part that took the longest to learn: the rule layer. That layer holds a locked always-on rule, a `why` field recording the incident that produced it, seventy-eight named targets, and hooks on four events.

That split is the honest lesson of the page, and it is why the intent framing is worth the trouble. I modeled the intent correctly in prose and then encoded it in a language that cannot hold it. The encoding drifted for a year without anybody noticing, because nothing compares the two. Level 2 below is the level at which they stop drifting apart.

{{< takeaway label="The one paragraph to keep" >}}

A permission list is not a security posture you tune. It is a description of how many ways your project can be run, and it will be exactly as long as that number. Give the project one door, put the toolchain in a container behind it. Deny the flags that redirect the door and the edits that rewrite it, and the list becomes short enough that somebody reads it. Everything else on this page is what happens after somebody does.

{{< /takeaway >}}
