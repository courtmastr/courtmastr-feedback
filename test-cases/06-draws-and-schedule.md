# Draws and schedule

This area covers making draws (who plays whom), pools, the knockout stage and planning matches on courts and times. Use `organizer` in your own `QA-` tournaments, with new test players for each category; the Lakeside owner, the Lakeside scorer and a signed-out browser are used for a few checks.

## Seeding

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DRAW-01 | P1 | organizer | 1. In your `QA-` tournament, add a Single Elimination category with Enable Seeding on. A seed is a rank given to a strong player.<br>2. Add and approve 8 entries.<br>3. On the Categories page, open the three-dot menu of the category and choose Seeds.<br>4. Press Auto-assign Top 4, then Done.<br>5. Open Seeds again. | The Manage Seeds window shows "8 players". You see "Auto-assigned top 4 seeds". The first 4 players in the list have seeds 1 to 4 and the others show Unseeded. This is the same after you open it again. |
| DRAW-02 | P2 | organizer | 1. Open Manage Seeds for a category with 8 approved entries and no draw.<br>2. Press Auto-assign All.<br>3. Press Clear All. | First you see "Auto-assigned all 8 seeds" and seeds 1 to 8 with no repeats. Then you see "All seeds cleared" and every player shows Unseeded. |
| DRAW-03 | P2 | organizer | 1. Open Manage Seeds when players A, B and C have seeds 1, 2 and 3.<br>2. Type 1 for an unseeded player D and press Enter. | D gets seed 1. A moves to 2, B to 3 and C to 4. No seed number is used twice. |
| DRAW-04 | P3 | organizer | 1. Open Manage Seeds.<br>2. Type a new number for a player, but do not press Enter.<br>3. Press the Esc key. | The typed number goes away and the old value comes back. Nothing is saved. |
| DRAW-05 | P2 | organizer | 1. Open Manage Seeds and set one seed.<br>2. Refresh the browser page.<br>3. Open Manage Seeds again. | The seed you set is still there. |
| DRAW-06 | P2 | organizer | 1. Add a category with Enable Seeding on and 6 entries. Approve 4 and leave 2 pending.<br>2. Look at the category card.<br>3. Open Manage Seeds. | Only the 4 approved players are in the list. The card warns that 2 are pending and will not be in the bracket until approved. |
| DRAW-07 | P3 | organizer | 1. Add a category with Enable Seeding on and only 3 approved entries.<br>2. Open its three-dot menu on the Categories page. | There is no Seeds choice in the menu. It appears when the category has 4 approved entries. |

## Single elimination and byes

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DRAW-08 | P1 | organizer | 1. Add a Single Elimination category (one loss and you are out) with 8 approved entries. Seed them 1 to 8.<br>2. On the Categories page, press Generate Bracket on its card. | You see "Bracket generated successfully!" and the Brackets page opens. Round 1 has 4 matches: seeds 1 v 8, 4 v 5, 2 v 7 and 3 v 6. There are 3 rounds and 7 matches in total. |
| DRAW-09 | P1 | organizer | 1. Add a Single Elimination category with 5 approved entries. Seed them 1 to 5.<br>2. Read the message on the card.<br>3. Press Generate Bracket. | The card says that 5 players will create a bracket of 8 with 3 byes. A bye means the player goes to the next round without playing. Seeds 1, 2 and 3 get the byes. Only 1 match is played in round 1: seed 4 v seed 5. In total 4 matches are played. |
| DRAW-10 | P2 | organizer | 1. Add a Single Elimination category with exactly 2 approved entries.<br>2. Press Generate Bracket on its card.<br>3. Look at the draw. | The draw has 1 match, the final. There are no byes. |
| DRAW-11 | P2 | organizer | 1. Add a Single Elimination category with exactly 3 approved entries.<br>2. Press Generate Bracket on its card.<br>3. Look at the draw. | The draw has 1 bye and 2 rounds. One match is played in round 1, then the final. In total 2 matches are played. |
| DRAW-12 | P2 | organizer | 1. Add a Single Elimination category with exactly 6 approved entries.<br>2. Press Generate Bracket on its card.<br>3. Look at the draw. | The draw has 2 byes and 3 rounds. In round 1, 2 matches are played. In total 5 matches are played. No player starts in two places. |
| DRAW-13 | P2 | organizer | 1. Add a Single Elimination category with exactly 7 approved entries.<br>2. Press Generate Bracket on its card.<br>3. Look at the draw. | The draw has 1 bye and 3 rounds. In round 1, 3 matches are played. In total 6 matches are played. |
| DRAW-14 | P2 | organizer | 1. Add a Single Elimination category with exactly 9 approved entries.<br>2. Press Generate Bracket on its card.<br>3. Look at the draw. | The draw has 16 places, 7 byes and 4 rounds. In round 1, only 1 match is played. In total 8 matches are played. |
| DRAW-15 | P2 | organizer | 1. Add a Single Elimination category with exactly 16 approved entries.<br>2. Press Generate Bracket on its card.<br>3. Look at the draw. | The draw is full, with no byes. It has 4 rounds, 8 matches in round 1 and 15 matches in total. |
| DRAW-16 | P1 | organizer | 1. Add a Single Elimination category with only 1 approved entry.<br>2. Look at the card and its three-dot menu. | Generate Bracket is not offered. You cannot make a draw with fewer than 2 approved entries. |
| DRAW-17 | P2 | organizer | 1. Add a Single Elimination category with 5 entries. Approve 4 and leave 1 pending.<br>2. Press Generate Bracket. | The draw has only the 4 approved players. The pending player is not in it. |

## Double elimination and round robin

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DRAW-18 | P1 | organizer | 1. Add a Double Elimination category (a player is out after 2 losses) with 4 approved entries.<br>2. Generate the bracket.<br>3. Play every match. Let the player without a loss win the grand final. | A player who loses once moves to the losers side and plays again. A player who loses twice is out. In total 6 matches are played. No second grand final is needed. |
| DRAW-19 | P2 | organizer | 1. Make another Double Elimination category with 4 approved entries and generate the bracket.<br>2. Play it so that the player from the losers side wins the first grand final. | A second grand final must now be played, because both players have one loss. In total 7 matches are played. The winner of the second grand final is the champion. |
| DRAW-20 | P1 | organizer | 1. Add a Round Robin category (everyone plays everyone) with 5 approved entries.<br>2. Generate the draw.<br>3. Count the matches on the Brackets page. | There are 10 matches. Every player meets each other player exactly once. |
| DRAW-21 | P2 | organizer | 1. Generate the draw for a Round Robin category with 2 approved entries.<br>2. Generate the draw for a Round Robin category with 6 approved entries. | With 2 entries there is 1 match. With 6 entries there are 15 matches. |

## Making a draw again

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DRAW-22 | P1 | organizer | 1. Open the Categories page for a category with a Single Elimination draw. Its schedule must not be published.<br>2. In its three-dot menu choose Regenerate Bracket.<br>3. Read the window and press Cancel. | The window "Regenerate Bracket?" warns that every match of this draw is deleted with its scores and results. After Cancel, the draw and scores are the same as before. |
| DRAW-23 | P1 | organizer | 1. Generate a Single Elimination draw with 8 seeded players. Do not start a match.<br>2. In the three-dot menu choose Regenerate Bracket, then confirm.<br>3. Enter one result, then open the three-dot menu again. | You see a message that starts with "Bracket regenerated successfully!". There is one new draw with the same 8 players and seeds. After the result, Regenerate Bracket is no longer in the menu and the result is still there. |
| DRAW-24 | P2 | organizer | 1. Generate a bracket and publish its schedule.<br>2. Open the three-dot menu of the category. | Regenerate Bracket is not in the menu while the schedule is published. |
| DRAW-25 | P2 | organizer | 1. Generate a bracket for a category.<br>2. Look at the buttons on its card and in its three-dot menu. | Generate Bracket is no longer offered, so you cannot put a second draw on top of the first one. Delete Category cannot be used now. |
| DRAW-26 | P1 | lakeside-owner and organizer | 1. Open the Categories page of the same `QA-` tournament in two browsers, one for each login.<br>2. Prepare a category with 8 approved entries and no draw.<br>3. Press Generate Bracket in both browsers at almost the same time.<br>4. Refresh both. | Only one draw is made. The other person may see an error message. Both browsers show the same draw after the refresh, and no match is doubled. |

## Pools and standings

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DRAW-27 | P1 | organizer | 1. Add a Pool Play to Elimination category with Teams per Pool set to 4. A pool is a small group where everyone plays everyone.<br>2. Add 8 approved entries and seed them. Keep the draw method Balanced (Serpentine).<br>3. Press Generate Pools.<br>4. Open the Pool Play tab on the Brackets page. | There are 2 pools with 4 players each and 12 matches in total. Seeds 1 and 2 are in different pools. There is no knockout draw yet. |
| DRAW-28 | P2 | organizer | 1. Add a Pool Play to Elimination category with Teams per Pool 4 and 5 approved entries. Generate the pools.<br>2. Do the same with 9 approved entries in another category. | With 5 entries there are 2 pools (3 and 2 players) and 4 matches to play. With 9 entries there are 3 pools of 3 players and 9 matches to play. |
| DRAW-29 | P2 | organizer | 1. Generate pools, but do not publish the schedule or play a match.<br>2. In the three-dot menu choose Regenerate Pools.<br>3. Confirm in the window. | The window warns that scores and schedule times will be lost. Then you see "Pools regenerated successfully!". Every player is in exactly one pool. |
| DRAW-30 | P1 | organizer | 1. Generate pools and finish one pool match.<br>2. Open the three-dot menu of the category. | Regenerate Pools is not in the menu. The pools and the result are still there. |
| DRAW-31 | P1 | organizer | 1. Make one pool of 3 players: A, B and C.<br>2. Enter A beats B 21-10, 21-10.<br>3. Enter B beats C 21-10, 21-10.<br>4. Enter C beats A 21-19, 21-19.<br>5. Open the Standings tab. | Each player has 1 win, 1 loss and 3 match points (a win gives 2, a loss gives 1). The game difference is 0 for all. The point difference decides: A is first (+18), B is second (0), C is third (-18). |
| DRAW-32 | P1 | organizer | 1. Make one pool of 4 players: A, B, C and D.<br>2. Enter A beats B 2 games to 1, A beats C 2-1 and D beats A 2-0.<br>3. Enter B beats C 2-0, B beats D 2-0 and C beats D 2-0.<br>4. Open the Standings tab. | A and B both have 2 wins. A is first because A won the match against B, even though B has a better game difference. C is third and D is fourth. |

## From pools to the knockout

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DRAW-33 | P1 | organizer | 1. Play all matches of a category with 2 pools of 4.<br>2. On the Categories page press Advance to Elimination.<br>3. Choose the ranking method Top N per Pool and 2 qualifiers per pool.<br>4. Read the preview, then press Create knockout draw. | The preview marks 4 players as Advances and 4 as Eliminated. You see "Bracket generated — 4 players advancing". The semi-finals are the Pool 1 winner v the Pool 2 second, and the Pool 2 winner v the Pool 1 second. |
| DRAW-34 | P2 | organizer | 1. Open Advance to Elimination for a finished pool stage and choose Global Top N.<br>2. Lower the number of players advancing as far as you can.<br>3. Raise it as far as you can.<br>4. Press Cancel. | You cannot go below 2 or above the number of players. The preview changes each time. After Cancel there is no knockout draw. |
| DRAW-35 | P2 | organizer | 1. Make one pool of 3 players: A, B and C.<br>2. Enter A beats B, B beats C and C beats A, all 21-15, 21-15.<br>3. Open Advance to Elimination and choose Top N per Pool with 2 qualifiers. | The window says that the players are level and asks you to choose who advances. Create knockout draw stays off until you choose the players or press Draw lots. |
| DRAW-36 | P2 | organizer | 1. Create the knockout draw from the pools.<br>2. On the Brackets page, open the Pool Play tab and then the Bracket tab.<br>3. Refresh the page and open both tabs again. | The Bracket tab shows the knockout draw. The Pool Play tab still shows the pool results, and they have not changed. |
| DRAW-37 | P3 | organizer | 1. Finish all pool matches in a Pool Play to Elimination category with 8 players, but do not create the knockout draw.<br>2. Click the button Setup & Generate Levels. Levels split players into groups of similar strength.<br>3. Set 2 levels and the mode Global Bands. Enter the counts 4 and 3.<br>4. Change the counts to 4 and 4, then press Generate Levels. | With 4 and 3 there is a warning that the counts must total 8, and Generate Levels is off. With 4 and 4 you see "Level brackets generated successfully". The Brackets page then has a list named "Select Level Bracket (Optional)".  |
| DRAW-41 | P1 | organizer | 1. Finish all pool matches in another Pool Play to Elimination category with 8 players.<br>2. Click Setup & Generate Levels, keep the mode By Pool Position and press Generate Levels.<br>3. Before you publish or play a level match, open the three-dot menu and choose Remove Level Brackets. Confirm.<br>4. Generate the levels again. | Step 2 shows "Level brackets generated successfully". Step 3 shows "Level brackets removed. You can generate levels again." The pool results are kept, and step 4 works. |

## Looking at a draw

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DRAW-38 | P1 | lakeside-scorer | 1. Open the Brackets page of Lakeside Autumn Classic 2026.<br>2. Choose a category that has a draw.<br>3. Look for a button that makes, changes or deletes a draw. | You can read the draw. There is no button to make, change or delete it. |
| DRAW-39 | P2 | organizer | 1. Open the Brackets page of a category with a draw in one browser window.<br>2. In a second window, finish a match of that category.<br>3. Go back to the first window and wait. Do not refresh. | The result appears and the winner moves to the next match without a refresh. |
| DRAW-40 | P3 | organizer | 1. Open the Brackets page and choose no category.<br>2. Choose a category that has no draw yet. | First you see "Select a category to view its bracket". Then you see a clear message that there is no bracket or pool draw yet, not a broken page. |

## Planning a day

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCHED-01 | P1 | organizer | 1. In your `QA-` tournament with 2 courts and a draw of 8, open the Planner.<br>2. Choose the day, add the category and keep the other settings.<br>3. Press Preview.<br>4. Refresh the page. | Preview says how many matches would be planned and shows them in the grid. After the refresh they are gone, because Preview saves nothing. |
| SCHED-02 | P1 | organizer | 1. Set up the same plan again.<br>2. Press Apply.<br>3. Refresh the page. | You see "Schedule applied for" and the day. The matches are in the grid as Draft and are still there after the refresh. No court has two matches at the same time. |
| SCHED-03 | P2 | organizer | 1. Open the Planner and leave out every category. Press Preview.<br>2. Add a category and set End earlier than Start. Press Preview. | First you see "Pick at least one category." Then you see "The end time must be after the start time." Nothing is planned. |
| SCHED-04 | P2 | organizer | 1. Set Match length to 0 and press Preview.<br>2. Set Match length to 601 and press Preview.<br>3. Set Match length to 30 and Rest between matches to 601. Press Preview. | For 0 and 601 you see "Match length must be 1 to 600 minutes." For the rest time you see "Rest must be 0 to 600 minutes." |
| SCHED-05 | P2 | organizer | 1. Use a draw of 8 with 1 court.<br>2. Set Start 09:00, End 10:00 and Match length 30.<br>3. Press Preview. | No more than 2 matches are planned, all between 09:00 and 10:00. The others are in the "Not planned" list, each with a reason. |
| SCHED-06 | P1 | organizer | 1. Put the same player in two categories and generate both draws.<br>2. Plan both categories on one day with Rest between matches 15.<br>3. Press Apply and check every match of that player. | The player is never on two courts at once. There are at least 15 minutes between the end of one match and the start of the next. |
| SCHED-07 | P2 | organizer | 1. Plan 2 categories with 2 courts and choose One after another. Press Preview.<br>2. Choose Split courts with Borrow idle courts off. Press Preview. | With One after another, the first category in the list has priority. With Split courts, each category uses its own court. |
| SCHED-08 | P2 | organizer | 1. Plan a Single Elimination draw of 8 and press Apply.<br>2. Look at the semi-finals and the final in the grid. | Later rounds also have times, before the players are known. They show a placeholder instead of names. Each later round starts after the matches that lead to it have ended. |
| SCHED-09 | P2 | organizer | 1. Plan a Single Elimination draw with 5 entries and press Apply.<br>2. Count the planned matches. | 4 matches are planned. The 3 byes have no time and no court. |
| SCHED-10 | P3 | organizer | 1. Apply a plan.<br>2. Press Export to Excel.<br>3. Open the file. | The file has the same matches, courts and times as the grid. |

## Moving and locking matches

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCHED-11 | P1 | organizer | 1. Apply a plan that leaves free time on a court.<br>2. On a draft match press "Move this match".<br>3. Choose another court and a free time. Press Save.<br>4. Refresh the page. | You see "Match moved". The match is at the new court and time, also after the refresh. |
| SCHED-12 | P1 | organizer | 1. Open "Move this match" for a draft match.<br>2. Choose the court and start time of another match with different players. Press Save. | The move is refused. The message says which match has the court. The match stays where it was. |
| SCHED-13 | P1 | organizer | 1. Find a player with two planned matches in different categories.<br>2. Move one of them to a free court at the same time as the other. Press Save. | The move is refused because the player is already playing at that time. You cannot choose to do it anyway. |
| SCHED-14 | P2 | organizer | 1. Find a player with two planned matches.<br>2. Move one so that it starts 5 minutes after the other ends, on a free court. Press Save.<br>3. In the "Move anyway?" window leave the reason empty.<br>4. Press Cancel. | The window says that the player would not get the minimum rest. Without a reason you cannot continue. After Cancel the match has not moved. |
| SCHED-15 | P2 | organizer | 1. Do the same move as in SCHED-14.<br>2. Enter a reason and press Move anyway. | The match moves to the new time. |
| SCHED-16 | P1 | organizer | 1. Press the lock icon on a draft match.<br>2. Try to move this match to a free time.<br>3. Change the start time of the plan and press Apply again. | The move is refused until you unlock the match. After Apply, the locked match has the same court and time as before. The other draft matches are planned again around it. |
| SCHED-17 | P2 | organizer | 1. Open "Move this match" for a draft match.<br>2. Press Take off the plan.<br>3. In the list of matches not yet scheduled, choose the match.<br>4. Pick a court and time and press Save. | You see "Match taken off the plan" and the match is in the not yet scheduled list. After Save it is in the grid again. |

## Court time

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCHED-18 | P2 | organizer | 1. In the Planner, find the Court time card. Court time is the period when your tournament may use a court.<br>2. Add Court 1 from 09:00 to 12:00.<br>3. Try to move a match to Court 1 at 13:00. | You see "Court time added". The move is refused, because it is outside the court time of the tournament for that day. |
| SCHED-19 | P2 | organizer | 1. Add Court time for a court and plan one match inside it.<br>2. Try to remove that Court time. | It is refused. The message says that 1 planned match is in this time and that you must move it first. |

## Publishing and delays

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCHED-20 | P1 | organizer, then signed out | 1. As organizer, apply a plan but do not publish it.<br>2. Signed out, open the public schedule of the tournament.<br>3. As organizer, press Publish for the category in the Planner.<br>4. Refresh the public page. | Before Publish, the times are not on the public page. After Publish, the public page shows the same courts and times as the Planner. |
| SCHED-21 | P1 | organizer, then signed out | 1. Publish a category in the Planner.<br>2. Press Unpublish for it.<br>3. Look at the grid.<br>4. Signed out, refresh the public schedule. | The matches are Draft again and keep their court and time in the Planner. The public page no longer shows those times. |
| SCHED-22 | P2 | organizer | 1. Publish a category.<br>2. Press "Move this match" on a published match.<br>3. Try to save a new time, then try to take it off the plan. | Both are refused. You are told to unlock or unpublish it first. |
| SCHED-23 | P2 | organizer | 1. Publish the schedule of a category.<br>2. On the Categories page open its three-dot menu and choose Unpublish Schedule.<br>3. Open the Planner. | You see that the published schedule was cleared for matches that have not started. In the Planner these matches have no time. Finished matches and matches on court do not change. |
| SCHED-24 | P2 | organizer, then signed out | 1. Plan and publish one match that starts 5 minutes from now.<br>2. Do not start it. Wait until 5 minutes after its start time.<br>3. Signed out, open the public schedule. | The match is marked Delayed. |

## Two organizers and access

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCHED-25 | P2 | lakeside-owner and organizer | 1. Open the Planner for the same `QA-` tournament and day in two browsers.<br>2. Move a match in the first browser.<br>3. In the second browser, without a refresh, move a different match to the same court and time. | The second move is refused with a clear reason. No court has two matches at once. Both browsers show the same plan after a refresh. |
| SCHED-26 | P1 | lakeside-scorer, then signed out | 1. Copy the address of the Planner of Lakeside Autumn Classic 2026 from an organizer.<br>2. Open it as lakeside-scorer.<br>3. Sign out and open it again. | The scorer cannot open the Planner. When signed out, you are sent to the sign-in page. |
