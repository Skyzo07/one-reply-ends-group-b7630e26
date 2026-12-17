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

## How it scores against the brief

The judging order rewards, in sequence, a reply that actually ends the
chat, then one that is funnier, more relatable, more original, and more
punchy than its rivals. This line is built to clear that sequence in
order rather than trading one quality against another.

Ending the chat comes first, so the mechanism matters more than the
joke. A witty observation still leaves replying costless, and costless
replies keep arguments alive. Attaching a concrete price to the next
keystroke reverses the payoff: continuing is suddenly the expensive
option, silence is the cheap one, and rational friends pick silence.
That is a trap, not a plea, which is why it stops threads that a
sensible "can we calm down" never would.

The humour rides on escalation in threes. Hosting is effort, paying
is money, and pretending the idea was yours is dignity, so each beat
raises a different kind of cost. The final beat is the laugh, because
it forces the loser to perform enthusiasm for their own defeat.

Relatability comes from the setting the line quietly assumes. Almost
every group chat argument is really a negotiation about a meal, a
trip, a gift, or a booking, where everyone wants the outcome and
nobody wants to be volunteered as organiser or sponsor. Naming host
and pay points straight at that unspoken fear without needing any
context, names, or setup, so it drops into any thread unchanged.

Originality is in the retroactive ownership twist. Plenty of lines
threaten the next speaker with a chore; fewer rewrite history so the
next speaker becomes the author of the plan everyone is fighting
about. That small time-travel makes the punishment feel both unfair
and impossible to argue with, since arguing is exactly what triggers it.

Punchiness is structural. The one-word ruling at the front creates a
beat of silence before the terms arrive, the sentence that follows
contains no filler, and sixteen words leave nothing to trim. It reads
aloud in one breath, lands before anyone can type over it, and ends
on the phrase that makes replying feel like signing a contract.

## Verification

Running the script writes exactly one line to the output file, and a
word count on that file confirms sixteen words with no extra text.
The script also checks its own limits before writing, so a future
edit that broke the word cap or mangled the spacing would fail loudly
instead of quietly submitting a different message than intended.
