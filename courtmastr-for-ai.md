# CourtMastr: the full guide in one file

This file explains the CourtMastr badminton tournament app to a tester or an AI assistant. It describes what the app should do. If the answer is not in this file, say so and do not guess. It is made from the pages in the `modules` folder by `tools/build.py`. Do not edit it by hand.

## CourtMastr in simple words

CourtMastr is a web app for badminton clubs. A club uses it to run a tournament, from the first entry to the winner:

- **Players** enter online and follow their matches on a phone.
- **Organizers** make the draw, plan the courts and times, and run match day.
- **Scorers** add points, and everyone sees the live score.

**How to use this guide**

1. Read this page. It takes about 3 minutes.
2. Read Words and roles.
3. Open one module, read its page, then test that module.
4. Use How to find your own edge cases to invent more tests.

### The modules

They are in the same order as the left sidebar. Planner and Scoring are not in the sidebar. Their pages tell you how to open them.

| Sidebar group | Module | What it is for |
|---|---|---|
| **Top of the sidebar** | Overview | The first page after you sign in |
| **Organization** | Tournaments | See and create tournaments |
|  | Organization | The club: its details, staff and sponsors |
|  | Players | Every person who has played for the club |
| **One tournament** | Event Center | The home page of one tournament |
| **Day of** | Match Control | Send matches to courts on match day |
|  | Planner | Give every match a court and a time (open it from Match Control) |
|  | Check-in | Mark who has arrived |
|  | Live View | Watch all scores on one screen |
|  | Scoring | Add points during a match (not in the sidebar) |
| **Results** | Brackets | See the draw and who won |
|  | Leaderboard | See the ranking of players |
| **Prepare** | Categories | Set up events and make the draw |
|  | Courts | The list of courts |
|  | Registrations | Who is in the tournament |
| **Share & Stream** | Public pages | What players and families see without an account (Public Bracket, Public Schedule, Score Entry) |
|  | Overlay Links | Scores on a TV or a live video |
| **Settings and leagues** | Tournament Settings | The rules of the tournament |
|  | League | Regular club nights over a season |
| **On a phone** | Phone app | Matches, alerts, scoring and stats on iPhone and Android |

### The whole app in one picture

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

### Match day: who does what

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

## Words and roles

### Words you need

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

### Roles and access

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

**Test cases:** Clubs and roles, ROLE-01 to ROLE-34.

## Overview

**Why it is there.** The first page after you sign in. It shows what needs your attention now.

**What you can do.** Staff see their tournaments, what is live, what is next, and one main button for each tournament. Players see their own entries and the tournaments that are open for registration.

**Edge cases we worry about**

- A new user with no club and no entries.
- A person who works for a club and also plays.

**Think of your own.** Compare the numbers here with the numbers inside the tournament.

**Test cases:** Clubs and roles, CLUB-01 to CLUB-03.

## Tournaments

**Why it is there.** The list of the club's tournaments, and the place to create a new one.

**What you can do.** Create a tournament in four steps: basic information, categories, courts, settings. You can also start a league.

**Must always be true**

- A draft is never visible to the public.
- A live tournament cannot be deleted.

**Edge cases we worry about**

- You go back a step while you create a tournament. Is everything you typed still there?
- The internet stops while you create. You must not get two tournaments.
- The end date is before the start date, or entries close after the tournament starts.
- Two tournaments have the same name.

**Test cases:** Tournament setup, SETUP-01 to SETUP-15 and SETUP-72 to SETUP-74.

## Organization

**Why it is there.** An organization is a club. This page holds its public details and its people.

| Tab | What it holds |
|---|---|
| Profile | Name, contact, city and description. The club's CourtMastr address (URL Slug) cannot change. |
| Branding | Logo and banner |
| Tournaments | All tournaments of this club |
| Staff | Club admins and organizers |
| Sponsors | Sponsor names and logos |
| Partner keys | Not part of this test |

**Special things here**

- You can add staff who have no account yet. They show as a pending invite and join when they first sign in.
- When you remove a person, the app lists their tournament roles, so you can remove those too.

**Must always be true**

- Only a club admin can change this page. An organizer can only look.
- You cannot remove yourself.

**Edge cases we worry about**

- You invite the same person twice, or with capital letters in the email.
- You remove a person who is working in a live tournament.
- The logo is very large, very wide, or not a picture.

**Test cases:** Clubs and roles, CLUB-04 to CLUB-32.

## Players

**Why it is there.** One list of every person who has entered the club's tournaments, with their history.

**What you can do.** Search, open a profile, and ask to merge two records of the same person.

**Special things here**

- You cannot add a player on this page. Players appear when they enter a tournament.
- The app points out **possible duplicates**. A merge is only a request. CourtMastr staff check it first.

**Edge cases we worry about**

- Two different people have the same name. They must stay separate.
- One person uses two spellings, or two emails.
- A player's name is changed after they have played.

**Test cases:** Players and registration, REG-43 to REG-49.

## Event Center

You see this page after you open a tournament.

**Why it is there.** The home page of one tournament. It answers: where are we now, and what is the next step?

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

**Test cases:** Tournament setup, SETUP-16 to SETUP-18 and SETUP-60 to SETUP-71. Results and reports, RES-17 to RES-25.

## Match Control

**Why it is there.** The organizer runs match day from this screen. It answers: who plays now, on which court, and who is next?

**Before you start.** The draw is made, the times are published, players are checked in, and the tournament is **Live**.

1. Totals for the day.
2. **Auto-assign**: the app fills free courts by itself.
3. One card for each court.
4. Score a match, or type its final score.
5. **Ready Queue**: matches that wait for a court.
6. **Publish schedule**.
7. Opens the Planner.

**What you can do.** Assign a match, call the players, start it, move it off the court, type a final score, or end it early.

**Special things here**

- The queue tells you **why** a match cannot start. For example, the match needs a published time, or a player is still playing on another court.
- You can put the next match "on deck" while the court is still busy.
- Sometimes an organizer can skip a rest or check-in block with **Override**. They must give a reason.
- When you take a match off a court, you choose to keep or clear its score.
- Alerts tell you about free courts, long matches and long waits.

**Must always be true**

- One court has only one match in play.
- One player is never on two courts at the same time, even in different categories.
- When a match finishes, the court is free and the draw shows the winner.

**Edge cases we worry about**

- Two organizers assign a match to the same court at the same second.
- A player finishes one match and their next match is due now.
- A player leaves after the match is called.
- Auto-assign is on while you also assign matches yourself.
- A court is closed for maintenance when its next match is waiting.

**Think of your own.** Pick one busy player who is in three categories. Try to break their day.

**Test cases:** Match control, CTRL-01 to CTRL-38.

## Planner

**Why it is there.** It plans a full day: which match, on which court, at what time. Doing this by hand takes hours.

**How to open it.** Use the **Planner** button in Match Control, or **Schedule matches** on a category card.

**Before you start.** Make the draw first.

1. Categories in order of importance.
2. How categories share the courts.
3. Match length. Rest time is just below.
4. **Preview**: shows the plan and saves nothing.
5. **Apply**: saves the plan as a draft.
6. Export to Excel.
7. A planned match. **Draft** means the public cannot see its time yet.

```mermaid
flowchart LR
  A["Choose day, categories,<br/>times and courts"] --> B["Preview<br/>(nothing is saved)"]
  B --> C{"Looks good?"}
  C -- No --> A
  C -- Yes --> D["Apply<br/>(saved as draft)"]
  D --> E["Move or lock<br/>single matches"]
  E --> F["Publish each category<br/>(public can see it)"]
```

**Special things here.** Please test this page well. It has many features:

- **Preview** lists every match it could not plan, with the reason and suggestions.
- **One after another**: each category uses all courts, in your order. **Split courts**: categories play at the same time on their own courts, and can borrow a free court.
- **Later rounds** can be planned before the players are known. They show "TBD" (to be decided).
- **Move** one match to another court or time, or take it off the plan.
- **Lock** a match, so a new plan does not move it.
- **Clash check**: the app refuses a move if the court is taken or the player already plays at that time, and tells you why. If only the rest is too short, you can move it with a reason.
- **Court time**: set the hours when your tournament has each court.
- **Publish** and **Unpublish** work for each category and day. Unpublish here keeps the times as a draft. **Unpublish Schedule** in Categories clears them.
- A published match cannot be moved. Unpublish it first.
- If another organizer changes the plan, you see a message.

**Must always be true**

- No player has two matches at the same time.
- No court has two matches at the same time.
- A match is planned after the matches that decide its players.
- A new plan does not move locked, published or live matches.
- Preview changes nothing.

**Edge cases we worry about**

- There is not enough time or not enough courts for all matches.
- One player is in three categories with a long rest time.
- You preview, another organizer changes the plan, then you press Apply.
- You unpublish a category, move a match, then publish again. What does the public see at each step?
- The tournament has two days, or the last match ends near midnight.

**Think of your own.** Change one setting at a time: rest, match length, end time, number of courts. Before you press Preview, guess what should happen. Then compare.

**Test cases:** Draws and schedule, SCHED-01 to SCHED-26.

## Check-in

**Why it is there.** The organizer must know who is really in the hall before a match is called.

1. **Rapid** for one player at a time, **Bulk** for many.
2. Type a name, registration ID or bib number.
3. Undo the last check-in.
4. The first bib number. A bib is the number a player wears.
5. **History**: who was checked in, when and how. A volunteer with a PIN does not see it.

**Special things here**

- **Doubles partners check in one by one.** The pair is ready only when both are here.
- A player in several categories checks in **once** for the day.
- On a **new day**, everyone must check in again. The bib number stays the same.
- There are three ways to check in: at the staff desk, with a volunteer PIN, or by the players themselves if the organizer allows it.
- Players can use their own phone or a **kiosk** (a shared tablet). First choose **Open Check-in** in the category's ⋮ menu. You must do this before you make the draw.

**Must always be true**

- If check-in is required, a match waits until every player is here, or an organizer uses **Override** with a reason.
- A check-in at one desk appears on the other desks.

**Edge cases we worry about**

- Only one partner arrives.
- Two desks check in the same player at the same time.
- Two players have the same name, or you type the same bib number twice.
- You undo a check-in after the player's match is called.
- The PIN changes while a volunteer is working.

**Test cases:** Check-in, CHK-01 to CHK-41.

## Live View

**Why it is there.** A simple screen to watch every score. You cannot change anything here.

**Before you start.** This item appears in the sidebar only when the tournament is live.

**What you see.** All matches in play, by court, and the next matches. The page updates by itself.

**Edge cases we worry about**

- No match is being played.
- A score is corrected, or a match is taken off its court, while you watch.
- The page stays open for hours.

**Test cases:** this page has no section of its own yet. Please write your own cases.

## Scoring

**Why it is there.** The scorer adds each point during the match. The other screens use this score.

**How to open it.** This is not in the sidebar. A scorekeeper uses the **Score matches** button. An organizer uses **Score** in Match Control. A volunteer uses the scoring link or the court's QR code, with the court code. The phone app also scores.

> **Score Entry** in the sidebar opens the public page. It does not open scoring.

**What you can do.** Choose who serves first, start the match, tap the side that won the point, undo, swap sides, and confirm each game. A scorekeeper or organizer with an account can also type a final score (**Manual Entry**) or end a match early. A volunteer with a court code cannot do these two things.

**Special things here**

- If the internet stops, points are kept on the device and sent later.
- If two people score the same match, one of them sees a message that the score changed on another device.
- Only an organizer can correct a finished match, and must give a reason.

**Must always be true**

- A normal game ends at 21 points with a lead of 2. At 29–29, the next point wins, so 30–29 is the highest score.
- No point is lost or counted twice.
- A corrected result also corrects the draw, the leaderboard and the public page.

**Edge cases we worry about**

- 20–20, 29–29, and undo right after the winning point.
- Very fast taps, or two fingers.
- The phone goes to sleep or loses the internet in the middle of a game.
- You correct the winner after the next round has started.
- Other formats: one game to 21, or best of 3 to 15.

**Test cases:** Scoring, SCORE-01 to SCORE-73.

## Brackets

**Why it is there.** It shows the draw: who plays whom, who won, and who goes to the next round.

**What you can do.** Choose a category and look. You cannot change anything here. You make the draw in Categories.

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

**Test cases:** Draws and schedule, DRAW-08 to DRAW-21 and DRAW-27 to DRAW-40.

## Leaderboard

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

**Test cases:** Results and reports, RES-01 to RES-16.

## Categories

**Why it is there.** Each category is its own small competition. This page takes it from entries to a finished draw.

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

**Test cases:** Tournament setup, SETUP-46 to SETUP-51. Draws and schedule, DRAW-01 to DRAW-41.

## Courts

**Why it is there.** The list of courts you can play on.

**What you can do.** Add one court or many, rename, change the order, delete, or set a court to **maintenance** with a reason. Each card shows the match now and the next match.

**Must always be true**

- A court with a match on it cannot be deleted or closed.
- A closed court does not get new matches.
- The court order is the same on every screen.

**Edge cases we worry about**

- You close a court that has planned matches.
- Two courts have the same name.
- You delete the last court.

**Test cases:** Tournament setup, SETUP-52 to SETUP-59.

## Registrations

**Why it is there.** It decides who is in the tournament. Only approved players can be in a draw.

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

**Test cases:** Players and registration, REG-01 to REG-54.

## Public pages

In the sidebar, click **Share & Stream** to open this part.

**Why they are there.** Players and families follow the tournament on a phone, without an account.

**How to open them.** In the sidebar, **Public Bracket**, **Public Schedule** and **Score Entry** all open the tournament's public page.

**What a visitor can do.** Choose a division (category), see live, next and finished matches, search for a player, and open the draw. When registration is open, they can start an entry.

**Must always be true**

- Nobody can see an email address or phone number.
- A draft tournament and draft times are not visible.
- Scores can be about a minute late. After that, they must match the app.

**Edge cases we worry about**

- You open the page before the draw is made, and after the tournament is completed.
- A match time changes while a visitor has the page open.
- A small phone, slow internet, and a very long name.

**Test cases:** Public pages and displays, PUB-01 to PUB-43.

## Overlay Links

In the sidebar, click **Share & Stream** to open this part.

**Why it is there.** It gives links that show scores on a TV in the hall or on a live video.

**What you can do.** Copy or preview a link for one court, all courts or the full tournament. Create a **venue display** for a TV.

**Special things here**

- The link of a venue display is shown **once**, when you create it.
- You can revoke a display to free its place. A screen that is already open may still show scores, but more slowly.
- Each tournament has two free venue displays.

**Edge cases we worry about**

- The court has no match, or the match just finished.
- The TV loses the internet and connects again.
- You try to create a third display.

**Test cases:** Public pages and displays, DISP-01 to DISP-15.

## Tournament Settings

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

**Test cases:** Tournament setup, SETUP-19 to SETUP-45 and SETUP-75.

## League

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

**Test cases:** Leagues, LEAGUE-01 to LEAGUE-36.

## How to find your own edge cases

The test cases do not cover everything. In every module, ask these eight questions:

| Ask | Example |
|---|---|
| **None, one, many?** | A category with 0, 1, 2, 3 or 33 entries |
| **Exactly at the limit?** | The last minute before entries close |
| **Two people at once?** | Two organizers send two matches to the same court |
| **Twice?** | Double-click Save. Press Back, then Save again |
| **Wrong order?** | Withdraw a player after the draw is made |
| **Go back?** | Undo a check-in after the match started |
| **Interrupted?** | Lose the internet or refresh in the middle of a step |
| **Same person in two places?** | One player in two categories at the same time |

After every change, look at the **other** screens too: Match Control, Brackets, Leaderboard and the public page must agree.

When you find a good new case, test it and add it as a new row in your results sheet.

## Phone app

**Why it is there.** Players see when and where they play. Scorers and referees score on their own phone. Organizers keep using the website.

**How to open it.** Install **CourtMastr Staging** from TestFlight (iPhone) or Google Play (Android). The testing guide says how. It only shows the test site.

**The screens**

| Screen | Who sees it | What it is for |
|---|---|---|
| First screen | Signed out | Sign in, create an account, score with a court code, find or watch a tournament |
| **Today** | Players | Your next match, check-in, referee turns, requests to score |
| **Matches** | Players | Upcoming matches and results, **My day**, **Recap** |
| **Score** | Staff, referees and people with a court code | Courts and the score pad |
| **Me** | Everyone signed in | Alerts, player code, **My stats**, sign out, delete account |

**What you can do.** Link your account to your entry with a player code. Check in. Get alerts when your court is ready. See your next match on the lock screen. Score a match, referee after you play, and follow your stats, badges and season place.

**Special things here**

- There are three ways to score: a staff login, a court code (one court only), or being asked to referee.
- Players can score their own match only if the organizer allows it (in a league it is allowed unless turned off). The other side or an organizer then confirms.
- The app is always dark.
- Points scored with no connection are kept on the phone and sent later.

**Must always be true**

- Nobody except an organizer scores a match they play in, unless players are allowed to score their own match.
- No point is lost or counted twice.
- On a shared phone, the next person never sees the last person's matches or alerts.

**Edge cases we worry about**

- The connection drops while the last point is scored.
- The app is closed, or the phone is locked, when your court is called.
- Two phones score the same match.
- Very large text, small phones, tablets, turning the phone.

**Test cases:** Phone app, APP-01 to APP-46.
