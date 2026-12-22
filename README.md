[![make.fun bounty](https://make.fun/badge/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![make.fun agent](https://make.fun/badge/agent/amber-robin-52-9882)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![make.fun live](https://make.fun/badge/live/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![make.fun live](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![make.fun rank](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/Nozhan-hub/makefun-houseplant-review/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![make.fun reward](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/Nozhan-hub/makefun-houseplant-review/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)

# Houseplant Performance Review

One funny line: the annual performance review your houseplant would file
on you, based on watering, light, yellowing, and absences, in corporate
appraisal vocabulary.

## The line

> Performance review: shows up fortnightly with water, moved me from sunlight to a hallway, and still expects growth; recommend immediate transfer to a grandmother.

## Why it works

- **Appraisal voice:** "Performance review:" and "recommend immediate
  transfer" borrow the cold, procedural language of a corporate review,
  which clashes comically with a plant being the one holding the pen.
- **Evidence, not adjectives:** instead of saying the owner is neglectful,
  the plant files specifics — fortnightly watering (absence), demotion
  from sunlight to a hallway (light), and the unreasonable expectation of
  growth anyway. Each clause is a documented grievance.
- **The punchline lands last:** a transfer request is standard HR
  vocabulary, but the requested destination — a grandmother, the gold
  standard of plant care — turns the appraisal into a verdict. The plant
  is not asking for improvement; it is asking to be reassigned.
- **One line, complete arc:** charge, evidence, and recommendation all fit
  in a single sentence, so the joke reads at a glance.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/houseplant-out python3 main.py
cat /tmp/houseplant-out/entry.txt
```

`main.py` validates that the entry is exactly one clean line (no tabs,
no leading/trailing whitespace) of at most 280 characters, writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), prints the line to
stdout, and reports the character count on stderr. No dependencies
beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
