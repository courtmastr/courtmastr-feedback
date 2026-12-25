# League

**Why it is there.** A league is for a regular club night, not a one-day tournament. Players meet many times, change partners, and collect results over a season.

**How to open it.** In Tournaments, use **New league**. For a league, the sidebar shows **League** under Day of.

**How it is different.** A league has no categories, registrations or brackets. It has players, sessions and one season table.

- A **session** is one club night.
- The **lineup** is the list of people who play that night, in groups of four. **Lock** means the groups are fixed.

**Before you start.** Add players and courts, and move the league to **Live** in Match Control.

```mermaid
flowchart LR
  A["Add players"] --> B["New session"]
  B --> C["Mark who is present"]
  C --> D["Check groups of four,<br/>lock the lineup"]
  D --> E["Publish onto courts"]
  E --> F["Score"]
  F --> G["Close the session"]
  G --> H["Season table changes"]
  H --> B
```

**Special things here**

- Each player gets their own result, even though they play doubles.
- A closed session can be opened again, but you must give a reason.

**Must always be true**

- The season table counts closed sessions only.
- A person who is marked absent is not sent to a court.

**Edge cases we worry about**

- The number of players present is 4, 5, 6, 7 or 9.
- A player arrives late, or leaves after the lineup is locked.
- You try to close a session while a match is on court.
- You reopen an old session and change a score.

**Test cases:** [Leagues](../test-cases/11-leagues.md), LEAGUE-01 to LEAGUE-36.

---

← [Tournament Settings](18-tournament-settings.md) · [All modules](README.md) · [How to find your own edge cases](20-find-your-own-edge-cases.md) →
