# physique-coach

**A skill that turns Claude and other AI agents into a coach that asks before it plans.** It interviews you about your body, health, training, food, budget and habits, then builds a workout and food plan you can actually follow.

![Twelve numbered male body shapes, from very thin to very heavy, with a short description under each](assets/body-chart-men.jpg)

**Pick two numbers: where you are, and where you want to be.** The skill also includes an animated version you can click: download [`assets/body-chart.html`](assets/body-chart.html) and open it in a browser.

<details>
<summary>See the female chart</summary>

![Twelve numbered female body shapes, from very thin to very heavy, with a short description under each](assets/body-chart-women.jpg)

</details>

## Install

```bash
npx skills add saurabhbh20/physique-coach
```

Then ask your agent:

> Help me build muscle. I can train 4 days a week.

## Why not just ask for a workout plan?

Ask an AI for a plan and you often get a generic one straight away. This skill makes it do the work a good coach does first:

- **Asks up to 58 questions**, a section at a time, and skips what you've already said
- **Checks for health warning signs** before suggesting hard training
- **Keeps your favourite split** and fixes its gaps
- **Uses the food you already cook**, within your budget, including vegetarian days
- **Adds up the menu with a calculator** instead of guessing
- **Adjusts the plan** from your weight, waist and lifts at each check-in

## Example

An illustration, shortened:

> **You:** I'm a 3 and want to be a 6. 5 days a week, full gym. I like push/pull/legs and I'm vegetarian on Tuesdays.
>
> **Coach:** You're starting slim with some belly fat, so we'll gain slowly and keep your waist steady. I kept your split and added light leg work on Friday, so legs get trained twice. Here's your week, with a separate Tuesday menu...

You get a weekly table, exercises with sets, reps and starting weights, 12 weeks of progression with easy weeks, a menu with checked totals, and clear rules for what to change when progress stalls.

## What's inside

| File | Purpose |
|---|---|
| [`SKILL.md`](SKILL.md) | How the coach works |
| [`references/intake-questions.md`](references/intake-questions.md) | The 58 questions |
| [`references/training.md`](references/training.md) | Splits, sets, progression, pain workarounds |
| [`references/nutrition.md`](references/nutrition.md) | Targets, menus, supplements, common problems |
| [`assets/body-chart.html`](assets/body-chart.html) | The animated body chart |
| [`assets/body-chart-men.jpg`](assets/body-chart-men.jpg), [`body-chart-women.jpg`](assets/body-chart-women.jpg) | Still versions of the chart |
| [`scripts/targets.py`](scripts/targets.py) | Calorie and protein calculator (Python 3, nothing to install) |

## Help improve it

Tried it? [Open an issue](https://github.com/saurabhbh20/physique-coach/issues) and say which question was confusing or what the plan got wrong. Good first contributions: menus for other cuisines, home-gym plans and translations. Please leave out personal health details, because issues are public.

If it helped you, a star helps other people find it.

## Please note

The body chart pictures were made with AI and don't show real people.

This is general fitness guidance, not medical advice. See a doctor or physio about symptoms, injuries or medical conditions.

## License

[MIT](LICENSE)
