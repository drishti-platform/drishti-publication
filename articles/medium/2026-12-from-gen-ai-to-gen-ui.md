<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->
# From Gen AI to Gen UI — Let the Agent Describe the Screen, Not Write It

### From one generated dashboard to whole working applications: what works today, and what is being built

Ask a risk analyst a question and you usually get a number. Ask what they really wanted and you get something larger: their desks with the breaches first, a way to open one, somewhere to write down why, a button that sends it to a second person, and figures that keep moving while they look.

That is not a dashboard. It is a small application, and somebody has to build it.

I have been testing an idea in my spare time: the model does not write the screen. It writes a **description** of the screen, a checker validates it, and the platform draws it. That works today for generated dashboards. The next step, which I have now designed and am starting to build, is to take the same idea all the way to full applications without giving up what made it safe.

This post keeps those two apart. "Today" means working now. "On the roadmap" means designed, and not something you can use yet.

---

## Why a description, and not code

The first wave of generative AI hands you text. The second hands you code. Text about a number is not the number, and it cannot be sorted or drilled. Code is closer, but somebody has to read it, run it and decide whether to trust it, usually the person who asked precisely because they did not want to write code.

Code written by a model also runs in the user's browser, with the user's session. And to draw a chart, the model often needs the numbers, so rows of permissioned data pass through it.

So the question I started with was: *what is the smallest thing an agent can safely hand over?*

My answer is the **Sutra**, a declarative YAML document that describes a screen. It belongs to **Rachana**, the grammar behind the screens of the Drishti platform. A Sutra has no script, HTML, style sheets or addresses. It says which reviewed fragments to use, which table fills each one, which controls the reader gets and how the page is laid out.

```yaml
rachana: 1.7
sutra: var-by-desk
version: 1
doc: {summary: 'VaR and ES by desk, filtered by desk.', category: market-risk}
libraries: [banking-risk@1]
title: {id: '''VaR by desk'''}
controls:
- id: desk
  kind: dropdown
  label: Desk
  options: [All, Rates, FX, Credit]
  default: All
data:
  desks:
    table: var_by_desk
    mode: server
    where: "((ctl.desk ?? 'All') == 'All' || @.desk == (ctl.desk ?? 'All'))"
panels:
- use: banking-risk/var-by-desk-bars@1
  with: {rows: $.desks, title: VaR and ES by desk, span: 8}
```

There are no numbers in it. It names a table, and the page reads the rows itself. The drop-down is a filter the server answers. The chart is a fragment that a person wrote and tested.

---

## What works today

**Ask, check, publish.** A person asks a question in words. The model uses a small set of tools to discover which tables and fragments exist; agents outside the platform reach the same kind of tools over MCP (Model Context Protocol). It writes a Sutra. A checker validates it and returns exact problems, with the names it expected, and the model repairs them within a fixed number of attempts. Only a checked Sutra is published.

**One tool pack on one MCP server.** The Rachana tool pack has nine tools: finding fragments, describing data and links, checking, publishing and streaming. An agent with its own model can use it against the platform with a personal token, acting as that person and no one else.

**Names in, rows never.** The model sees fragment names, table and column names and types, and the checker's verdicts. It does not see a row. Rows go from the data store to the page under the reader's own rights and masks.

**A generated view is private first.** It is labelled *Generated; not reviewed*, visible only to its author, and expires after 24 hours unless kept. The reader can open the Sutra behind it and the raw data under it. To share it, the author proposes it and a second person approves it. It then becomes an ordinary screen that runs with no AI at all.

**Dashboards inside other applications.** The public sample shows the whole loop inside a separate web application: the screen is drawn panel by panel while the agent works, live tables update cell by cell, and ids on the screen are links nobody had to write. The painter is Drishti Elements, a library of web components. The platform's own Ask publishes a finished screen; it does not yet stream one.

**A local model is an option.** A small model running on your own server can compose screens through a narrower path: the platform finds the candidate tables and fragments, the model picks among them in a strictly shaped answer, and the platform writes and checks the rest. A larger hosted model is equally possible. Either way AI is optional and off as shipped.

The limit is just as important. Today a generated screen is **one board**. It cannot define its own pages, open overlays or use custom components. The platform has forms, pages and write-back with approvals for screens that people write; the generator cannot use them yet.

---

## Where it is going: from dashboards to applications

Everything in this section is designed and on the roadmap, with work starting on prototypes. None of it is available today.

The goal is that a person can describe a working tool and get one:

- **Several pages with navigation** and links that open a particular record.
- **Shared state**, so a desk chosen on one page is still chosen on the next.
- **Forms with validation**, where the browser helps and the server remains the judge.
- **Workflows and wizards**: ordered steps, drafts, and a status such as submitted or approved that the server owns.
- **Master and detail**: select a row, open everything about it.
- **Editable grids that write back**, with each change going through the server's rules, reasons and approvals.
- **What-if tools**, where the server computes the scenario and marks it as a scenario, never as an official figure.
- **Live data** on any page.

The important choice is *how*. It would be easy to let the model write a web application. Instead, a generated application will always be a set of Sutras. Pages, data, state, rights and write-back stay declarative, so they stay reviewable.

---

## A ladder of three layers

Not everything can be said with a fixed vocabulary. So the design is a ladder, and the generator must take the lowest rung that can express what was asked.

```
 3  Custom code in a sandbox     last resort, off by default, reason required
        ^
 2  Composed web components      settings, bindings and events; no code
        ^
 1  Sutra                        the default, for nearly everything
```

**First, Sutra.** Panels, fragments, forms, flows, pages and effects. Safe by construction, because there is no code in it.

**Second, composed components.** When the grammar has no panel for something, such as a split view, a tree picker or a richer stepper, a Sutra panel can name a web component from Elements, set its typed properties, bind them to state and map its events to declared effects. The model supplies values and expressions, never functions or markup.

**Third, custom code.** Some interactions are truly bespoke, such as dragging points on a curve. There a panel may carry JavaScript, HTML and styles written by the model, but only inside a sandbox, only with a written reason, and only as one panel inside a Sutra. It is never the frame of the application.

The ladder is meant to be enforced by the checker, not suggested in a prompt. If a lower rung covers the request, the higher one is refused. If people keep needing the third rung for the same thing, that is a sign to build a proper component for it.

---

## MCP goes deeper

MCP, Rachana and Sutra remain the core. The new layers are extensions of the same grammar, reached through the same tools, not a second system beside it. What changes is how much of the work goes through MCP:

- **Discover** what the language, data, components and permitted actions are for this user.
- **Check** a whole application, including links between pages.
- **Repair** from precise problems, with a suggested fix where one is certain.
- **Preview** it before anyone relies on it.
- **Inspect** a running application: pages, state, errors, but not values.
- **Drive** it: set a control, follow a link, fill a form as a dry run.
- **Test** it against written scenarios.
- **Propose** it for review.
- **Promote** an approved one, with a person making the decision.

Today's tools cover discovery, checking, repair and publishing. Inspecting, driving and testing a running application are the new part. An agent may prepare a proposal; it may not approve one.

---

## Security, in plain words

Code written by a model is untrusted code. I do not want to rely on the model behaving, or on any single control. This is the design for the custom-code layer, which does not exist yet.

**A sandbox.** The code runs in an isolated frame with no network, no cookies or storage, and no access to the page around it. It cannot draw outside its box, and the box says that the code was generated.

**A narrow bridge.** The only way out is a small set of declared messages: read this dataset, change this state, raise this event, request this action. The server, not the browser, decides each one, using the stored declaration and the rights of the signed-in person. Broken code can do at most what was declared *and* what that person could already do.

**No real rows to models.** The code can display the reader's data inside its box; the model that wrote it never receives it. When an agent tests an application, it works with synthetic rows.

**Declared actions.** Code cannot write to anything. It can ask for a named action. The application, not the sandbox, shows the confirmation in the server's words, a person must press it, and four-eyes approval applies where required.

**Human review.** Sharing generated code needs a second person in a code-approver role, who sees the changes and any newly requested permission.

**Off by default.** A site has to switch custom code on, and a user needs the role for it.

A sandbox is not magic, which is why it is off by default and why hostile test cases must be contained before it ships.

---

## The result is an artifact, not a chat

I care about what is left when the conversation ends. A generated application is designed to be a folder of text files: the application description, its pages, any code, its test scenarios and a lock file recording which versions were used and how it was made. No data rows.

It can be compared line by line, reviewed, approved, versioned and moved between environments like any other change. Once approved, it runs without a model. If the AI is switched off, the application still works. If an upgrade breaks it, the design is to flag it for review, not to repaint it quietly.

For a single generated screen, much of this is already true today: it can be read, proposed, approved and then run without AI. The multi-page version is the part being built.

---

## Try the part that exists

The sample is public: [drishti-genui-sample](https://github.com/drishti-platform/drishti-genui-sample). It needs no model, no network and no platform server, because its default agent is a deterministic mock and **all of its data is synthetic**. Clone it, install the requirements, run it, and open the agent trace and Sutra tabs to see each step. Its catalogue has 239 fragments in eleven libraries.

It is one person's work, and I have not measured answer quality across models or how often a first draft passes the check. It shows a mechanism; it is not evidence about any model.

---

## What's next

- Prototypes first: the sandbox and its containment tests, a few composed components, and mock-ups of the application frame and the review screen.
- Then applications without any generated code: pages, state, flows, editable tables and composed components.
- Then custom code, only after the sandbox passes its tests.
- A small local model will be asked to write Sutra, the bottom rung, and nothing higher until measurements justify it.

There are honest risks. A sandbox can have gaps. Custom code can become a habit. A model may manage one screen well and lose the thread across several pages. I would rather measure these than assume them away.

The most useful thing I have learned so far is that the hard part is not the model. It is deciding what the model is allowed to hand you. A blank file brings every security question of software. A vocabulary, a checker and a clearly marked exception bring questions a risk function already knows how to ask.

**A question for you:** if your users could describe an application and get one, what would you insist on seeing before a second person could approve it?

---

## Links

- **drishti-genui-sample**: https://github.com/drishti-platform/drishti-genui-sample
- **Model Context Protocol**: https://modelcontextprotocol.io
