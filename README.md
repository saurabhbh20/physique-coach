# physique-coach

An agent skill that interviews you, then builds a training and food plan that fits your body, schedule, food and budget.

- 58 questions, asked a section at a time
- A chart of 12 numbered, animated body shapes: pick where you are and where you want to be
- Training plans that keep your preferred split and fix its gaps
- Menus with checked calorie and protein totals
- Weekly check-ins and clear rules for adjusting

## Install

```bash
npx skills add saurabhbh20/physique-coach
```

Then ask something like "help me build muscle, I can train 4 days a week".

## What's inside

| File | Purpose |
|---|---|
| `SKILL.md` | How the coach works |
| `references/` | Questions, training guide, food guide |
| `assets/body-chart.html` | The body chart; open it in any browser |
| `scripts/targets.py` | Calorie and protein calculator (Python 3, nothing to install) |

## Please note

This gives general fitness guidance, not medical advice. See a doctor or physio about symptoms, injuries or medical conditions. Keep your own answers and plan out of public repos.

## License

MIT
