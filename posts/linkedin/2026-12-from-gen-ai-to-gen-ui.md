<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->
From Gen AI to Gen UI: let the agent describe the screen, not write it.

A generated dashboard is a nice demo. But in risk work people usually need more than that: open a record, explain a breach, send it to a second person. Can a model build that safely?

In my own time I have been working on one approach.

• Today: a model writes a short description of a dashboard, a checker validates it, and the page draws it. Rows never pass through the model, and a generated view stays private until a second person approves it.

• Next, designed and being built, not yet available: whole applications, with pages, forms, workflows, editable grids that write back under the server's rules, what-if tools and live data.

• A ladder of three rungs: the description first, composed web components second, and custom code in a sandbox only as a last resort, off by default.

• MCP goes deeper: discover, check and repair today; preview, inspect, drive, test and promote on the roadmap.

• The result is meant to be a versioned, reviewable artifact that runs without AI.

The limits are real. It is one person's work, the sample uses synthetic data only, and I have not measured answer quality across models.

The article covers what works, what does not yet, and the security design: [link to the article]

What would you want to see before approving an application a model had drafted?

#GenerativeUI #RiskTechnology #SoftwareArchitecture
