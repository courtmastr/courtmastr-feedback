# Event Center

You see this page after you open a tournament.

**Why it is there.** The home page of one tournament. It answers: where are we now, and what is the next step?

![Event Center with five numbered parts](images/event-center.jpg)

1. The state of the tournament.
2. **Manage**: scoring link, QR codes, exports, audit log, complete, delete.
3. The main button. It changes with the state.
4. **Setup Checklist**: what is done and what is left.
5. **Public Page**: the link and QR code to share.

When the tournament is live, this page also shows the matches being played, the next matches and the progress of each category.

**Special things here**

- **Audit Log** shows who changed what, and when. For a corrected score, it shows the old score, the new score and the reason.

**Must always be true**

- The numbers here match Match Control and Registrations.
- The checklist shows an item as done only when it is really done.

**Edge cases we worry about**

- You complete a tournament while matches are still being played.
- You reopen a completed tournament and correct a result.
- You change the public link after you shared the old one.

**Test cases:** [Tournament setup](../test-cases/03-tournament-setup.md), SETUP-16 to SETUP-18 and SETUP-60 to SETUP-71. [Results and reports](../test-cases/10-results-and-reports.md), RES-17 to RES-25.

---

← [Players](04-players.md) · [All modules](README.md) · [Match Control](06-match-control.md) →
