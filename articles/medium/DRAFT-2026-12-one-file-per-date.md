<!-- Copyright (c) 2026 Ashutosh Sinha. Proprietary. All rights reserved. -->
<!-- DRAFT for the owner to edit and publish. Not published. Every claim below is in the Drishti operations guide (hot memory) and the stores guide. -->
# One file per date: keeping the newest data in memory without another cache

### Notes from building the hot tier of a risk platform in my spare time

Most of the questions I have watched people ask of risk data are about the last few business dates. Today against yesterday. This week against last week. Hardly anyone opens a date from last March, yet that date sits in the same table and is read by the same code.

Every system I have worked with answers this in one of two ways. Either everything is read from the store every time and the store is asked to be fast, or a cache is put in front, and the cache becomes a second place where the numbers live. The second way is quicker. It is also the one where a number on a screen can be different from the number in the lake, and nobody can say why.

This post describes a third way that I have been building and testing in my own time. I would like to hear where it breaks for you.

## The idea: the cache is a file, and the file is the date

For each table that people read, the newest business dates are kept as **one file per date**, an Arrow IPC file, and that file is **mapped into memory**. There are three tiers, and a date is in exactly one of them:

- **Resident**: the newest five dates the table holds. The file is mapped, every page is read once and, where the operating system allows it, locked in RAM.
- **Mapped**: the next dates, up to fifteen. The same file, mapped; the operating system keeps or drops its pages as it sees fit.
- **Cold**: everything older. There is no file. The answer is read through the lake.

A date moves between resident and mapped by changing the state of the same file. No bytes move. The window counts the dates a table actually holds, newest first, so a weekend or a holiday never takes a slot.

The part I care about most is that **a reader never says which tier answered**. A screen, a risk measure or a Python worker asks for a date and gets it. If the date is hot, it reads the mapped file. If not, it goes to the lake and gets the same numbers.

## Why a file and not a cache

Three reasons, all of them boring.

**The file is derived, never the source.** The lake stays the one place the data lives. A hot file is a copy that can be deleted at any time and rebuilt from the lake. The clean-up that removes old hot files is written so that it can only ever touch the hot folder: every delete goes through one function that resolves the real path and refuses anything outside it, and the server will not start if the hot folder is, holds or lies inside a lake root.

**It sits under every store.** The platform reads tables from Delta, Iceberg, PostgreSQL or Aerospike, and I wanted the choice of store to change where the bytes live and nothing else. The hot file has the same layout whatever the store underneath, so the tier above does not care. A parity kit holds each store's answers equal to the others', case by case, and I treat a difference between two stores as a defect, not a limit to document.

**It does not serve stale data without saying so.** Every read compares what the date's file was made from with what the table holds of that date, in the snapshot the node knows. If they differ, the file is not used: the read goes to the lake and the file is made again in the background, once, however many people ask. A check every fifteen minutes, and on a load signal, is there only for speed: it has the new file ready before somebody asks. If the store cannot be asked, the file is still served and marked as *unchecked since*, and the health goes to degraded after two missed checks.

A date that changes all the time gets little from this: after each change its first reads come from the lake.

## The detail that took longest: when is it safe to unmap?

A mapped file that is replaced while someone is reading it is a crash waiting for a busy morning. The rule I ended up with is that every request runs in a **reader scope**. A hot date read inside it is counted against the scope and given back when the request ends, and a streamed answer's scope ends with the stream. A replaced or deleted file is unmapped only after its last reader has left, never by a timer. So a long answer is never cut, and no page is read after it is unmapped.

It sounds obvious written down; a timer is the tempting alternative, and it cuts exactly the long answers that matter.

## What it does not do

- **Hot files belong to one node.** In a cluster each node warms, checks and cleans its own files. Nothing is shared or copied between nodes.
- **A table with deletes, a time-travel read or an in-memory lake reads cold, by design.** The reason is shown in words in the status.
- **It has not been through a long period of real use.** It is one person's work, the data in every test and demo is synthetic, and I would not claim more than the tests show.

## The question I cannot answer alone

Five resident dates and fifteen in the window are the defaults I started from, not a finding. I suspect the right numbers are different for a credit desk, an operations team and a regulator's reporting run.

If you run something like this: how do you decide how many dates deserve to be hot, and do you let the data answer it, or does somebody pick a number and live with it?
