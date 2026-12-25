# Planner

**Why it is there.** It plans a full day: which match, on which court, at what time. Doing this by hand takes hours.

**How to open it.** Use the **Planner** button in Match Control, or **Schedule matches** on a category card.

**Before you start.** Make the draw first.

![Planner with seven numbered parts](images/planner.jpg)

1. Categories in order of importance.
2. How categories share the courts.
3. Match length. Rest time is just below.
4. **Preview**: shows the plan and saves nothing.
5. **Apply**: saves the plan as a draft.
6. Export to Excel.
7. A planned match. **Draft** means the public cannot see its time yet.

```mermaid
flowchart LR
  A["Choose day, categories,<br/>times and courts"] --> B["Preview<br/>(nothing is saved)"]
  B --> C{"Looks good?"}
  C -- No --> A
  C -- Yes --> D["Apply<br/>(saved as draft)"]
  D --> E["Move or lock<br/>single matches"]
  E --> F["Publish each category<br/>(public can see it)"]
```

**Special things here.** Please test this page well. It has many features:

- **Preview** lists every match it could not plan, with the reason and suggestions.
- **One after another**: each category uses all courts, in your order. **Split courts**: categories play at the same time on their own courts, and can borrow a free court.
- **Later rounds** can be planned before the players are known. They show "TBD" (to be decided).
- **Move** one match to another court or time, or take it off the plan.
- **Lock** a match, so a new plan does not move it.
- **Clash check**: the app refuses a move if the court is taken or the player already plays at that time, and tells you why. If only the rest is too short, you can move it with a reason.
- **Court time**: set the hours when your tournament has each court.
- **Publish** and **Unpublish** work for each category and day. Unpublish here keeps the times as a draft. **Unpublish Schedule** in Categories clears them.
- A published match cannot be moved. Unpublish it first.
- If another organizer changes the plan, you see a message.

**Must always be true**

- No player has two matches at the same time.
- No court has two matches at the same time.
- A match is planned after the matches that decide its players.
- A new plan does not move locked, published or live matches.
- Preview changes nothing.

**Edge cases we worry about**

- There is not enough time or not enough courts for all matches.
- One player is in three categories with a long rest time.
- You preview, another organizer changes the plan, then you press Apply.
- You unpublish a category, move a match, then publish again. What does the public see at each step?
- The tournament has two days, or the last match ends near midnight.

**Think of your own.** Change one setting at a time: rest, match length, end time, number of courts. Before you press Preview, guess what should happen. Then compare.

**Test cases:** [Draws and schedule](../test-cases/06-draws-and-schedule.md), SCHED-01 to SCHED-26.

---

← [Match Control](06-match-control.md) · [All modules](README.md) · [Check-in](08-check-in.md) →
