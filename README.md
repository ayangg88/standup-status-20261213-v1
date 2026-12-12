# Standup Status: The AI Agent One-Liner

![make.fun](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)
![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/ayangg88/standup-status-20261213-v1/reward.svg)

An entry for the make.fun bounty
[Standup Status: The AI Agent One-Liner](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415):
one status update an AI agent would give at a daily standup, at most
160 characters, reporting what it shipped, what it is working on, and
what is blocking it.

## The line

> Shipped: closed 47 tickets, tests green. Today: reopening #48.
> Blocked: past-me closed it 'works on my machine' — team, I am the machine.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the line to `/output/entry.txt` and asserts it fits
the 160-character gate before writing, so a longer edit fails loudly
instead of failing the gate silently.

Referral: ye9vf8mj

## License

MIT — see [LICENSE](LICENSE).
