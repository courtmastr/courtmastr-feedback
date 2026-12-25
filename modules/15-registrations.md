# Registrations

**Why it is there.** It decides who is in the tournament. Only approved players can be in a draw.

![Registrations with four numbered parts](images/registrations.jpg)

1. Entries by status. Click one to filter. **Bracket ready** means approved or checked in, so the entry can be in a draw.
2. Add an entry. Add Player and Import File are in the menu (⋮) next to it.
3. Check players in from this page.
4. **Participants**: approved players and their contact details.

```mermaid
flowchart LR
  A["Player enters"] -- "Approval needed" --> P["Pending"]
  A -- "No approval needed" --> Q
  O["Organizer adds<br/>or imports"] --> Q
  P -- Approve --> Q["Approved"]
  P -- Reject --> R["Rejected"]
  Q -- "Check in" --> C["Checked in"]
  Q -- Withdraw --> W["Withdrawn"]
  C -- Undo --> Q
  C -- Withdraw --> W
  R -- Reinstate --> Q
  W -- Reinstate --> Q
```

**Special things here**

- **Three ways to enter**: the player does it, the organizer adds them, or the organizer imports a file. You see a preview before the import. Rows with a mistake stay on the screen with the reason.
- **Reassign player**: give an entry to another person. In doubles, you can change one partner. If the entry has results, the app warns you first.
- The organizer can approve many entries at once.
- The settings decide if entries need approval.

**Must always be true**

- The numbers on the status buttons match the list.
- After entries close, players cannot enter.
- A waiting, rejected or withdrawn entry is never in a new draw.

**Edge cases we worry about**

- The same player enters the same category twice.
- A doubles entry where the partner is missing, or is the same person.
- A category reaches its maximum number of entries.
- The import file has an empty row, a wrong category name, accents such as é, or 200 rows.
- You withdraw a player who has already won a match.

**Test cases:** [Players and registration](../test-cases/04-players-and-registration.md), REG-01 to REG-54.

---

← [Courts](14-courts.md) · [All modules](README.md) · [Public pages](16-public-pages.md) →
