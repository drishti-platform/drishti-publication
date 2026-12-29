<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->
<!-- DRAFT for the owner to edit and publish. Not published. Add the article link before posting. -->
Most questions asked of risk data are about the last few business dates, yet they are answered from the same place as last March.

In my spare time I have been testing a small design for that: the newest dates of a table are kept as one Arrow file per date, mapped into memory. The newest five are resident, the next ten are mapped, everything older is read through the lake. The reader never says which tier answered.

The file is a copy, never the source. It can be deleted and rebuilt from the lake, and the clean-up is written so that it can only touch the hot folder. The same file layout sits under the Delta, Iceberg, PostgreSQL and Aerospike stores, so changing the store changes where the bytes live and nothing else.

The limits are real. The files belong to one node, a table with deletes reads cold, it is one person's work, and all the data is synthetic.

How do you decide how many dates deserve to be hot: let the data answer it, or pick a number and live with it?

#RiskTechnology #DataEngineering #SoftwareArchitecture
