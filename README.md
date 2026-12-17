# The One Reply That Ends Any Group-Chat Argument

`main.py` writes one message (16 words, within the 25-word limit) to
`/output/entry.txt`:

> Pause. Whoever types next has to host, pay, and pretend this was their idea all along.

## Why this line

Most argument-ending lines merely observe that the argument is silly,
which invites one more reply agreeing that it is silly. This one changes
the incentives instead: the next message is no longer free. Typing again
means volunteering to host, to pay, and to retroactively own the whole
plan — three jobs nobody in a heated group chat wants. The cheapest move
for everyone is silence, so the thread actually stops.

It is also built for the way these arguments really happen: plans for
dinners, trips, and holidays, where hosting and paying are exactly what
everyone is quietly trying to avoid being volunteered for. The deadpan
"Pause." opens like an official ruling, and "all along" lands the twist
that the loser does not just pay — they have to act pleased about it.

## Run

```sh
python3 main.py   # writes /output/entry.txt (falls back to ./output/ locally)
```
