# Brackets

**Why it is there.** It shows the draw: who plays whom, who won, and who goes to the next round.

![Bracket for Men's Singles](images/brackets.jpg)

**What you can do.** Choose a category and look. You cannot change anything here. You make the draw in [Categories](13-categories.md).

**Special things here**

- The draw updates while matches are played.
- "Winner of Semi 1" means that match is not finished.
- Pool categories have two parts: **Pool Play** with the points table, and **Bracket** for the knockout.
- If a category is split into levels, you choose the level too.

**Must always be true**

- The winner moves to the correct place in the next round.
- In a single elimination draw, seeds 1 and 2 can meet only in the final.
- A bye never looks like a match that someone must play.

**Edge cases we worry about**

- 3, 5, 9 or 17 entries. These need byes.
- Double elimination: a player loses once and still wins the event.
- Two or three players have equal results in a pool.
- Very long names, on a phone.

**Test cases:** [Draws and schedule](../test-cases/06-draws-and-schedule.md), DRAW-08 to DRAW-21 and DRAW-27 to DRAW-40.

---

← [Scoring](10-scoring.md) · [All modules](README.md) · [Leaderboard](12-leaderboard.md) →
