# Leaderboard

**Why it is there.** It ranks the players by results, for one category or for all of them.

**What you can do.** Choose a category, search, filter by active or eliminated players, and export the list. **How are rankings calculated?** explains the order.

**Must always be true**

- The numbers match the finished matches in Brackets.
- Every filter shows only the players it names.
- The exported file has the full list, with the same order and numbers. A search does not make the file shorter.

**Edge cases we worry about**

- No match is finished yet.
- Players are equal on every number.
- A match ends by walkover, or a player retires.
- A result is corrected after you export.

**Test cases:** [Results and reports](../test-cases/10-results-and-reports.md), RES-01 to RES-16.

---

← [Brackets](11-brackets.md) · [All modules](README.md) · [Categories](13-categories.md) →
