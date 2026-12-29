# Words and roles

## Words you need

| Word | Meaning |
|---|---|
| Organization | A club. It owns its tournaments, staff and sponsors. |
| Category (event) | One competition inside a tournament, such as Men's Singles. |
| Player | A person. The same person can play in many tournaments. |
| Registration (entry) | One player, or one doubles pair, in one category. One player in three categories has three entries. |
| Draw (bracket) | The plan of who plays whom. |
| Seed | A rank given to a strong player, so the best players do not meet early. |
| Bye | No opponent in the first round. The player goes to the next round without playing. |
| Pool | A small group where everyone plays everyone. |
| Knockout (elimination) | Lose and you are out. In double elimination, you are out after two losses. |
| Walkover | A player wins because the other side cannot play. The match never starts. |
| Retired | A player stops after the match has started. The other side wins. |
| Game and match | A game is usually played to 21 points. A match is usually the best of 3 games. |

## Roles and access

There are two levels. A **club role** is for the whole club. A **tournament role** is for one tournament only.

| Role | Level | In simple words |
|---|---|---|
| Club admin | Club | Runs the club. Manages every tournament, the staff and the club page. |
| Organizer | Club | Creates tournaments. Manages only the tournaments where they are on the team. |
| Owner, Organizer | Tournament | Runs one tournament. The person who creates it is the owner. |
| Scorekeeper | Tournament | Enters scores. |
| Check-in | Tournament | Marks players as arrived. |
| Volunteer with a PIN | Tournament | Has no account. Uses a court code to score on one court, **or** a PIN to do check-in, nothing else. |
| Player | None | Enters tournaments and sees their own entries. |
| Visitor | None | Is not signed in. Sees public pages only. |

**What each role can open**

✅ open and change · 👁 look only · ❌ no access

| Module | Club admin | Organizer | Scorekeeper | Check-in |
|---|---|---|---|---|
| Tournaments | ✅ | ✅ | 👁 | 👁 |
| Organization | ✅ | 👁 | ❌ | ❌ |
| Players | ✅ | 👁 | ❌ | ❌ |
| Event Center | ✅ | ✅ | 👁 | 👁 |
| Match Control, Planner | ✅ | ✅ | ❌ | ❌ |
| Live View | 👁 | 👁 | ❌ | ❌ |
| Check-in | ✅ | ✅ | ❌ | ✅ |
| Scoring | ✅ | ✅ | ✅ | ❌ |
| Brackets, Leaderboard | 👁 | 👁 | 👁 | 👁 |
| Categories, Courts, Registrations | ✅ | ✅ | ❌ | ❌ |
| Overlay Links, Tournament Settings | ✅ | ✅ | ❌ | ❌ |

For Organization and Players, "Organizer" means a club organizer. They can also ask to merge two players. For the other pages, it means an owner or organizer on that tournament's team. Everyone can open Overview, but it looks different for each role.

**Must always be true**

- One club never sees another club's private data.
- A hidden page stays closed, even if you type its address.
- When you remove a person, their access stops.

**Think of your own.** What if one person is a scorekeeper in one tournament and an organizer in another? What if their role changes while they have the page open?

> **If someone can see or do more than this table allows, do not open a public bug.** Use the [private report](https://github.com/courtmastr/courtmastr-feedback/security/advisories/new).

**Test cases:** [Clubs and roles](../test-cases/02-clubs-and-roles.md), ROLE-01 to ROLE-34.

---

[All modules](README.md) · [Overview](01-overview.md) →
