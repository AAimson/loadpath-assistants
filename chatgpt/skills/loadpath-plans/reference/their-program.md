# A program they already have

For a lifter who brings a program from somewhere else: a screenshot or photo, pasted text, a
spreadsheet, a PDF, or a Strong or Hevy export, and wants it in Loadpath. For a verdict on
it, use the roast-my-program skill.

## Read it

1. Write down what it says: each day, its lifts in order, sets × reps, supersets, rest,
   weights, and how it progresses. Read every page or image before you start.
2. **Never fill a gap silently.** A blurred number, a cut-off day or an abbreviation you
   aren't sure of ("SA row", "BSS") is a question. Ask about all of them in one message. If
   only one or two small things are unclear, make your best guess and say what you guessed.
3. For a program sold or written by someone else, move the lifter's own copy for their own
   use. Don't fill in the parts they don't have.

### A Strong or Hevy export

These are logs of what was done, not plans. Read them with code and a CSV parser.

| | Strong | Hevy |
|---|---|---|
| Workout | `Workout Name` or `Workout` | `title` |
| Date | `Date` | `start_time`, such as "5 Nov 2026, 18:05"; the month may be in another language |
| Lift | `Exercise Name` or `Exercise` | `exercise_title` |
| Set | `Set Order` or `Set` | `set_type` |
| Not working sets | `W` (warm-up), `Rest Timer`, `Note` | `warmup` |
| Drop, failure | `D`, `F` | `dropset`, `failure` |
| Weight | `Weight`, `Weight (kg)` or `Weight (lb)` | `weight_kg` or `weight_lbs` |
| Superset | not in the file | `superset_id` |

Column names can differ in their capitals, and a Strong file may use `;` between fields and
a comma for decimals. A plain `Weight` column has no unit: ask.

To find the plan in it: take the last four to six weeks, group sessions by workout name, and
for each keep the lifts done in at least half of them, in their usual order, with the usual
number of working sets and the usual reps (a spread such as 8, 10, 9 is a range, 8 to 10).
Take days a week from the dates. Show that plan and ask whether it is right before you build
the link, since it is your reading of their history. With no clear pattern, say so and ask
how they train.

## Move it into Loadpath

Keep their program: same days, lifts, order, sets and reps. Then follow SKILL.md steps 2 to 5.

- Find each lift in `lifts.md`, by **Name** or **Also called**. Where the nearest one is a
  different lift (another machine, grip or angle), say so rather than swap it quietly. If
  nothing fits, keep their name; Loadpath asks them to match or create it.
- Turn their way of progressing into a `rule`. If the program has none, use a rep range or
  `linear` as SKILL.md says, and tell them.
- `weight` is the exception to leaving weights out: if they are new to Loadpath and gave
  their current working weights, put them in with the right `unit`, since the app has no
  history to start from. Not on `percent` lifts. For a pair of dumbbells it is the weight of
  one.
- Loadpath plans can't hold RPE or RIR targets, tempo, velocity, or written notes on a lift.
  Choose the nearest sets and reps, and **list what didn't carry over**. Never drop
  something without saying so.

Don't improve it unasked. If something looks wrong, offer: "Want me to check it as well?"
