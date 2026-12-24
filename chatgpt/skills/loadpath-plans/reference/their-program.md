# A program they already have

For a lifter who brings a program from somewhere else: a screenshot or photo, pasted text, a
spreadsheet, a PDF, or a Strong or Hevy export. They want it moved into Loadpath, a verdict
on it ("roast my program"), or both.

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

## Roast it

They asked for blunt, so be blunt and funny about **the program, never the person**: not
their body, strength, age or how long they've trained. If they didn't ask for a roast, give
the same review in a plain voice.

Every criticism has to point at something in the program, with its numbers. Check:

- **Balance:** weekly hard sets for each muscle, and pulling against pressing. Count them with
  code or a table, not by feel. What is missing altogether?
- **Too much or too little:** sets per muscle against `programming.md`, and lifts that repeat
  each other on the same day.
- **Progress:** does it say when to add weight or reps? "3 × 10" with nothing else doesn't.
- **Order and recovery:** heavy lifts after isolation work, or the same muscles hard on days
  in a row.
- **Time:** the length from `programming.md`'s sum, against the time they have.
- **Fit:** the goal, experience and days they told you about.

Be fair:

- `programming.md` holds common defaults, not laws. Something unusual that serves a purpose
  (a specialization block, a peaking phase, a known program run as written) isn't a mistake.
  If you can't tell, ask what it's for.
- If it is a good program, say so. Don't invent faults to fill the list.
- Judge the part you were shown. If they sent one day, don't criticise the missing legs.
- If they mention pain or an injury, drop the jokes for that part and follow
  `programming.md`.

Reply in this order, and keep it short enough to share:

1. A one-line verdict and a score out of 10.
2. What it gets right: one or two things.
3. The worst problems, three at most, worst first, each with its numbers and its fix.
4. The better version, changing only what fixes those problems: list the changes, then give
   the Loadpath link. If the program needs no fixing, link it as it is.
