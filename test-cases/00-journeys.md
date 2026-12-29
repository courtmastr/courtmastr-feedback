# End-to-end journeys

Each journey follows one kind of person from start to finish. Do these before the detailed feature tests.
Behave as if you had never seen CourtMastr. Report anything confusing, even if it works.

For each journey, also write down how long it took, where you got stuck, and what you had to ask someone.

## Journey A: a new player

Needs: a new user with their own email inbox, and `riverside-organizer`.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| JA-01 | P1 | new user | 1. Open the sign-up page.<br>2. Create an account.<br>3. Enter the code from your email. | You are signed in and see your own name. You see no club's private data. |
| JA-02 | P1 | new user | 1. Open the registration link for Riverside New Year Smash 2027 (ask the organizer for it).<br>2. Register for one singles event. | You get a clear confirmation, and can see that your entry is waiting for approval. |
| JA-03 | P1 | riverside-organizer | 1. Open the tournament's registrations.<br>2. Find the new entry and approve it. | The entry is approved and the count changes. |
| JA-04 | P1 | new user | 1. Refresh the page.<br>2. Look for your entry. | The entry shows as approved. |
| JA-05 | P2 | new user | 1. Try to open the tournament's settings, match control and registrations by typing their addresses. | You cannot open them, and no private data appears. |
| JA-06 | P2 | signed out | 1. On a phone, open the tournament's public page.<br>2. Find the new player. | The player is easy to find. No email address or phone number is shown. |

## Journey B: a new organizer runs a first tournament

Needs: a new user with their own email inbox, and a club owner login.

A new account cannot create tournaments until a club adds it. This is expected. Check that the app explains it well.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| JB-01 | P1 | new user | 1. Sign up and confirm your email.<br>2. Look around and try to create a tournament. | You cannot create one yet. It is clear what to do next. If it is not clear, report it. |
| JB-02 | P1 | summit-owner | 1. Open Organization, then the Staff tab.<br>2. Choose Add staff.<br>3. Enter the new user's email, pick Organizer and save. | The new user is in the staff list as an organizer. |
| JB-03 | P1 | new user | 1. Sign out and sign in again.<br>2. Open Tournaments. | You see Summit Smash Badminton Club and no other club. You can create a tournament. |
| JB-04 | P1 | new user | 1. Create `QA-<date>-<initials>-first` with one singles event and one doubles event.<br>2. Set the dates and at least 2 courts. | The tournament is saved under your club. |
| JB-05 | P1 | new user | 1. Add 8 singles players and 4 doubles teams.<br>2. Approve them and check them in. | The counts are right: 8 players and 4 teams. |
| JB-06 | P1 | new user | 1. Make a draw for each event.<br>2. Make the schedule and publish it. | Everyone is in the draw once. Nobody is on two courts at the same time. |
| JB-07 | P1 | new user | 1. Start the tournament.<br>2. Call matches to courts.<br>3. Score every match to the end. | Winners move to the next round. You always know what to do next. |
| JB-08 | P1 | signed out | 1. On a phone, open the public page while a match is being played. | The score, draw and schedule are right within about a minute. |
| JB-09 | P1 | new user | 1. Finish the tournament.<br>2. Check the champions, the leaderboard and the reports. | They match the results you entered. |
| JB-10 | P2 | new user | 1. Delete the tournament. | It disappears from the list and its public page no longer opens. |
| JB-11 | P1 | summit-owner | 1. Remove the new user in the Staff tab.<br>2. Ask them to sign out, sign in and look for the club. | The new user no longer sees the club or any of its tournaments. |

## Journey C: a new scorer

Scorers on the website do not need an account. They use a court code: 8 digits that open the match on one court. "scorekeeper PIN" in the Login column means this court code.

Needs: a phone where nobody is signed in, `summit-organizer`, and a `QA-` tournament with matches ready to play.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| JC-01 | P1 | summit-organizer | 1. Open the `QA-` tournament's Settings, then the Access tab.<br>2. Under **Volunteer Access**, switch on **Let helpers without an account score**.<br>3. Send the link (**Copy link**) and one court's code to the new scorer privately. | It is clear what to send, and to whom. |
| JC-02 | P1 | scorekeeper PIN | 1. On the phone, open the link and type the court code. | You reach the scoring pages without an account and without help. |
| JC-03 | P1 | scorekeeper PIN | 1. Find the match on your court and start it.<br>2. Score the whole match, point by point.<br>3. Make one mistake and undo it. | Every tap counts once. The right player wins. |
| JC-04 | P1 | scorekeeper PIN | 1. Go on to the next match on the same court. | You can find it quickly, without asking the organizer. |
| JC-05 | P1 | scorekeeper PIN | 1. Type the addresses of the tournament's settings, registrations and match control pages. | You cannot open them. A scorer only scores. |
| JC-06 | P1 | summit-organizer | 1. When the scorer has finished, tap **New codes** and confirm.<br>2. Ask the scorer to refresh and score one more point. | The old code no longer works, and the scorer cannot score. |

## Journey D: a check-in volunteer on a busy morning

Needs: two testers, and a `QA-` tournament with at least 20 approved players.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| JD-01 | P1 | check-in PIN | 1. Signed out, open the check-in access page.<br>2. Enter the PIN. | You reach check-in without an account. |
| JD-02 | P1 | check-in PIN | 1. Check in 10 players as fast as you can.<br>2. Undo one of them. | The count is 9. Nothing is slow or skipped. |
| JD-03 | P1 | check-in PIN | 1. Two testers check in different players at the same time.<br>2. Both refresh. | Both see the same, correct list. |
| JD-04 | P2 | check-in PIN | 1. Try to open scoring and settings. | You cannot. |

## Journey E: pools, then a knockout

In pools, everyone in a small group plays everyone else. The best of each pool then play a knockout, where the loser is out.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| JE-01 | P1 | organizer | 1. Create a `QA-` tournament with one event that uses pools, then a knockout.<br>2. Add 12 players and make the pools. | Every player is in exactly one pool. |
| JE-02 | P1 | organizer | 1. Play or enter the results of every pool match. | After each result, the standings match your own count of wins. |
| JE-03 | P1 | organizer | 1. Make two players finish level on wins. | The tie is broken in the order the event's ranking rules show. |
| JE-04 | P1 | organizer | 1. Move to the knockout. | The right players go through. Nobody is missing or there twice. |
| JE-05 | P1 | organizer | 1. Play the knockout to the end. | There is one champion, and the public page shows them. |

## Journey F: a full tournament day, as a team

Needs: at least 5 testers at the same time, about 90 minutes, and one `QA-` tournament with 3 events, 30 or more players and 4 courts.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| JF-01 | P1 | summit-organizer | 1. Set everything up, make the draws and publish the schedule before the team starts. | Every event is ready to play. |
| JF-02 | P1 | check-in PIN | 1. One tester checks players in while the organizer calls matches. | Players who are checked in become available for matches without a delay. |
| JF-03 | P1 | scorekeeper PIN | 1. Two testers score matches on different courts at the same time. | No score appears on the wrong match. |
| JF-04 | P1 | summit-organizer | 1. Keep all 4 courts busy for 30 minutes. | Courts free up when a match ends. Nobody is called to two courts. |
| JF-05 | P2 | signed out | 1. One tester follows only the public page on a phone, as a parent would. | They can always tell who is playing, where, and what is next. |
| JF-06 | P2 | summit-organizer | 1. A player leaves in the middle of the day. Record a walkover (a win because the other side cannot play). | The opponent moves on and the rest of the day is not blocked. |
| JF-07 | P1 | summit-organizer | 1. One scorer entered the wrong winner. Correct the result. | The draw is right afterwards, and you are told what else changes. |
