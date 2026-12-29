# CourtMastr in simple words

CourtMastr is a web app for badminton clubs. A club uses it to run a tournament, from the first entry to the winner:

- **Players** enter online and follow their matches on a phone.
- **Organizers** make the draw, plan the courts and times, and run match day.
- **Scorers** add points, and everyone sees the live score.

**How to use this guide**

1. Read this page. It takes about 3 minutes.
2. Read [Words and roles](00-words-and-roles.md).
3. Open one module, read its page, then test that module.
4. Use [How to find your own edge cases](20-find-your-own-edge-cases.md) to invent more tests.

Do you want to ask an AI chat about CourtMastr? Give it one file: [courtmastr-for-ai.md](../courtmastr-for-ai.md). It holds this full guide without the pictures.

## The modules

They are in the same order as the left sidebar. Planner and Scoring are not in the sidebar. Their pages tell you how to open them.

| Sidebar group | Module | What it is for |
|---|---|---|
| **Top of the sidebar** | [Overview](01-overview.md) | The first page after you sign in |
| **Organization** | [Tournaments](02-tournaments.md) | See and create tournaments |
|  | [Organization](03-organization.md) | The club: its details, staff and sponsors |
|  | [Players](04-players.md) | Every person who has played for the club |
| **One tournament** | [Event Center](05-event-center.md) | The home page of one tournament |
| **Day of** | [Match Control](06-match-control.md) | Send matches to courts on match day |
|  | [Planner](07-planner.md) | Give every match a court and a time (open it from Match Control) |
|  | [Check-in](08-check-in.md) | Mark who has arrived |
|  | [Live View](09-live-view.md) | Watch all scores on one screen |
|  | [Scoring](10-scoring.md) | Add points during a match (not in the sidebar) |
| **Results** | [Brackets](11-brackets.md) | See the draw and who won |
|  | [Leaderboard](12-leaderboard.md) | See the ranking of players |
| **Prepare** | [Categories](13-categories.md) | Set up events and make the draw |
|  | [Courts](14-courts.md) | The list of courts |
|  | [Registrations](15-registrations.md) | Who is in the tournament |
| **Share & Stream** | [Public pages](16-public-pages.md) | What players and families see without an account (Public Bracket, Public Schedule, Score Entry) |
|  | [Overlay Links](17-overlay-links.md) | Scores on a TV or a live video |
| **Settings and leagues** | [Tournament Settings](18-tournament-settings.md) | The rules of the tournament |
|  | [League](19-league.md) | Regular club nights over a season |
| **On a phone** | [Phone app](21-phone-app.md) | Matches, alerts, scoring and stats on iPhone and Android |

## The whole app in one picture

The module name is in brackets.

```mermaid
flowchart TD
  A["Create the tournament<br/>(Tournaments)"] --> B["Add events and courts<br/>(Categories, Courts)"]
  B --> C["Open registration<br/>(Event Center)"]
  C --> D["Players enter,<br/>organizer approves<br/>(Registrations)"]
  D --> E["Rank the best players,<br/>make the draw<br/>(Categories)"]
  E --> F["Give each match a court and time<br/>(Planner)"]
  F --> G["Publish the times<br/>(Planner)"]
  G --> H["Players arrive<br/>(Check-in)"]
  H --> I["Send matches to courts<br/>(Match Control)"]
  I --> J["Score each match<br/>(Scoring)"]
  J --> K{"More matches?"}
  K -- Yes --> I
  K -- No --> L["Complete the tournament<br/>(Event Center)"]
  G -.-> P["Public page:<br/>everyone can follow"]
  J -.-> P
```

A tournament moves through these states, one step at a time:

**Draft → Registration Open → Registration Closed → Seeding → Bracket Generated → Bracket Locked → Live → Completed**

In **Seeding** you rank the players. **Bracket Generated** means the draw is made. **Bracket Locked** means the draw is final. Use the **Move to …** button to go to the next state.

The state decides what you can do. For example, players can enter only while registration is open.

## Match day: who does what

Each column is one person or screen. Read from top to bottom.

```mermaid
sequenceDiagram
  participant P as Player
  participant C as Check-in desk
  participant O as Organizer (Match Control)
  participant S as Scorer
  participant W as Public page
  O->>W: Publish the match times
  P->>C: Arrives at the hall
  C->>O: Player is checked in
  O->>P: Match is called to a court
  P->>S: Goes to the court
  S->>S: Start match, add points
  S->>W: Live score
  S->>O: Match finished, court is free
  O->>W: Draw shows the winner
  O->>O: Send the next match
```

**A good test follows one match through every column.** Many bugs hide between two screens: one screen changes and the other one does not.
