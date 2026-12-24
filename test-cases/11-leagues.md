# Leagues
This area covers club leagues: players, sessions, lineups, fixtures, results and the season table. Use riverside-owner or riverside-organizer, and always make your own league with a name that starts with `QA-`.

What a league is in this app:
- A **league** is a group of club members who play on several club nights during a season. It is not a knockout. Nobody goes out.
- A **session** is one club night.
- Players are put in **groups of four**. Each group plays 3 doubles matches, so that everyone plays once with each of the other three.
- For players A, B, C and D the matches are: A and B against C and D, then A and C against B and D, then A and D against B and C.
- One of these matches is called a **fixture**. A fixture is one game to 21 points.
- The **lineup** is the ordered list of people who play tonight. The first four are group 1, the next four are group 2.
- **Lock** means that the lineup is fixed and fixtures can be made. **Standby** means that a person is here but is not in the lineup.
- Each person gets their own row in the table. The order is: most fixtures won, then best point difference.

Test league for these cases: make `QA-League-` and your initials, with 9 players and 2 courts. Add courts on the **Courts** page. Then open **Match Control** and move the league forward one step at a time until its state is **Live**. Use today as the day of the session.

## Create a league
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| LEAGUE-01 | P1 | riverside-organizer | 1. Open **Tournaments** and click **New league**.<br>2. Type the league name and a venue.<br>3. Keep the dates and click **Create league**. | The season starts today and ends 3 months later by default. A message says "League created" and the league page opens. The league is in the **Tournaments** list with the label "League". |
| LEAGUE-02 | P2 | riverside-organizer | 1. Open **New league**.<br>2. Leave the name empty and look at **Create league**.<br>3. Type a name and set "Season ends" to a day before "Season starts".<br>4. Click **Cancel**. | **Create league** is disabled in steps 2 and 3. The page says "Ends after it starts" for the wrong date. After **Cancel** no league was made. |
| LEAGUE-03 | P1 | riverside-scorer | 1. Sign in.<br>2. Open the site address followed by `/leagues/create`. | The page does not open. A message says that it is for tournament organizers. |

## Players
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| LEAGUE-04 | P1 | riverside-organizer | 1. Open the league and click **Add player**.<br>2. Choose **From the club** and pick a person.<br>3. Add the player.<br>4. Click **Add player** again and look for the same person. | A message says "Player added to the league" and the number next to "Players" goes up by 1. The same person cannot be picked a second time. |
| LEAGUE-05 | P1 | riverside-organizer | 1. Click **Add player** and choose **New player**.<br>2. Try to add the player with an empty last name.<br>3. Fill in both names, leave the email empty, and add the player. | You cannot add a player without both names. With both names the player is added. The email is optional. |
| LEAGUE-06 | P2 | riverside-organizer | 1. Add a player who has not played.<br>2. Click the remove button in that row, then cancel.<br>3. Click it again and confirm. | The window asks "Remove" and the name of the player. After cancel the player is still there. After confirming, a message says "Player removed from the league". |
| LEAGUE-07 | P2 | riverside-organizer | 1. Use a league where fixtures were already published.<br>2. Try to remove a player who is in one of these fixtures. | The player is not removed and a message explains why. The fixtures and results do not change. |

## Sessions and attendance
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| LEAGUE-08 | P1 | riverside-organizer | 1. Open the league and click **New session**.<br>2. Leave the name empty, choose today, and keep the times.<br>3. Create the session. | The times are 18:00 to 21:00 by default. A message says "Session created". The first session gets the name "Session 1" and the state **Open**. |
| LEAGUE-09 | P2 | riverside-organizer | 1. Click **New session**.<br>2. Set "Ends" to a time before "Starts". | An error is shown and the session cannot be created. |
| LEAGUE-10 | P1 | riverside-organizer | 1. Open the session.<br>2. In **Attendance**, click 8 names under "Not here yet".<br>3. Refresh the browser. | Each name moves to the lineup. The text shows "8 here" and the number of people not here yet. The same people are here after the refresh. |
| LEAGUE-11 | P2 | riverside-organizer | 1. Mark a ninth person as here while the session is **Open**.<br>2. Look at the lineup.<br>3. Click the X on the name of that person in "Here, not in the lineup". | The ninth person is under "No fixtures (needs four)". After the X, the person is back under "Not here yet". |

## Lineup
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| LEAGUE-12 | P1 | riverside-organizer | 1. With 8 people here, use the up and down arrows to change the order.<br>2. Move the fifth person to place four.<br>3. Click the X of one person in the lineup, then click that name under "Left out". | The groups change with the order. The first four are always group 1. The person you took out is under "Left out:" and returns to the end of the list after the click. |
| LEAGUE-13 | P1 | riverside-organizer | 1. Use a session with only 3 people here.<br>2. Look at **Lock lineup**.<br>3. Mark one more person as here. | **Lock lineup** is disabled with 3 people. It becomes active with 4 people. |
| LEAGUE-14 | P1 | riverside-organizer | 1. With 8 people in the lineup, click **Lock lineup**.<br>2. Read the window and cancel.<br>3. Click **Lock lineup** again and confirm. | The window says that 2 groups of four will play and that later arrivals wait on standby. After cancel the session is still **Open**. After confirming, a message says "Lineup locked" and the state is **Lineup locked**. |
| LEAGUE-15 | P1 | riverside-organizer | 1. Lock the lineup.<br>2. Mark another person as here. | The person is under "Here, not in the lineup" with the label "late". The locked groups do not change. |
| LEAGUE-16 | P1 | riverside-organizer | 1. Lock the lineup and publish the fixtures. Do not start any.<br>2. Click **Change lineup**.<br>3. Replace one person with the late person.<br>4. Lock the lineup again.<br>5. Before you publish, try to put one of the old fixtures on a court.<br>6. Click **Publish onto courts**. | A message says "Lineup open for changes. Results wait until it is locked again." The publish button is there after the new lock. In step 5 a fixture with the old person is refused. After publishing, the groups and the fixtures show the new person and not the old one. |
| LEAGUE-34 | P1 | riverside-organizer | 1. Lock the lineup, publish the fixtures and do not start any.<br>2. Click **Change lineup**, swap two people between groups and lock again.<br>3. Click **Publish onto courts**. | The publish button is there after the second lock. After publishing, the fixtures show the new pairs. |
| LEAGUE-35 | P1 | riverside-organizer | 1. Lock a lineup of 8 people and publish the fixtures. Do not start any.<br>2. Click **Change lineup**, keep only 4 people and lock again.<br>3. Click **Publish onto courts**. | Only the 3 fixtures of the one group are left. The others are gone from the session and from Match Control. |
| LEAGUE-36 | P1 | riverside-organizer | 1. Lock a lineup and publish the fixtures.<br>2. In the session, mark one person of a fixture that has not started as absent (the x next to their name).<br>3. In Match Control, try to put that fixture on a court. Then use Auto-assign, if it is on. | The fixture does not go on a court. The message says that someone withdrew or is absent. Fixtures without that person can still be played. |
| LEAGUE-17 | P1 | riverside-organizer | 1. Finish the first fixture of group 1.<br>2. Click **Change lineup**.<br>3. Move one person from group 1 to group 2 and try to lock. | The lock is refused. A message says that the lineup changes the pairs of a fixture that has already started. The finished result is not lost. |
| LEAGUE-18 | P2 | riverside-organizer | 1. Start a fixture on a court.<br>2. Open the session and click **Change lineup**. | The change is refused, because a fixture is on a court. The lineup stays locked and the score does not change. |

## Fixtures and scores
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| LEAGUE-19 | P1 | riverside-organizer | 1. Open a session with the lineup not locked and look at **Fixtures**.<br>2. Lock 8 people.<br>3. Click **Publish onto courts**. | Before the lock there is no publish button. After publishing, the message is "6 fixtures are on the courts." The table shows 2 groups with 3 rounds each. |
| LEAGUE-20 | P2 | riverside-organizer | 1. Make a session that is only 30 minutes long.<br>2. Lock 8 people and click **Publish onto courts** with 1 court in the league. | A message says how many fixtures are on the courts and how many did not fit in the court time of the league. **Publish onto courts** is still there for the rest. |
| LEAGUE-21 | P1 | riverside-organizer | 1. After publishing, open **Match Control**. If it asks you to publish the schedule, do so.<br>2. Put a fixture on a court and start it.<br>3. Click **Enter final score**, enter 21-10 and save.<br>4. Open the session. | The fixture shows **Playing** while it is on, and then **Done**. The session table shows 1 win for both people of the winning pair, with +11. |
| LEAGUE-22 | P1 | riverside-organizer | 1. Use one group with players A, B, C and D in this order.<br>2. Enter: A and B win 21-10, A and C win 21-15, A and D win 21-12.<br>3. Read the session table. | A is first with 3 wins and +26. B is second with 1 win and -4. D is third with 1 win and -8. C is fourth with 1 win and -14. |
| LEAGUE-23 | P2 | riverside-organizer | 1. Use a new session with one group.<br>2. Finish only the first fixture, 21-15.<br>3. Read the session table. | The two winners share rank 1. The two losers share rank 3. There is no rank 2. |
| LEAGUE-24 | P2 | riverside-organizer | 1. Record a walkover for one fixture on its scoring page.<br>2. Read the session table. | The side that was here gets 1 played and 1 won for each person. No points are added for or against. The absent side gets nothing for this fixture. |

## Close and reopen a session
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| LEAGUE-25 | P1 | riverside-organizer | 1. Finish all fixtures of the session.<br>2. Click **Close session** and confirm.<br>3. Open the league page. | A message says "Session closed; the table is saved". The session shows **Closed**. The "Season table" now includes these results. |
| LEAGUE-26 | P1 | riverside-organizer | 1. Use a session with 2 fixtures not played and none on a court.<br>2. Click **Close session** and read the window.<br>3. Confirm. | The window says "2 fixtures were not played and count for nobody." The session closes and these fixtures add nothing to the table. |
| LEAGUE-27 | P1 | riverside-organizer | 1. Start a fixture and leave it on the court.<br>2. Look at **Close session**. | **Close session** is disabled. The page says "Still playing on" and the court, and asks you to close after the games finish. |
| LEAGUE-28 | P1 | riverside-organizer | 1. Close a session.<br>2. Find one of its finished fixtures and try to correct the score.<br>3. Look for buttons to change attendance or the lineup in the session. | The correction is refused with a message that the session is closed. The table does not change. You cannot change the lineup. |
| LEAGUE-29 | P1 | riverside-organizer | 1. Open a closed session and click **Reopen**.<br>2. Leave "Reason" empty and try to confirm.<br>3. Type a reason and confirm.<br>4. Open the league page. | Without a reason the session stays closed and the page asks for one. With a reason, the message is "Session reopened" and the state is **Lineup locked**. The results leave the season table until the session is closed again. |
| LEAGUE-30 | P1 | riverside-organizer | 1. In the reopened session, use the group from LEAGUE-22.<br>2. Correct the first fixture from 21-10 to 10-21.<br>3. Close the session and open the league page. | The order is now D, C, A, B. D, C and A have 2 wins each and B has none. The history in the session shows your reason and that the table was saved 2 times. |

## Season table and access
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| LEAGUE-31 | P1 | riverside-organizer | 1. Close two sessions with some of the same people.<br>2. Add the two session tables by hand.<br>3. Compare with the "Season table". | Played, won and point difference of each person are the sum of the two sessions. A session that is still open is not included. |
| LEAGUE-32 | P1 | riverside-organizer | 1. Open the live `QA-` league and click **Public Schedule** in the menu.<br>2. Copy the address and open it in a private window.<br>3. After another session is closed, refresh the page. | The page shows the season table with names only, and the number of sessions. There are no division names and no **Bracket** tab. Before the first session is closed, it says "The table appears once the first session is closed." The refresh shows the new totals. |
| LEAGUE-33 | P1 | outsider | 1. Sign in.<br>2. Open the staff address of the `QA-` league: the site address, then `/tournaments/`, the league ID, then `/league`. | The staff page of the league does not open. A message says that the page is for tournament staff. No player list is shown. |
