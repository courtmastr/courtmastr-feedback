# Testing guide

**Test site:** https://d29e0184zifyr7.cloudfront.net

The test site holds three made-up badminton clubs. Several people can test at once, each with their own login.

## 1. Before you start

- You will get your login privately. Do not share it or post it anywhere.
- Your QA lead has the volunteer PINs. They change when the test data is refreshed.
- Use a laptop (about 1440 wide) and a phone browser (about 390 wide).
- Start the name of everything you create with `QA-`, and delete it when you finish.
- Leave tournaments you did not create in place, unless a step says otherwise.
- Use made-up names and `example.com` emails only. The one exception is signing up as a new user (section 5), which needs an inbox you can open.

**These are not bugs:**

- Scores on public pages can take about a minute to update.
- The first page or score can be slow after a quiet period.
- A suspended club is read-only: its pages load, but changes are refused.
- Passwords must have at least 8 characters.
- The phone app is not part of this test. Use a phone browser.
- Lakeside has older tournaments with names starting `QA` or `ZZ QA`. Ignore them.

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

## 4. Test flows

Run these in order. Record pass or fail for each one, on laptop and on phone.
In page addresses, `<id>` is the tournament ID shown in the address bar when you open a tournament.

| Flow | Login | Steps | What should happen |
|---|---|---|---|
| 1. Sign in | yours | Sign in, sign out, sign in again. | You see only your own club. `outsider` sees no clubs. |
| 2. Create a tournament | owner or organizer | Create `QA-<date>-<initials>`. Add MS, WS, MD and XD. Set courts and dates. | It saves and shows under your club only. You can edit it. |
| 3. Add players | organizer | Add at least 8 entries per event, by hand and by import. Try a duplicate and a bad email. Approve some and withdraw one. | Counts are right. Duplicates and bad emails are refused with a clear message. |
| 4. Self registration | signed out, then `outsider` | Open your tournament's registration link and register. | The entry waits for the organizer's approval. |
| 5. Check-in | check-in login, then check-in PIN | Check players in at the desk, at `/tournaments/<id>/checkin-access` with the PIN, and on the self check-in page. Undo one. | Status changes everywhere. The history shows who did what. |
| 6. Draws | organizer | Seed the entries. Make a knockout draw, a pool draw and a round robin. Remake one before play starts. | Draws are correct, byes are in the right places, and nobody appears twice. |
| 7. Schedule | organizer | Open the planner. Schedule automatically, then move a match. | Nobody is on two courts at once. Players get rest between matches. |
| 8. Match control | organizer | Start the tournament. Call matches to courts, start them, delay one and move one. | Courts fill in order. If "Call next" is greyed out, it says why. |
| 9. Score a match | a scorer login | Score a match point by point to the end. Correct a wrong point. Try an impossible score. | Games go to 21, win by 2, with a cap of 30. The winner moves on. |
| 10. Score with a PIN | scorekeeper PIN, on a phone | Open `/tournaments/<id>/scoring-access` or scan the court QR code. Enter the PIN and score a match. Try one wrong PIN. | You can score without an account. The wrong PIN is refused. |
| 11. Two scorers, one match | `summit-scorer` and `summit-scorer2` | Open the same match. Both add a point within a second. | One point is saved. The other person is told and sees the new score. Nothing is lost silently. |
| 12. Pools to knockout | organizer | Finish all pool matches and move to the knockout. | Standings and tie-breaks are right. The right players go through. |
| 13. Public pages | signed out | Open a live tournament's public page. Look at schedule, bracket and standings. | Easy to read, no sideways scrolling, and no emails or phone numbers. |
| 14. Displays | organizer | Open Overlays. Show a court, the board and the ticker on a second screen. | They show the live match and update without a reload. |
| 15. Finish | organizer | Finish every match. Open results and reports, then archive the tournament. | Champions are right. The tournament leaves the active list. |
| 16. Permissions | each role | Try what your role should not do. See section 6. | Refused, with no private data flashing on screen. |
| 17. Password | your QA lead only | Try changing a password to one with 7 characters. | Refused. **Do not save a new password on a shared test login.** |

## 5. New user: from sign-up to a finished tournament

**This is the most important journey to test.** Do it as if you had never seen CourtMastr, and report anything confusing, even if it works.

It needs two people: a **new user**, and a **club owner** (`lakeside-owner`, `riverside-owner` or `summit-owner`).

The new user signs up with an email inbox they own, because a code is sent to it. Use a work or spare address, not one of the shared logins.
Never post that address in a bug report. Write "new user" as the login name instead.

Only a limited number of sign-up emails can be sent each day, so create one account per tester, not many.

### Part A: sign up

| ID | Who | Steps | What should happen |
|---|---|---|---|
| N1 | new user | Open the [sign-up page](https://d29e0184zifyr7.cloudfront.net/register). Try a 7-character password, two passwords that do not match, and leaving the terms unticked. | You cannot continue, and it is clear why. |
| N2 | new user | Fill it in correctly. Enter one wrong code, then the code from your email. | The wrong code is refused. The right one signs you in. |
| N3 | new user | Look around before anyone adds you to a club. Try to create a tournament. | You see no club data and cannot create one yet. **This is expected.** Is it clear what to do next? If not, report it. |

### Part B: join a club

A new user can create tournaments only after a club adds them.

| ID | Who | Steps | What should happen |
|---|---|---|---|
| N4 | club owner | Open **Organization**, then the **Staff** tab. Choose **Add staff**, enter the new user's email, pick **Organizer** and save. | The new user is in the staff list. |
| N5 | new user | Sign out and sign in again. | You see that club, and only that club. You can now create a tournament. |
| N6 | club owner, and a second new user | This time, add the email **before** that person signs up. Then they sign up with the same email. | The owner sees a pending invite. The person joins the club when they first sign in. |

### Part C: run your own tournament

Everything here is done by the **new user**, without help from the owner.

| ID | Steps | What should happen |
|---|---|---|
| N7 | Create `QA-<date>-<initials>-new` with one singles and one doubles event. Set the courts and dates. | It saves and appears under your club. |
| N8 | Add 8 players to the singles and 4 teams to the doubles. Approve them and check them in. | The counts are right. |
| N9 | Make the draws and the schedule. | Draws are correct, and nobody is on two courts at once. |
| N10 | Start the tournament, call matches to courts, and score every match to the end. | Winners move on, and you always know what to do next. |
| N11 | Open the public page signed out, on a phone, while a match is being played. | Scores, bracket and schedule are right. |
| N12 | Finish the tournament. Check the champions and the results. | The results match what you scored. |

When you finish, delete your tournament. Then the club owner removes the new user in the **Staff** tab, and the new user checks that they can no longer open that club.

For the whole journey, note how long it took, where you got stuck, and anything you had to ask someone about.

### Part D: a brand-new club (optional)

New clubs are set up by the CourtMastr team. If you want to test this, ask your QA lead to send us the new user's email and a club name starting with `QA`.
Once it is ready, the new user should see an empty club that they manage, and can repeat part C there.

## 6. Permission and privacy checks

"Refused" means a message or an empty page, with no data from the other club.
**If one of these fails, use the [private report form](https://github.com/courtmastr/courtmastr-feedback/security/advisories/new), not a public bug.**

| ID | Login | Try this | What should happen |
|---|---|---|---|
| P1 | each owner and organizer | Open Tournaments and the club switcher. | Only your own club and its tournaments. |
| P2 | `riverside-owner` | Open a Summit tournament address that a Summit tester gives you. | Refused. |
| P3 | `lakeside-scorer` | Open a Summit live match scoring address and try to score. | Refused. The match does not change. |
| P4 | `outsider` | Open any club's tournament address. | Refused. |
| P5 | `summit-owner` | Search players. | Only Summit players. |
| P6 | `riverside-scorer` | Try settings, courts and staff in the live tournament. | You can score, but not change these. |
| P7 | `summit-checkin` | Check a player in, then try to score a match. | Check-in works. Scoring is refused. |
| P8 | `summit-scorer` | Open Summit Masters 2026. | Refused. Volunteers see only their own tournament. |
| P9 | `summit-owner` | Try to create a new club. | Refused. |
| P10 | signed out | Open [the draft tournament](https://d29e0184zifyr7.cloudfront.net/t/summit-winter-league-2027). | Not found. |
| P11 | signed out | Open each club's page (links in section 2). | Only that club's tournaments. |

## 7. Test together

| ID | Who | Try this | What should happen |
|---|---|---|---|
| G1 | three scorers, one per club | Score your live matches at the same time. | All scores save, with no mix-up between clubs. |
| G2 | a fourth person | Watch the three public pages during G1. | Scores update within about a minute. |
| G3 | one scorer | Finish a live match. | The winner moves on and the next match is ready. |

## 8. Report a bug

[Open a bug report](https://github.com/courtmastr/courtmastr-feedback/issues/new/choose). Use one report per problem, and add a screenshot or recording.

| Severity | Meaning |
|---|---|
| S1 Blocker | Scores, results or draws are lost or wrong, or you cannot finish a main flow |
| S2 Major | A main flow works only with a workaround, or a result is wrong in a way people would notice |
| S3 Minor | A smaller feature fails, or a message is confusing |
| S4 Cosmetic | Layout, spelling or alignment |

Tell your QA lead about S1 problems right away.
