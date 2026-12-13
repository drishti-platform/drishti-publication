<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->
# From Gen AI to Gen UI — Let the Agent Describe the Screen, Not Write It

### An experiment in generative UI for risk analytics: the model writes a description of the dashboard, never the code

![From a question to a live screen](img/01-architecture-flow.png)

Ask a risk analyst a question and you usually get a number. Ask what they really wanted and you get a screen: their desks, the breaches first, the drill they always do, figures that keep moving while they look.

Somebody has to build that screen. Today that is a developer with a backlog, a dashboard designer, or, increasingly, a language model that writes HTML.

This post is about a fourth option I have been building and testing in my spare time: the model does not write the screen. It writes a **description** of the screen, a checker validates it, and the platform draws it. I will show a real example, the architecture, what is built and what is not, and how it sits beside other approaches I have read about.

Everything here comes from the code and documentation of a public sample, [drishti-genui-sample](https://github.com/drishti-platform/drishti-genui-sample), at release 1.3.0, and from the platform's guides. It is one person's work. **All of its data is synthetic**, a fictional bank with invented desks and trades, and its default agent is a deterministic mock, not a model. Where something is not built, I say so. 

---

## From Gen AI to Gen UI

The first wave of generative AI, in most of the tools I use, hands you **text**. You ask, it writes: an answer, a summary, a paragraph that explains a number. The second wave hands you **code**. You ask, it writes a function, a query, a chart script, a page of HTML and JavaScript. Both are the default for a good reason. Text and code are what a language model is made of, so they are the cheapest thing for it to produce.

Neither is quite what an analyst wanted. Text about a number is not the number, and it cannot be sorted, filtered or drilled. Code is closer, but it moves the work: somebody now has to read it, run it, and decide whether to trust it. In a risk setting that somebody is usually the person who asked, and they asked precisely because they did not want to write code.

**Gen UI** is the next step: the model answers with an *interface*. The idea is not new, and plenty of tools now stream components into a chat window. What I want to look at here is one particular way of doing it. The step from Gen AI to Gen UI, as I use the words, has two halves:

- **A description.** The model writes a short, declarative document that says what the screen is made of. It does not write the screen itself.
- **A checker.** Before anything is drawn, a program validates the description against a grammar and a catalogue of reviewed parts, and sends back exact problems when it does not pass.

Put together, the model keeps its strength, which is composing from what it is told exists, and loses the part that makes generated software hard to trust, which is the freedom to do anything the browser can do. The rest of this post is that idea made concrete.

---

## The problem: two unsatisfying ways to get a dashboard

**Dashboards are slow to build.** Every new question becomes a change request. A fixed dashboard serves an average user, and the person asking today is never quite average. By the time the screen exists, the question has moved on.

**Model-written UIs are either toys or risks.** Ask a model for a dashboard and it will produce HTML, CSS and JavaScript. That is excellent for a prototype. Near permissioned risk data it raises three problems:

- The code runs in the user's browser, with the user's session, and nobody reviewed it before it ran.
- To draw a chart the model needs numbers, so rows pass through the model: cost, leakage, a prompt injected through a cell, and a figure the model may quietly have changed.
- Two runs of the same question give two designs, two number formats and two accessibility stories.

> The question is not whether a model can write a dashboard. It is whether anyone can trust the one it wrote, for this user, on this data, in the next five seconds.

So the design question became: *what is the smallest thing an agent can safely hand over?*

---

## The idea: a description, not code

My answer is the **Sutra**: a declarative YAML document that describes a screen. It belongs to Rachana, the grammar used for every screen in the Drishti platform, and it is what the agent writes.

A Sutra contains no script, HTML, CSS, event handlers or addresses. It says *which reviewed fragments to use*, *which table fills each one*, *which controls the user gets* and *how the page is laid out*. The fragments (a VaR-by-desk bar chart, a limit table, a live trade blotter) are written, documented and tested by people, in versioned libraries.

Here is a complete Sutra of the kind the sample's agent writes: a VaR-by-desk chart with a desk drop-down, using the library fragment `banking-risk/var-by-desk-bars`.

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

Read it as a sentence: *show the `var_by_desk` table as the VaR-and-ES bar fragment, with a Desk drop-down that filters it.* Three things to notice.

- **There are no numbers in it.** `data.desks` names a table, and the page reads the rows itself.
- **The filter is declarative.** The drop-down is a Sutra *control*. Its value is sent to the server as a filter and the table is answered again. The page computes nothing.
- **The fragment is looked up, not invented.** `use:` names a reviewed fragment at a pinned major version.

> The model has a lot of freedom in *what to compose*. It has none in *what a composition can do*.

That separation is the whole idea. The number of possible screens is unbounded. The number of things any screen can do is small and fixed, because the grammar sets it and not the model's good behaviour.

---

## How a request flows

![Request sequence](img/02-request-sequence.png)

- **A person asks** a question in words.
- **The agent** (a live model, or in the sample a deterministic mock planner) calls MCP (Model Context Protocol) tools to learn what exists. `describe_data` returns tables, columns, types and which columns are links; `search_fragments` and `get_fragment` search and read the fragment catalogue.
- **The agent writes a Sutra** from the fragments it found, mapped onto the columns it was told about.
- **`check_sutra`** validates it. Each problem comes back with a code, a position and the names that were expected, nearest first. The agent changes only the lines named, and attempts are bounded (`live.max_repairs`, three by default).
- **`publish_ui`** takes the checked Sutra and the table *sources*, not rows, and makes a **board**. With streaming on, the agent writes the screen in frames instead (`begin_ui`, `add_panel`, `end_ui`; see the next section).
- **The page** compiles the same Sutra again, reads the rows through the Data Protocol, and the painter, Drishti Elements, draws it.

So the sample serves five tools that build a screen and three more that stream one. The Rachana tool pack, which a real MCP server offers, has nine in all: the ninth, `describe_links`, tells a host where each kind of record opens. The agent activity sidebar and the Agent trace tab show every call with its JSON-RPC request and result. Some mock first drafts carry a deliberate slip, such as a wrong column name, so you can watch a failed check and its repair.

### The parts

**The app** is FastAPI with plain JavaScript on the page. `agent.py` and `planner.py` hold the agent loop, a model loop for the live agent and a deterministic planner for the mock. `llm.py` is one provider abstraction: a hosted model API or any OpenAI-compatible server, such as Ollama or vLLM. `mcpclient.py` reaches tools in process or on a remote MCP server over HTTP.

**The tools** follow the Rachana GenUI kit. The sample ships mock implementations so the whole loop runs offline; `mcp.mode: remote` points it at a real MCP server instead. Streaming is only offered with the built-in tools.

**Validation** has two layers: the kit's rules about the *deployment*, such as sizes, allowed libraries, no addresses and no data rows in a Sutra, then the Rachana compiler about the *language*. Both answer with codes you can look up. The compiler is a JavaScript bundle. It runs on V8 on the server when `mini-racer` is installed, and *always* in the browser, which compiles again before painting. A verdict is cached under a hash of the Sutra and the library contents; data is never cached.

**The data host.** The sample hosts its own mock Data Protocol endpoint. Connected to a Drishti server with a personal API token, it reads real entities from there instead, acting as the token's owner with that owner's roles and masks.

**Drishti Elements** is the browser painter. It draws the compiled view, applies live patches as grid transactions, and takes streaming ops.

### Two paths, kept apart

![Control path and data path](img/07-data-flow.png)

This is the part I would put on a slide for a security reviewer.

- **Control path** carries fragment docs, table *shapes*, the Sutra text, problems and a board id. It passes through the model, and it is kilobytes in size.
- **Data path** carries rows. It **never** passes through the model, and it is as large as the table.

There is no arrow from the data to the agent. The Sutra holds table *names*, and `publish_ui` is given sources, not rows. That absence is the design.

### Why it is safe to run

![Trust boundaries](img/05-trust-boundaries.png)

- **No generated code runs.** The grammar has no place for script, HTML, CSS or handlers. The app also sends a Content-Security-Policy with `script-src 'self'`.
- **The agent is an untrusted author.** The kit checks what it writes and the page checks it again. The page does not trust the kit either.
- **Links are made from data, not written.** A Sutra containing `link(...)`, a link kind or an address built from a column is refused. The data host declares which columns hold ids of which kind, and the compiler turns those cells into links.
- **Trusted Types.** The vendored Elements has one policy, `drishti-elements`, for every HTML sink. `security.trusted_types` is `report` by default, or `enforce`, or `off`, and the browser tests fail on a violation.
- **Roles are the host's.** A Sutra's row actions say `requires: limits.act`; the page asks the host. In the sample the demo `viewer` reads every screen but cannot act.

What the sample does *not* show is a full rights model, with masks and row rules applied to every query. That belongs to the Drishti server, and the sample only passes a token to it. The server side is described under "What is built" below.

---

## Streaming: skeleton, panels, done

Waiting for a whole dashboard before seeing anything is a poor experience, so the screen is drawn *while the agent works*.

![Streaming lifecycle](img/03-streaming-lifecycle.png)

The agent writes the screen in frames. `begin_ui` carries the head of the Sutra (everything but the panels) and a plan of the panels to come. `add_panel` follows once per panel, then `end_ui`. The server relays each step to the page as it happens:

- **`skeleton`**, sent by `begin_ui` once the head passes the check: a place per planned panel, at the height of its kind, so nothing below moves.
- **`panel-add`**, sent by `add_panel` once per panel: the panel drawn with its rows (`panel-replace` if one is sent again).
- **`done`**, sent by `end_ui`: empty places go, and the settled screen takes the stage.
- **`error`**, sent for a refused frame or a failure: the reason in words, in place of the stream.

**Each frame is checked before it is painted.** An unsafe link or table is refused in the frame where it appears, not at the end. The problems go back to the agent, which mends that panel and sends it again, up to three times.

The rule behind it is simple, and it is Rachana's own: every state the reader sees is the view of a *complete, checked* Sutra, the head plus the panels that have arrived. There is no parser of half-written YAML anywhere.

**Limits** are set by the Rachana library: 60 panels in a stream, a head of 32 KB, a panel of 16 KB, 64 KB in all, 30 seconds of quiet, 5 minutes in all.

**What it needs.** The compiler must run on the server (V8). With only the browser check, or against a remote MCP server, the agent is not given the three tools and the whole screen is published at once. `stream.enabled: false` does the same. The tests use a Node stand-in for the bundle's stream call, so I would call this proven by the sample's tests, not yet by long use.

---

## Live data, links and drill-through

**Live data.** A Sutra names a live table with `live: true` and a key. The page follows it by key and applies each patch as one grid transaction, so only changed cells repaint. In the sample a seeded generator ticks a trade blotter, FX and rates prices, P&L by desk, limit alerts and an order book. Tables are bounded by windows. With no reader the ticker generates nothing, and a hidden tab closes its stream. A ten-minute test checks that the heap stops growing and that the patches, applied by key, reproduce the table.

**Live feeds from tools.** An MCP streaming tool can feed a live table (`mcp.streams`, off by default); the app holds one shared upstream subscription per table. In the sample the feeds are offline mock tools, and a feed suits changes of ones to tens a second, not tick-grade data.

**Links intact.** A trade id, a counterparty, a desk, a limit: on a generated screen each is a link and nobody writes it. One setting says where a kind opens. By default a record opens the sample's own detail page. Connected to Drishti, it opens Drishti's page, and a per-kind override can send, say, trades to a trading system. If Drishti is configured but refuses the token or does not answer, a banner says so and the sample data is used. It is never silent.

**Drill-through.** A click on a bar sets a control and the other panels re-answer. Tabs, row actions and a firm-desk-book hierarchy are Sutra constructs too, so an agent composes them without code.

---

## Try it yourself

The sample needs Python 3.10 or later, no model, no network and no Drishti server. Libraries are vendored, so there is no build step.

```bash
git clone https://github.com/drishti-platform/drishti-genui-sample
cd drishti-genui-sample
pip install -r requirements.txt    # into the Python of your choice
python run.py                      # then open http://localhost:8765/
```

Sign in with the demo credential in the README (it exists only so the sample runs at once; change it before anyone else can reach the app), then click through the ladder of examples: one number, a table, a chart, filters, cross-filtering, tabs and actions, a live monitor, an explain page. Open the Agent trace and Sutra tabs to see what the agent did. The theme menu offers twelve themes, and the painted panels follow the one you pick.

From there the repository's guides cover three steps, each optional:

- **A real model.** Set `agent: live`, choose a provider and name the environment variable that holds the key. Small models write weaker Sutras; the check-and-repair loop is what makes them usable.
- **A real MCP server.** `mcp.mode: remote` with a URL, an `allowed_tools` list and `data_origins`.
- **Your own fragments.** The catalogue has 239 fragments in eleven libraries, a few of them synthetic genomics displays for research use only. The value is in the *library*, not the agent. A fragment carries a `doc` block that the agent searches: what it shows, when to use it and when not, the data contract. Writing those well is the real adoption cost, and it is human work reviewed once and reused many times.

---

## Related work: where this sits

This is a young field and I do not claim a survey. These are the neighbours I know best.

**Free-form generated HTML and React.** Tools such as Vercel's v0 and the generative-UI features of common AI SDKs have a model write markup or components, often streamed into a preview. That is fast and flexible, and excellent when a developer will read and ship the result. The trade-off is review: the output is code and needs the scrutiny code needs.

**Declarative visualisation grammars.** Wilkinson's *The Grammar of Graphics* and Vega-Lite (Satyanarayan et al., 2017) are the clearest precedent: describe the chart, let a renderer draw it, and the description can be checked. A Sutra is in the same family but covers a *page*, with controls, filters, links, row actions and live tables.

**Declarative UI specs.** JSON-Schema-driven forms and Microsoft's Adaptive Cards describe UI as data that a host renders in its own style. They are card-sized and action-oriented rather than analytical dashboards.

**Server-driven UI.** Mobile teams have long sent screen descriptions from the server so layouts change without an app release. The mechanism is close. The difference is the author: here it is a model, so the checker and the bounded repair loop carry far more weight.

**BI builders.** Power BI, Tableau and Apache Superset are mature and well governed. An agent does not replace them. It addresses the long tail of one-off questions nobody will queue a dashboard for.

**Natural language to visualisation research.** DataTone (Gao et al., UIST 2015) asks the user to resolve ambiguity. Data Formulator (Wang, Thompson, Lee, 2023) mixes AI with direct manipulation. Chat2VIS (Maddigan and Susnjak, 2023) and LIDA (Dibia, ACL 2023 demos) generate plotting code from a prompt. Most of this work targets the single chart, and many systems execute generated code in a sandbox.

I have not benchmarked this approach against any of these, and the research systems have different goals. What I can say is that the combination of a declarative, validated description, rows that never pass through the model, and access decided by the data host is a deliberate trade: less freedom for the model, in return for something a risk function can reason about.

---

## What is built, and what is not

**Built, in the sample.** Everything above, tested offline and in a browser.

**Built, on the Drishti server.** Since the first edition of this post, the platform has grown a door of its own for the same idea. When an administrator switches it on (it is off as shipped), a person types a question on the console's command line and the server runs the loop with the model the site configures. A few properties follow from the design, and they are the ones I care about:

- The model handles names only: fragment names, table and column names and types, and the checker's verdicts. It never sees a row. The rows go from the lake to the page, as the reader.
- Every call is the user's own. The rights, masks and pack switches that apply to the person apply to what is offered, checked and drawn. A table they may not see is absent, as if unknown.
- A generated view is a **board**: private to its author, labelled *Generated; not reviewed*, and expiring after 24 hours unless kept. To share it, the author saves it as an ordinary Sutra, and a second person must approve it. That is the usual four-eyes step, and it cannot be skipped for a generated view.
- The server refuses sums and averages of figures that no data contract calls additive, and it refuses a model-written data source. A generated screen shows the figures the data already holds.
- An outside agent with its own model can do the same through a personal API token, acting as the token's owner and no one else.

**Built, on the same grammar elsewhere.** Rūpaka, the BI product of the platform, uses the same Sutra as its one dialect. You can write a dashboard, drag one together in the designer, or describe it in a passage that becomes a brief and then a board; the checker is the same, the numbers are computed on the server, and AI is optional. The Drishti console draws its own pages from Sutras too. I mention these only to say the grammar was not built for the agent: the agent was given a grammar that already carried the weight.

**Not built.**

- **Streamed frames from the Drishti server itself.** The sample hosts its streams, and the console's own Ask publishes a whole board. The server does not yet serve the three framed tools.
- **Outside agents with their own sign-in.** One personal token is one person today, so a host that serves many people would have every one of them act as the token's owner. A sign-in flow for agents is planned, not written.
- **Measurement.** I have no benchmark of answer quality across models or of how often a first draft passes the check. The sample is a way to look at the mechanism, not evidence about a model.

---

## Closing thought

The most useful thing I learned is that the hard part is not the model. It is deciding what the model is *allowed to hand you*. Hand it a blank file and you inherit every security question of software. Hand it a vocabulary, a checker and a catalogue, and the questions become familiar ones: is the fragment right, is the data right, is the person allowed.

Gen AI gave us a model that can write anything. Gen UI, as I would like it to work, gives the model a smaller job and gives the rest of us a way to check it.

**A question for you:** if you run analytics over permissioned data, where would you draw the line on what an agent may produce? Is a reviewed vocabulary too restrictive in practice, and what would you want in it first?

---

## References

- **drishti-genui-sample**, README, CHANGELOG and guides: https://github.com/drishti-platform/drishti-genui-sample
- Wilkinson, L. *The Grammar of Graphics.* Springer, 1999.
- Satyanarayan, A., Moritz, D., Wongsuphasawat, K., Heer, J. **Vega-Lite: A Grammar of Interactive Graphics.** IEEE TVCG, 2017.
- Gao, T., Dontcheva, M., Adar, E., Liu, Z., Karahalios, K. **DataTone: Managing Ambiguity in Natural Language Interfaces for Data Visualization.** ACM UIST, 2015.
- Wang, C., Thompson, J., Lee, B. **Data Formulator: AI-powered Concept-driven Visualization Authoring.** IEEE TVCG, 2023.
- Maddigan, P., Susnjak, T. **Chat2VIS: Generating Data Visualizations via Natural Language Using ChatGPT, Codex and GPT-3 Large Language Models.** IEEE Access, 2023.
- Dibia, V. **LIDA: A Tool for Automatic Generation of Grammar-Agnostic Visualizations and Infographics using Large Language Models.** ACL 2023 (System Demonstrations).
- **Adaptive Cards**, Microsoft. https://adaptivecards.io
- **Model Context Protocol.** https://modelcontextprotocol.io

*Reference details are given from memory of the published works; please verify titles, years and author lists before quoting them.*
