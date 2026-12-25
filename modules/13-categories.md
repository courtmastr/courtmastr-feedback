# Categories

**Why it is there.** Each category is its own small competition. This page takes it from entries to a finished draw.

![Categories page with one card for each category](images/categories.jpg)

**What you can do.** Add a category, rank players, make the draw, and follow the steps on the card. The main button on each card shows the next step. The card shows Bracket near the end, because that step means playing the matches. You make the draw first.

**The four formats**

| Format | How it works |
|---|---|
| Single Elimination | Lose once and you are out. |
| Double Elimination | You are out after two losses. |
| Round Robin | Everyone plays everyone. |
| Pool Play to Elimination | Small groups first. Then the best players go to a knockout. |

**Special things here**

- **Seeds**: rank the players yourself or let the app do it. If you give a taken rank, the other players move down. **Seeds** is in the ⋮ menu. It appears when seeding is on and the category has 4 approved entries.
- **From pools to knockout**: choose how many players go through. The app shows a preview and marks who is in and who is out. If players are equal, you decide or draw lots.
- **Levels**: after the pools, split players into groups such as A, B and C, so everyone keeps playing against players of similar strength.
- The card warns you about waiting entries, missing seeds and byes. For example, 5 players make a draw of 8 with 3 byes.

**Must always be true**

- A draw needs at least 2 approved entries.
- Every approved entry is in the draw exactly once. A rejected or withdrawn entry is not in it.
- After a match has started, or while the schedule is published, you cannot make that draw again.

**Edge cases we worry about**

- A new entry is approved, or a player withdraws, after the draw is made.
- The number of entries does not divide evenly into the pools.
- You try to go to the knockout before all pool matches are finished.
- You change the format after the draw exists.

**Test cases:** [Tournament setup](../test-cases/03-tournament-setup.md), SETUP-46 to SETUP-51. [Draws and schedule](../test-cases/06-draws-and-schedule.md), DRAW-01 to DRAW-41.

---

← [Leaderboard](12-leaderboard.md) · [All modules](README.md) · [Courts](14-courts.md) →
