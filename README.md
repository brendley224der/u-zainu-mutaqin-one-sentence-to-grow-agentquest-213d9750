# One Sentence to Grow AgentQuest

Entry for the make.fun bounty
[One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

`main.py` (pure Python standard library, no input, no network) writes one
sentence to `/output/entry.txt`:

> Make every badge a streak badge that visibly levels up after 7, 30, and 90
> consecutive daily check-ins, so holders check in every day to reach the
> next tier and mint a new badge whenever they want a fresh streak to climb.

## Why this sentence

- **One concrete, buildable step:** turn each badge into a streak badge with
  visible tiers at 7, 30, and 90 consecutive daily check-ins — a change to
  the badge and the check-in flow, not a new product.
- **How it moves the numbers:** the visible next tier is the reason to check
  in every single day, and a new badge starts a fresh streak to climb, which
  is the reason to mint again.
- **One reading:** a single idea carried through — streak tiers on badges —
  with no jargon and no hype.

## Revision history

- Draft 1 proposed a weekly badge streak that upgrades badge art for
  consecutive check-ins. On a second thought it was too vague: "weekly" and
  "upgrades art" name no buildable step with exact thresholds, and the reason
  to mint again was weak.
- Final version names exact thresholds (7, 30, 90 days), a visible leveling
  mechanism, and a clear mint driver (a fresh streak to climb).

## Run

```sh
python3 main.py   # writes /output/entry.txt (221 characters, inside the 1-240 gate)
```

## License

MIT — see `LICENSE`.
