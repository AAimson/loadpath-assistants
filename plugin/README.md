# Loadpath

Ask Claude for a workout or a program and get a link that opens it in
[Loadpath](https://getloadpath.com), the iPhone strength training app.

Claude writes the plan in Loadpath's own format: lifts by the names in Loadpath's library,
sets and reps, and progression Loadpath runs for you: adding weight when every rep lands,
rep ranges, 5/3/1 training maxes and GZCLP tiers. Weights come from your own history in the
app, so the plan works for any lifter.

Already have a program? Send a screenshot, the text, a spreadsheet, or a Strong or Hevy export,
and get it as a Loadpath link. Ask for a roast to hear what's wrong with it first.

You can also share a plan's link from Loadpath and ask for a change, or share your training
log and ask how it's going.

The link opens the plan as a preview in Loadpath 2.7 or later, and nothing is saved until
you tap Save. Without the app, it opens a page that shows the plan and how to get Loadpath.
Claude needs code execution to build the link; without it, Claude gives the plan as text
to paste into Train → + → Import from Text.

## Try it

- "Build me a 3-day full-body beginner plan for Loadpath."
- "Make a 4-week 5/3/1 program with a deload week, in pounds, for Loadpath."
- "Give me a 30-minute dumbbell workout I can open in Loadpath."
- "Here's a screenshot of my program. Put it in Loadpath."
- "Roast my lifting program." (This works for any program, in Loadpath or not.)
- "Here's my Loadpath program's link. Swap back squats for leg press." (Share as Link on the
  program or workout in the app.)
- "Here's my Loadpath log. What has stalled, and what should I change?" (Settings → Data →
  Share with an AI Assistant, or Export CSV in Loadpath 2.12 or later.)

## Your data

The plugin is instructions only: it has no server and collects nothing. The plan is held in
the link itself, after the `#`, which a browser never sends, so the plan doesn't reach
Loadpath's server. If you open the link without the app, the page reads the plan in your
browser. A program, training log or CSV goes to Claude only if you share it in your chat, and
the plugin sends it nowhere else. See the [privacy policy](https://getloadpath.com/privacy).

## If something doesn't work

- **The link opens a web page on your iPhone:** tap Open in Loadpath on that page.
- **Loadpath can't open the plan:** update to Loadpath 2.7 or later. If it still won't open,
  ask Claude for the plan's JSON and paste it into Train → + → Import from Text.
- **Claude gives text instead of a link:** turn on code execution, or paste the text the same way.

For anything else, including a security or privacy concern, email support@getloadpath.com
or see [Support](https://getloadpath.com/support).
