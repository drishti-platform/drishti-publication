<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->
From Gen AI to Gen UI: let the agent describe the screen, not write it.

Gen AI usually hands you text or code. In risk, that is a problem: someone has to review the code, and the model needs your rows to draw a chart.

In my own time I have been testing a smaller hand-over. The model writes a short YAML description of the dashboard. A checker validates it against a grammar and a catalogue of reviewed parts, and the page draws it. No generated code runs, and rows never pass through the model.

The same grammar now draws the screens of the platform I am building, including its BI product, Drishti Rūpaka.

The limits are real. It is one person's work, the sample uses synthetic data only, and I have not measured answer quality across models.

The article walks through the design, streaming, live data and what is not built yet: https://medium.com/@ajsinha/let-the-agent-describe-the-screen-not-write-it-32cd1746ce3e

Decks and notes: https://github.com/drishti-platform/drishti-publication

Where would you draw the line on what an agent may produce for your users?

#GenerativeUI #RiskTechnology #SoftwareArchitecture
