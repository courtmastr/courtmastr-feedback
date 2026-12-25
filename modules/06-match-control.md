# Match Control

**Why it is there.** The organizer runs match day from this screen. It answers: who plays now, on which court, and who is next?

**Before you start.** The draw is made, the times are published, players are checked in, and the tournament is **Live**.

![Match Control with seven numbered parts](images/match-control.jpg)

1. Totals for the day.
2. **Auto-assign**: the app fills free courts by itself.
3. One card for each court.
4. Score a match, or type its final score.
5. **Ready Queue**: matches that wait for a court.
6. **Publish schedule**.
7. Opens the [Planner](07-planner.md).

**What you can do.** Assign a match, call the players, start it, move it off the court, type a final score, or end it early.

**Special things here**

- The queue tells you **why** a match cannot start. For example, the match needs a published time, or a player is still playing on another court.
- You can put the next match "on deck" while the court is still busy.
- Sometimes an organizer can skip a rest or check-in block with **Override**. They must give a reason.
- When you take a match off a court, you choose to keep or clear its score.
- Alerts tell you about free courts, long matches and long waits.

**Must always be true**

- One court has only one match in play.
- One player is never on two courts at the same time, even in different categories.
- When a match finishes, the court is free and the draw shows the winner.

**Edge cases we worry about**

- Two organizers assign a match to the same court at the same second.
- A player finishes one match and their next match is due now.
- A player leaves after the match is called.
- Auto-assign is on while you also assign matches yourself.
- A court is closed for maintenance when its next match is waiting.

**Think of your own.** Pick one busy player who is in three categories. Try to break their day.

**Test cases:** [Match control](../test-cases/07-match-control.md), CTRL-01 to CTRL-38.

---

← [Event Center](05-event-center.md) · [All modules](README.md) · [Planner](07-planner.md) →
