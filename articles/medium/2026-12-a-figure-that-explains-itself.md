<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->
# A figure that can explain itself

*Notes from building a platform for live, explainable analytics, with banking risk as its first application.*

## The question behind a number

Every risk figure gets asked the same three things sooner or later. Where did it come from? How was it calculated? Why did it move since yesterday?

In most places I have worked, three different systems answer those three questions, and often three different people. The number comes from a warehouse. The method lives in a document, or in the head of whoever wrote the calculation. The reason it moved is reconstructed by hand, usually under time pressure, by someone comparing two spreadsheets.

The figure itself, the thing on the screen that somebody is about to act on, knows nothing about its own history. It is a number with no memory.

For some time I have been building, in my own time, a platform around one idea: what if the figure could carry its own explanation? Not a note attached afterwards, but an answer produced by the same machinery that produced the number. I call it Drishti, a Sanskrit word for sight or vision. This article is a set of notes on what I built, what I measured, and where it stops. It is one person's work, and I will try to say plainly what is proven and what is not.

## What I set out to build

The aim fits in four verbs: connect, keep, aggregate, explain.

**Connect.** Data stays where it lives: Delta and Iceberg lakes, files, databases and streams.

**Keep.** One lake, with one way to read it. Behind it sit three stores: Delta, Iceberg and plain files. They are held to the same behaviour by a parity kit, a set of cases that every store must answer identically. There are 71 of those cases today. A store is conformant when its answer equals the others', and a difference is either declared or it is a failure, never a skip.

**Aggregate.** Any scope, on demand, from everything down to a hand-picked handful of rows. The scope is chosen when the question is asked, not when a report was designed.

**Explain.** Every figure says where it came from, how it was calculated and why it moved.

There is one rule I hold myself to, and it shapes much of the design: the platform never invents a number. It shows what its sources supply, and it says exactly what is missing.

## Describe the screen, do not code it

The screens are where I made the choice that I think matters most. A screen in Drishti is not coded. It is described.

The description is called a Sutra. It is a short YAML file, written in a language I call Rachana, that says what a screen shows and where each value comes from. A title, a metric, a grouped bar chart, a table: each is a small block that names its data and the expression that computes it. A Sutra holds no code and no pixels.

A compiler reads the Sutra together with the data and produces a ViewModel, which is plain JSON with every title, figure, column and row already worked out. Then a set of plain JavaScript libraries, which I call Elements, paints the ViewModel: grids with a pivot, charts, maps, forms, linked views and live tables. No framework, no build step, no content delivery network. The server computes every figure; the browser only draws it.

Two consequences follow. First, a screen is a document. It can be reviewed, kept in version control and compared between two dates, like any other text. Second, the compiler has one reference implementation, in Java, and the same bytes come out wherever it runs: built for JavaScript, and run on a JavaScript engine from Python. A conformance suite of cases, each a Sutra and data in and the exact expected result out, is what decides whether a runtime is allowed to call itself Rachana.

## Why that makes generated screens safer

Ask a model for a dashboard and it will happily write HTML, style sheets and scripts. That is fine for a prototype. Near permissioned risk data it raises three worries. The code runs in the user's browser with the user's session, and nobody reviewed it before it ran. To draw a chart the model needs numbers, so rows pass through the model, with the cost, the leakage and the chance of a figure quietly changed. And two runs of the same question give two designs.

So I asked a narrower question: what is the smallest thing an agent can safely hand over? In Drishti the answer is a Sutra, which is text in a grammar that has no place for a script, a style or an event handler.

The assistant reaches the platform through tools over the Model Context Protocol. There are nine of them. Some let it learn what exists: which tables and columns, which fragments of screens are available to assemble. One checks the description it wrote, and the checker answers with a code, a position and the names that were expected, so the assistant can repair exactly what was named. One publishes the checked description. Three more let it write a screen panel by panel while the page paints it as it goes.

The part I would put on a slide for a security reviewer is the separation of two paths. The control path carries names, shapes and Sutra text, a few kilobytes. The data path carries the rows, as large as the table is. The rows never pass through the model, because the description holds table names and the page reads the rows itself, as the signed-in user, through a data protocol. There is no arrow from the data to the assistant. That absence is the design.

A screen that can be checked before it runs is a screen whose figures can be explained afterwards. A standalone sample, with synthetic data and no model at all, lets you watch the mechanism.

## Banking risk as the first application

A platform needs a first customer, and mine is market risk. Banking risk is the first application, not the definition of the platform. But it taught me the most, so here is how one number is built.

Value at risk, the loss that is not exceeded on 99% of days, is usually described as a statistic. In Drishti it is built from vectors. An upstream batch values every live trade under each of 509 historical scenario days, the market moves of the last two years applied to today's market, and delivers for each trade its vector of 509 profit-and-loss numbers. Drishti adds vectors: the vector of any set of trades is the sum of its trades' vectors, element by element. Every measure is then read from that one vector. Nothing is stored except on request, and nothing is repriced.

That is why scope is free. The bank, a legal entity, a desk, a book, one trade, a rule such as every short euro position, or any union or difference of these: each is a sum of vectors, and each can be explained the same way.

A small example shows what "explained" means. Take ten scenarios and two positions in one book, and read the tail at 80% so that the second-worst day is the one that counts. Add the vectors, sort the book's days from worst to best, and the value at risk is 6 and the expected shortfall is 6.5. Then the components: the first position contributes 1.2632 and the second 4.7368, and together they make exactly 6, the value at risk. Every figure can be reproduced with a pencil, and a test checks it.

On the synthetic bank, built from the same machinery over thousands of invented trades, the one-day value at risk at 99% is 112,041,646, and the page can say which desks, which books and which trades make it up.

Two refinements are worth describing, because they show where I drew lines. The first is a smoothed tail point. The standard figure is the k-th worst day. With 509 scenarios at 99% that is the sixth worst. A smoothed figure instead takes a weighted average of the six worst days, with the deepest weights halving each step. Say the six worst losses are 100, 90, 80, 70, 60 and 50 in that order. The standard figure is 50 and the smoothed figure is 59.047619. It is never below the standard one. And it is never official: it is a choice of the view, never stored and never accepted as the measure of a limit. I wanted the option to exist because people ask for it, and I wanted it labelled because a figure that looks official and is not is worse than no figure.

The second is a parametric figure, from a normal distribution fitted to the same vector, shown as a cross-check beside the historical one. The gap between the two is a statement about the shape of the tail. On the synthetic bank the parametric value is 122,130,910, which makes the historical figure lower, by −8.3%. I had expected the opposite sign, since fat tails usually push the historical figure above the parametric one. Here the ten desks diversify the bank so that its worst days were milder than a normal with the same spread predicts. That is a result about invented data, not about any real bank, and I mention it because a platform that explains figures should also be willing to be surprised by them.

## A second field, to keep me honest

A framework claim is cheap if only one application ever runs on it.

So I built a second application in a field with no finance in it: genomics. Variants, samples, cohorts, genes and pathways. It is a module built from the public module kit alone, using only the kernel API and the plugin API, which is exactly what a third party would have. A conformance check enforces that it touches nothing else.

Its showcase is two screens over about 200,000 synthetic rows: a cohort of patients that points to one gene, and that gene's protein measured change by change and redesigned over eight rounds. Everything is invented, and every page says so. It is a research display, not a clinical one.

It shows that the same grammar, the same lake and the same explanation mechanism work in a second field without special cases. The two applications never mix in one installation, which I consider a feature.

## What is measured, and its limits

I like numbers that come with their conditions, so here they are with theirs.

Every figure below was measured on one developer workstation with 12 cores, 24 threads, 61 GB. Each is from a single run, with other work going on beside it. They show how the design behaves, not what a production cluster would do.

The first test asks what one server needs to answer a pivot, and a chart of it, over 10,000,000 synthetic trades. The Java heap was capped at 384 MB. The pivot took 941 ms cold and 582 ms warm, the median of three. The whole run peaked at 601 MB resident, DuckDB included. The charts are thinned on the server, so the browser never receives millions of points, and each answer says in words that it was thinned and how.

The second test is the grid in the browser libraries, run without a browser, over 1,000,000 synthetic rows. A scroll frame, the visible window at a random position with the text of every drawn cell, took 0.275 ms at the median and 0.642 ms for all but the slowest one frame in a hundred. The heap at the end was 313 MB.

Read these with their limits. One machine. One run. A local disk and a table that fits the cache after the first ask. Small numbers are mostly fixed costs. The extrapolations to larger data are straight lines through a few points, and I treat them as orders of magnitude. A cluster on one machine shares its threads, so it shows the cost of sharding and not its capacity. 

What I trust more than any timing is the parity kit. The kit does not measure speed; it measures sameness, and sameness is what lets me change a store without fearing for an answer.

## What is not built

A short list, said plainly, because a list of limits is the part of an article people most often leave out.

The Sutra painter is to become the only report painter. The names in the business intelligence part are not yet settled. The console, the web tier, is to run on the published client, and the first stable version of the interface for extending the platform is yet to be declared; until then names may still move.

On the risk side, some methods are not built: age-weighted and filtered methods, a method using the first and second order sensitivities, a statistical factor method, and liquidity and climate engines. The modules exist; no engine is registered behind them.

The maths library that sits under the quant work is a preview, not yet used by any product. Native libraries behind its functions, and a runtime for functions written in Python, are planned and not built.

And one of the generated-screen ideas is incomplete: today the sample hosts its own streams, and the Drishti server does not yet serve the three tools that stream a screen. I also have no benchmark of how well different models do the job, or how often a first draft passes the check. The sample is a way to look at the mechanism. It is not evidence about any model.

## A question for you

I started with a number that has no memory. I would like to hear where I am wrong.

So here is my question. Where would analytics that explain themselves help you most? And where would they get in the way: where does an explanation cost more than it is worth, or slow down the person who only needs the figure?

## References

Everything above is in repositories under one organisation, drishti-platform on GitHub: the platform and its console, the Rachana language, the Elements libraries, the lake library, the interface for extending the platform, the banking and genomics applications, the generated-screen sample and the maths preview. The decks that go with this article are in the drishti-publication repository; each derived number in them is footnoted.
