# Offline evidence notebook

A small Python3.10+ command-line tool that turns a local JSON note into a print-friendly HTML evidence table. It separates what was stated, what was inferred and what remains unresolved. The generated HTML has no scripts, remote assets, forms, tracking or network requests. It can be opened from disk without starting a server.

I maintain Brellick and prepared this independent educational tool with AI assistance. The public [Brellick daily player mystery rules and feedback guide](https://brellick.com/how-to-play) supplies context for six-row practice notes. This repository is newly authored standalone software; it contains no private game engine, player database, real edition clues, answers or user telemetry. It does not read or modify a game's progress, rankings or storage.

## Run it

Download the files together and use a terminal in that directory:

```text
python notebook.py example.json my-notes.html
python -m unittest -v test_notebook.py
```

Open `my-notes.html` in a browser and use the ordinary print dialog if desired. No packages need to be installed. The output path must not already exist; choose a new filename for each export. The program also refuses to use the input file as its output path. Its purpose is to preserve a small reviewed note, not to overwrite other documents.

`example.json` is entirely fictional. Its date is an edition label for demonstrating the file format, not a claim that a real puzzle had that content. Two rows are supplied, labelled attempts one and three. Attempt two is intentionally absent: the tool does not invent an observation merely to fill a six-row layout.

## Input contract

The JSON object has exactly four top-level fields: `edition`, `mode`, `observations`, and `reflection`. Edition is a canonical calendar date in `YYYY-MM-DD` form. Mode is `daily` or `practice`. These are labels you supply; the program does not verify that an edition exists, determine which puzzle is official today or authenticate a result.

Observations is a list of zero through six objects. Each row contains exactly `attempt`, `stated`, `inferred`, and `unresolved`. Attempt is an integer from one through six, and row labels must increase without duplicates. Boolean values are rejected as attempt labels even though Python treats booleans as an integer subtype. Sparse rows are allowed and are not renumbered.

Each of the three note strings permits up to300Unicode characters; reflection permits up to800. NUL is rejected. These are character limits, not byte limits or claims about every possible writing system. Unknown keys and missing fields are rejected so an accidentally added input cannot silently disappear from the export.

## What the renderer checks

Notes are escaped as text before entering the HTML. A literal script tag stays readable as a note; it is not executed. Newlines become line breaks, and long values wrap inside the table. There is no automatic URL conversion. Entered links remain ordinary text, which keeps the generated file independent of remote websites.

The tests check invalid dates, shape and length boundaries, missing fields, duplicate attempts, Boolean labels, sparse rows, Unicode preservation and escaping. They also check that the generated document contains no active network elements. Passing these finite checks is not an audit of every browser, printer, arbitrary Unicode input or downstream document editor. Physical printing and assistive-technology testing have not been performed.

## Keep the spoiler boundary

Stated means an observation the clue or a defined feedback field actually supplied. Inferred means an explanation you are considering. Unresolved means the current evidence has not settled the question. The labels organise a reflection; the program cannot decide whether a note is true or identify an unsupported assumption automatically.

Review completed notes before sharing them. The tool cannot recognise or remove player identities from arbitrary text, so it makes no promise of automatic spoiler redaction. Sharing a blank template is a different action from publishing a completed candidate list. This export is a private notebook, not a public result/share card.

## Licence and scope

The newly authored source, tests and example are MIT licensed. The licence does not grant rights to another game's content or trademarks. Brellick is independent and unaffiliated with the NFL or its teams. No research, classroom, conference or measured-performance claim is made for this resource.
