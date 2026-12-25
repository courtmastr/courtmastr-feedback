# Tournaments

**Why it is there.** The list of the club's tournaments, and the place to create a new one.

**What you can do.** Create a tournament in four steps: basic information, categories, courts, settings. You can also start a [league](19-league.md).

**Must always be true**

- A draft is never visible to the public.
- A live tournament cannot be deleted.

**Edge cases we worry about**

- You go back a step while you create a tournament. Is everything you typed still there?
- The internet stops while you create. You must not get two tournaments.
- The end date is before the start date, or entries close after the tournament starts.
- Two tournaments have the same name.

**Test cases:** [Tournament setup](../test-cases/03-tournament-setup.md), SETUP-01 to SETUP-15 and SETUP-72 to SETUP-74.

---

← [Overview](01-overview.md) · [All modules](README.md) · [Organization](03-organization.md) →
