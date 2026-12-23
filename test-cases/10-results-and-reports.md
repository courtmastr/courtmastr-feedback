# Results and reports
This area covers the leaderboard, exports, reports, the audit log, recent activity, and how a tournament is finished, reopened and removed. Use lakeside-owner and organizer to look at Lakeside Autumn Classic 2026. For every case that changes something, use a tournament that you created, with a name that starts with `QA-`.

Words used here:
- **Leaderboard**: the ranking of all players or pairs.
- **Tie-break**: the rule that decides the order when two sides have the same points.
- **Walkover**: a win without play, because the other side did not come or could not play.
- **Audit log**: the list of important changes, with who made them and when.

Good test data: a `QA-` tournament with one round robin division of 4 players (everyone plays everyone, 6 matches) and one knockout division of 4 players.

## Leaderboard
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| RES-01 | P1 | organizer | 1. Open your `QA-` tournament with some finished round robin matches.<br>2. Open **Leaderboard** in the menu.<br>3. Choose the round robin division.<br>4. Calculate the points by hand. | A win gives 2 points and a played loss gives 1 point. The columns P, W, L, Pts and +/- match your numbers. The highest points are first. |
| RES-02 | P1 | organizer | 1. Make two players finish with the same points, where one beat the other.<br>2. Make sure that no third player has the same points.<br>3. Open **Leaderboard** and refresh. | The player who won the match between the two is higher. Opening the row shows that the direct result decided the order. |
| RES-03 | P2 | organizer | 1. Open **Leaderboard** in a tournament with several divisions.<br>2. Choose one division, then **All events**.<br>3. Refresh the browser. | **All events** shows a combined list with a note that ranks across events are for reference only. After the refresh the same choice is still active. |
| RES-04 | P2 | organizer | 1. Open **Leaderboard** for a division with players who are out and players who are not.<br>2. Type part of a name in "Search participant".<br>3. Clear it and choose the status **Active**.<br>4. Choose **All** again. | The search shows only names with that text. **Active** hides players who are out. **All** brings every row back. |
| RES-05 | P3 | organizer | 1. Open **Leaderboard** and move the "Min matches" slider to 10.<br>2. Move it back to 0. | If nobody has played 10 matches, the page says "No participants match the current filters." At 0 the list is complete again. |
| RES-06 | P2 | organizer | 1. Open **Leaderboard** in a `QA-` tournament where no match is finished. | The page says "No results yet" and "Standings appear after the first finished match." There is no error. |
| RES-07 | P2 | lakeside-scorer | 1. Open Lakeside Autumn Classic 2026.<br>2. Open **Leaderboard**. | The leaderboard opens. A scorer can read it but finds no button to change a result there. |

## Leaderboard export
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| RES-08 | P1 | organizer | 1. Open **Leaderboard** and choose one division.<br>2. Click **Export**, then **Export CSV**.<br>3. Open the file in a spreadsheet program. | A CSV file downloads. It has one row for each player or pair. Rank, name, played, won, lost and points match the screen. |
| RES-09 | P2 | organizer | 1. Search for one name so that one row is left.<br>2. Export CSV again. | The file holds the full list of the chosen division, not only the row on the screen. |
| RES-10 | P3 | organizer | 1. Click **Export**, then **Export JSON**. JSON is a text file for other programs.<br>2. Open the file in a text editor. | A file that ends in `.json` downloads. It is not empty and it holds the names from the leaderboard. |

## Reports
There is no menu item for this page. Open the tournament, then add `/reports` after the tournament ID in the address bar.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| RES-11 | P1 | organizer | 1. Open the reports page of your `QA-` tournament.<br>2. Count the registrations, the checked-in players and the finished matches yourself.<br>3. Compare. | The page title is "Tournament Reports". The numbers in Registrations, Participation Rate and Match Completion match your count. |
| RES-12 | P2 | organizer | 1. Score one match live from start to end and note the time it took.<br>2. Open the reports page and find the match durations. | The average, shortest and longest times are shown and are close to your note. If no match has a time, the page says "Not enough data yet". |
| RES-13 | P2 | organizer | 1. Open the reports page.<br>2. Click **Export CSV**.<br>3. Open the file. | A message says "Summary report exported". The numbers in the file match the page. There is one line for each division at the end. |
| RES-14 | P1 | lakeside-scorer | 1. Open Lakeside Autumn Classic 2026.<br>2. Add `/reports` after the tournament ID in the address bar and press Enter. | The report does not open. A message says that the page is for tournament organizers. |

## Results after a correction
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| RES-15 | P1 | organizer | 1. In your `QA-` round robin division, finish a match and note the leaderboard.<br>2. Open the finished match and click **Correct Score**.<br>3. Change the game scores so that the other side wins.<br>4. Choose a reason and save.<br>5. Open **Leaderboard** and the public page. | The leaderboard shows the new winner with 2 points and the new loser with 1 point. The public page shows the new score within about one minute. The match is counted once, not twice. |
| RES-16 | P2 | organizer | 1. Open a finished match and click **Correct Score**.<br>2. Change a game score but give no reason.<br>3. Click **Discard**. | You cannot save without a reason. After **Discard** the old score is still there. |

## Audit log and activity
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| RES-17 | P1 | organizer | 1. Do RES-15 first.<br>2. On the tournament dashboard, open the menu with more actions and choose **Audit Log**.<br>3. Find the score correction. | The newest entries are first. The entry shows the time, your name, the old and the new score, and the reason. |
| RES-18 | P2 | organizer | 1. Open **Audit Log**.<br>2. Search for a player name or a word from an entry.<br>3. Clear the search, then choose **Score Corrected** as the action.<br>4. Change the order to **Oldest First**. | The list changes after each step and shows only matching entries. The oldest entry is first after step 4. |
| RES-19 | P1 | lakeside-checkin | 1. Open Lakeside Autumn Classic 2026.<br>2. Add `/audit` after the tournament ID in the address bar and press Enter. | The audit log does not open. A message says that the page is for tournament organizers. |
| RES-20 | P3 | organizer | 1. Do two or three actions in your `QA-` tournament, for example add a registration and finish a match.<br>2. Open the club dashboard.<br>3. Look at "Recent activity". | New activity is under **Today** with the time. Older activity is under **Yesterday** or its date. |

## Finish, reopen and remove
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| RES-21 | P1 | organizer | 1. Finish every match in a live `QA-` tournament.<br>2. Open **Match Control** and click **Complete tournament**.<br>3. Read the window, then confirm. | The window says that all matches are finished and that results become final. After confirming, the state is **Completed**. The public page shows **Completed** and all results are still there. |
| RES-22 | P1 | organizer | 1. Use a live `QA-` tournament with matches not played and no match on a court.<br>2. In **Match Control**, open the menu next to the state and choose **Complete tournament**.<br>3. Try to confirm without ticking the box.<br>4. Click **Cancel**. | The window says "Complete with matches unfinished?" and gives the number of matches not played. **Complete anyway** is disabled until you tick the box. After **Cancel** the tournament is still Live. |
| RES-23 | P1 | organizer | 1. Start a match in a live `QA-` tournament and leave it on the court.<br>2. Try to complete the tournament. | The tournament is not completed. A message asks you to finish, undo or reset the match first. The state stays **Live** and the score is not lost. |
| RES-24 | P2 | organizer | 1. Open **Match Control** of a completed `QA-` tournament.<br>2. Open the menu next to the state and choose **Reopen tournament**, then confirm.<br>3. Correct one score.<br>4. Complete the tournament again. | A message says "Tournament reopened. It is Live again." The correction can be saved. After the second completion the corrected result is shown everywhere. |
| RES-25 | P1 | organizer | 1. On the dashboard of a live `QA-` tournament, choose **Delete Tournament** and confirm.<br>2. Complete the tournament.<br>3. Delete it again and confirm.<br>4. Open its public page. | A live tournament is not deleted and an error message appears. A completed one is deleted, and the message is "Tournament deleted successfully". It is gone from the list, and the public page says "Tournament not found". |
