# Testing guide

**Test site:** https://d29e0184zifyr7.cloudfront.net

The test site holds three made-up badminton clubs. Several people can test at once, each with their own login.

**Testing the phone app?** Go to [section 9](#9-test-the-phone-app).

**New to CourtMastr?** Read the [module guide](modules/README.md) first. It explains what each part of the app does, who can use it, and which edge cases matter.

## 1. Before you start

- You will get your login privately. Do not share it or post it anywhere.
- Your QA lead has the check-in PINs and court codes. They can change when the test data is refreshed.
- Use a laptop (about 1440 wide), a phone browser (about 390 wide) and the phone app.
- Start the name of everything you create with `QA-`, and delete it when you finish.
- Leave tournaments you did not create in place, unless a step says otherwise.
- Use made-up names and `example.com` emails only. The one exception is signing up as a new user (see section 5), which needs an inbox you can open.

**These are not bugs:**

- Scores on public pages can take about a minute to update.
- The first page or score can be slow after a quiet period.
- A suspended club is read-only: its pages load, but changes are refused.
- Passwords must have at least 8 characters.
- You may see old tournaments with names starting `QA` or `ZZ QA`. Ignore them, unless you made them yourself.
- Older tournaments can show dates one day early on the dashboard, the tournament list and the public page if your computer uses a United States time zone.

### What changed on December 29, 2026

The test site has a new version, and there is now a phone app (see [section 9](#9-test-the-phone-app)). Refresh every page you have open.

**What you will notice on the website**

- **Court codes:** the single scorekeeper PIN is gone. Each court has its own 8-digit code, in Settings, Access. A code opens only the match on that court. The check-in PIN still works.
- **Your own matches:** only an organizer can score a match they play in. An organizer can also let players score their own match; the other side then confirms.
- **Referees:** ask a player to referee from Match Control, or switch on **Referee after you play** in the Planner.
- **Results:** match results show who scored them. Players see their own stats on their web profile.
- **Season table:** a club can start a season under Organization.
- **Home and public pages:** new design for the home, About and Pricing pages.

**Test these first:** APP-01, APP-04, APP-08, APP-14, APP-20, APP-23, APP-28 and APP-40.

**The steps or the expected result changed:** JC-01, JC-02, JC-06, ROLE-29 to ROLE-31, ROLE-33, SETUP-37, SETUP-40, SETUP-41, SETUP-68, SCORE-01, SCORE-09 to SCORE-14, SCORE-17, SCORE-61, PUB-35 to PUB-37 and PUB-41. If you already tested one of these, test it again.

**New cases:** APP-01 to APP-46.

### What changed on December 24, 2026

The test site has a new version. Refresh every page you have open before you continue, and reload check-in desks on every device.

**New since the first version of this guide**

- **Accounts:** forgot password, a new sign-up code, confirming an account later, clearer sign-up and sign-in messages. A new password signs out your other devices within an hour.
- **Tournament team:** add scorekeepers and check-in staff by account. Make another organizer an owner.
- **Clubs:** removing someone from the staff lists their tournaments, so you can remove them there too.
- **Entries:** reinstate a rejected entry, see why an import row failed, and get a warning before results move to another player.
- **Check-in with a PIN:** each player of a doubles pair has their own row.
- **Draws:** a draw with a started match or a result cannot be made again. Generate Levels works in both modes, and level brackets can be removed.
- **Scoring:** **Score** on a ready match opens **Start Match**. **Enter final score** is its own button. An organizer can clear one result.
- **Leagues:** publishing after a changed lineup removes the old fixtures. A fixture with an absent person cannot go on a court.

**Test these first:** AUTH-10, AUTH-50, AUTH-52, ROLE-34, REG-54, CHK-41, DRAW-23, DRAW-41, SCORE-46, SCORE-72, LEAGUE-35 and LEAGUE-36.

**The steps or the expected result changed:** AUTH-03, AUTH-10, AUTH-17, AUTH-18, AUTH-36, CLUB-07, CLUB-24, ROLE-17, ROLE-20, ROLE-22 to ROLE-24, SETUP-07, SETUP-42 to SETUP-45, SETUP-72, SETUP-73, REG-20, REG-21, REG-23, CHK-11, CHK-12, CHK-14, DRAW-22, DRAW-23, DRAW-30, DRAW-37, CTRL-27, SCORE-02, SCORE-42, SCORE-46, LEAGUE-16, PUB-41 and PUB-42. If you already tested one of these, test it again.

**Please run again:** AUTH-24, AUTH-25, AUTH-26, SETUP-75, REG-53 and CTRL-11.

**New cases:** AUTH-48 to AUTH-53, CTRL-39 to CTRL-45, CLUB-32, ROLE-34, SETUP-74, SETUP-75, REG-53, REG-54, CHK-40, CHK-41, DRAW-41, SCORE-72, SCORE-73, PUB-43 and LEAGUE-34 to LEAGUE-36. **Removed:** REG-42.

If you already have a results sheet, keep it. Add the new cases as new rows and copy the new text for the changed ones.

## 2. Clubs and tournaments

| Club | Tournament | State | What to look at |
|---|---|---|---|
| [Lakeside Badminton Club](https://d29e0184zifyr7.cloudfront.net/lakeside-badminton) | Lakeside Spring Open 2026 | Completed | Full bracket and champion |
| | Lakeside Autumn Classic 2026 | **Live** | Men's doubles, 8 teams |
| | Lakeside Winter Cup 2027 | Registration open | Some players not checked in |
| [Riverside Shuttlers Academy](https://d29e0184zifyr7.cloudfront.net/riverside-shuttlers) | Riverside Junior Open 2026 | Completed | Two finished brackets |
| | Riverside City Championships 2026 | **Live** | Pools, and mixed doubles |
| | Riverside New Year Smash 2027 | Registration open | Check-in work to do |
| [Summit Smash Badminton Club](https://d29e0184zifyr7.cloudfront.net/summit-smash) | Summit Masters 2026 | Completed | Pools, then knockout |
| | Summit Grand Prix 2026 | **Live** | Five events on 8 courts |
| | Summit Winter League 2027 | Draft | Must not be visible to the public |

Each tournament has a public page, for example
[Summit Grand Prix 2026](https://d29e0184zifyr7.cloudfront.net/t/summit-grand-prix-2026).

### Large tournaments (coming soon)

These are not on the test site yet. We will tell you when they are loaded. Until then, do not report them as missing.

| Tournament | About | State | What to look at |
|---|---|---|---|
| Lakeside Mega Open 2027 | 280 players | **Live** | Referee turns and players scoring their own match |
| Riverside Junior Festival 2027 | 220 players | Sign-ups waiting for approval | Age groups |
| Summit Championships 2026 | 240 players | Completed | Results and stats |
| Summit Club League 2027 | | League | Season table |

The first three mix single elimination, double elimination, round robin, and pools followed by a knockout.

Event names: MS and WS are men's and women's singles, MD and WD are men's and women's doubles, XD is mixed doubles.

## 3. Logins

You will be told which login is yours.

| Login name | Email | Role |
|---|---|---|
| `lakeside-owner` | lakeside.owner@example.com | Runs the Lakeside club |
| `organizer` | demo.organizer@example.com | Runs Lakeside tournaments |
| `lakeside-scorer` | lakeside.scorer@example.com | Scores Lakeside's live tournament |
| `lakeside-checkin` | lakeside.checkin@example.com | Checks players in, Lakeside's live tournament |
| `riverside-owner` | riverside.owner@example.com | Runs the Riverside club |
| `riverside-organizer` | riverside.organizer@example.com | Runs Riverside tournaments |
| `riverside-scorer` | riverside.scorer@example.com | Scores Riverside's live tournament |
| `riverside-checkin` | riverside.checkin@example.com | Checks players in, Riverside's live tournament |
| `summit-owner` | summit.owner@example.com | Runs the Summit club |
| `summit-organizer` | summit.organizer@example.com | Runs Summit tournaments |
| `summit-scorer` | summit.scorer@example.com | Scores Summit's live tournament |
| `summit-scorer2` | summit.scorer2@example.com | Second scorer, for two-person tests |
| `summit-checkin` | summit.checkin@example.com | Checks players in, Summit's live tournament |
| `outsider` | tester.outsider@example.com | Signed in, but belongs to no club |

## 4. Test plan

Test in rounds, in this order. Finish a round before you start the next one, so that big problems are found early.

| Round | What to do | Who | Time |
|---|---|---|---|
| 1. Quick check | Sign in with your login. Open a live tournament, a draw and a public page on a laptop and on a phone. Stop and tell your QA lead if this fails. | everyone | 30 minutes |
| 2. Journeys | All [end-to-end journeys](test-cases/00-journeys.md). | in pairs | 1 to 2 days |
| 3. Main features | Every P1 case in the feature files below. | one area each | 2 to 3 days |
| 4. Everything else | Every P2 and P3 case, and the [device, connection and edge cases](test-cases/12-devices-and-edge-cases.md). | one area each, not the area you did in round 3 | 3 to 4 days |
| 5. Tournament day | Journey F again, with the whole team together. Then one hour each of free exploring. | everyone | half a day |
| 6. Retest | Every bug marked `fixed-on-staging`, and the journeys once more. | the person who found the bug | as fixes arrive |

The times are a guess for a team of 4 to 6 people. Tell us if they are wrong.

**Feature files**

| File | What it covers | Cases |
|---|---|---|
| 00 | [End-to-end journeys](test-cases/00-journeys.md): new player, new organizer, new scorer, check-in, pools and knockout, full tournament day | 39 |
| 01 | [Accounts and sign-in](test-cases/01-accounts.md): sign up, sign in and sign out, staying signed in and protected pages, account with no club, account page: details, password and language, alerts and the notification bell, delete an account | 53 |
| 02 | [Clubs and roles](test-cases/02-clubs-and-roles.md): club dashboard and tournament list, organization page: profile, organization page: branding and sponsors, organization page: staff, organization page: sponsors and tournaments, public club page, what each role sees | 66 |
| 03 | [Tournament setup](test-cases/03-tournament-setup.md): tournament list, create a tournament (4 steps), dashboard and Setup Checklist, settings: General, settings: Scoring and ranking, settings: Registration, settings: Logo and sponsors | 75 |
| 04 | [Players and registration](test-cases/04-players-and-registration.md): player self-registration, adding players and entries by hand, import from a file, approve, reject, withdraw and reinstate, change an entry, search, filters and counts, participants page | 53 |
| 05 | [Check-in](test-cases/05-check-in.md): front desk: Rapid, doubles partners, front desk: Bulk, check-in from Registrations, history and a new day, volunteer with a PIN, kiosk | 41 |
| 06 | [Draws and schedule](test-cases/06-draws-and-schedule.md): seeding, single elimination and byes, double elimination and round robin, making a draw again, pools and standings, from pools to the knockout, looking at a draw | 67 |
| 07 | [Match control](test-cases/07-match-control.md): ready queue, putting a match on court, calling matches, blocked matches, auto-assign and hold, results from Match Control, maintenance, alerts and access, alerts to players | 45 |
| 08 | [Scoring](test-cases/08-scoring.md): getting in to score, court codes, court QR code, match list, starting a match and serving, adding points and undo, end of a game: exact limits | 73 |
| 09 | [Public pages and displays](test-cases/09-public-pages-and-displays.md): tournament page: open and header, tournament page: divisions and tabs, tournament page: search and sharing, tournament page: live updates and privacy, player lookup, player search and champions, club page and other links, home and information pages | 58 |
| 10 | [Results and reports](test-cases/10-results-and-reports.md): leaderboard, leaderboard export, reports, results after a correction, audit log and activity, finish, reopen and remove | 25 |
| 11 | [Leagues](test-cases/11-leagues.md): create a league, players, sessions and attendance, lineup, fixtures and scores, close and reopen a session, season table and access | 36 |
| 12 | [Devices, connection and edge cases](test-cases/12-devices-and-edge-cases.md): phones, tablets and browsers, slow or lost connection, typing and data, doing things twice, or at the same time, larger tournaments, easy to use for everyone, the bug form inside the app | 35 |
| 13 | [Phone app](test-cases/13-phone-app.md): accounts and linking, matches, alerts, scoring, players scoring, referee turns, stats and leagues, connection and screens | 46 |

**Priorities:** P1 is a main feature, or a place where data could be lost. P2 is important. P3 is minor.

**Suggested areas for each person**

| Person | Main login | Files |
|---|---|---|
| Tester 1 | `lakeside-owner` | 03, 04 |
| Tester 2 | `summit-organizer` | 06, 07 |
| Tester 3 | `organizer`, `lakeside-scorer`, court codes | 08 |
| Tester 4 | `riverside-organizer`, `riverside-checkin` | 05, 11 |
| Tester 5 | `summit-owner`, `outsider`, a new user | 01, 02 |
| Tester 6 | `riverside-owner`, signed out | 09, 10, 12 |
| Phone testers (iPhone and Android) | own player account, `summit-scorer` | 13 |

- Many cases say `organizer`. Use your own main login instead, in your own `QA-` tournament, so that two people do not share one login.
- Keep the exact login when a case is about one club, one role or one named tournament. Agree with your team who uses it, and when.
- With fewer people, one person takes two rows.

## 5. New users, organizers and scorers

These are the most important tests. They are in the [end-to-end journeys](test-cases/00-journeys.md):

- **Journey A:** a new player signs up and enters a tournament
- **Journey B:** a new organizer signs up, joins a club and runs a whole tournament
- **Journey C:** a new scorer gets a PIN and scores a match

Signing up needs an email inbox you can open, because a code is sent to it. Use a work or spare address, and never post it in a bug report.
Only a limited number of sign-up emails can be sent each day, for the whole team. Create one account per tester and use it for every "new user" case. Only the person who tests file 01 needs more than one.
If a code does not arrive, look in your spam folder. If it is not there, try again the next day before you report it.

## 6. How to record your results

1. Your QA lead imports [test-cases.csv](test-cases.csv) into Google Sheets or Excel. It has every test case, and columns for the result.
2. Write one result for each case:
   - **Pass:** everything in "What should happen" is true.
   - **Fail:** something is different. Add the bug link.
   - **Blocked:** you could not start or finish it. Say why.
   - **Skipped:** you did not run it. Say why.
3. If a step is not clear, or the app looks different from the test, tell your QA lead. The test may be wrong. We want to know that too.
4. At the end of each day, the QA lead sends us the number of passes, fails and blocked cases, and the S1 and S2 bugs.

**Tests that need care**

- Tests that type a wrong PIN many times can lock PIN entry for everyone on your network for up to 15 minutes. Do them last, and tell your team first.
- Do not change the password of a shared login.
- Tests that change a club's profile, logo or staff must be undone afterwards. Write down the old values first.
- If a permission or privacy test fails, use the [private report form](https://github.com/courtmastr/courtmastr-feedback/security/advisories/new), not a public bug. This is every case that starts with ROLE, and any case where someone sees or changes something they should not.

**Not part of this test:** the live CourtMastr phone app, signing in with Google, paid plans, keys for other systems, and pages for the CourtMastr team.

## 7. Report a bug

[Open a bug report](https://github.com/courtmastr/courtmastr-feedback/issues/new/choose). Use one report per problem, and add a screenshot or recording.

| Severity | Meaning |
|---|---|
| S1 Blocker | Scores, results or draws are lost or wrong, or you cannot finish a main flow |
| S2 Major | A main flow works only with a workaround, or a result is wrong in a way people would notice |
| S3 Minor | A smaller feature fails, or a message is confusing |
| S4 Cosmetic | Layout, spelling or alignment |

Tell your QA lead about S1 problems right away.

## 8. Tell us what you think

Bugs are only half of what we need. When you finish, each tester sends the QA lead short answers to these questions. The QA lead sends them to us together.

1. What was the hardest thing to do? Where did you stop and wonder what to do next?
2. Could a volunteer who has never seen the app score a match or check in players without help?
3. Which words or buttons were not clear?
4. Which page felt slow?
5. What did you expect to find, but it was not there?
6. Would you trust this app to run a real tournament with 100 players? If not, what must change first?

## 9. Test the phone app

**What it is.** A test copy of the app, called **CourtMastr Staging**, with **CM Staging** under a blue icon. It only shows the test site. It is not the live CourtMastr app. Do not test with the live app.

**Install**

| Phone | How |
|---|---|
| iPhone | Through Apple's **TestFlight** app. The iPhone version is waiting for Apple's review. Your invitation arrives by email when it is ready. Install TestFlight from the App Store, open the invitation and tap Install. |
| Android | Through **Google Play internal testing**. The opt-in link is sent to you privately. Open it with the Google account you gave us, join, then install from Google Play. It can take a while to appear. |

Never post an invitation or opt-in link.

**Update.** On iPhone, open TestFlight and tap **Update**. On Android, open the app's page in Google Play and tap **Update**. Turn on automatic updates if you can.

**Find the version number.** On iPhone, TestFlight shows the version and build number on the app's page, for example 1.0 (9). On Android, open the phone's Settings, then Apps, then CM Staging. The number there does not change with every update yet, so also write the date you last updated.

**Sign in.** Players create an account in the app (**Create an account**, then the code from your email) and link to a player with a player code. Scorers can sign in with the scorer logins in section 3, or use a court code without an account.

**What to test.** The [phone app cases](test-cases/13-phone-app.md). Read the [phone app page](modules/21-phone-app.md) first. Use both iPhone and Android, a small and a large phone, and your real mobile connection as well as Wi-Fi.

**Report a phone bug** with the normal [bug form](https://github.com/courtmastr/courtmastr-feedback/issues/new/choose). Add:

- the phone model, for example iPhone 13 or Samsung Galaxy S23
- the system version, for example iOS 18.2 or Android 15
- the app version, and on Android the date you updated
- the screen you were on
- a screenshot or a screen recording. Check that it shows no password, court code or real email.
