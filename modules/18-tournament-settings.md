# Tournament Settings

**Why it is there.** The rules of the tournament. A change here changes how other pages work.

| Tab | What you set | Where to check it |
|---|---|---|
| General | Name, place, dates, closing date for entries, rest time, match length | Event Center, public page, Match Control |
| Scoring | Points in a game, number of games, ranking rules | Scoring, Leaderboard |
| Registration | If players can enter by themselves, need approval, check themselves in, or must be checked in before a match | Registrations, Check-in, Match Control |
| Public page | Logo and sponsors | Public page |
| Access | Court codes, the check-in PIN, and the team | Sign in as that person, or use the PIN |

**Special things here**

- One category can have its own scoring. For example, singles to 21 and doubles to 15.
- Pool matches can have different scoring from the knockout.
- The scoring rules **lock** before play starts, so nobody can change them in the middle.
- The check-in PIN is shown once. A new PIN stops the old one.
- Each court has its own code for scorers. **New codes** replaces all of them.
- At the top, **Move to …** takes the tournament to the next state.
- The **Save changes** bar tells you which parts are not saved.

**Must always be true**

- A change is saved only after you press **Save changes**. On the Access tab, generating a PIN and changing the team work at once.
- A new PIN or new court codes sign out volunteers who used the old ones.

**Edge cases we worry about**

- You change two tabs, then leave without saving.
- Two organizers change settings at the same time.
- The rest time is 0, or longer than the day.
- Entries close today. Can a player still enter tonight?

**Think of your own.** Change one setting. Then go to the page in the "Where to check it" column and see if it really changed.

**Test cases:** [Tournament setup](../test-cases/03-tournament-setup.md), SETUP-19 to SETUP-45 and SETUP-75.

---

← [Overlay Links](17-overlay-links.md) · [All modules](README.md) · [League](19-league.md) →
