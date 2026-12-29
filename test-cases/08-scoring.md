# Scoring
This area covers opening a match, scoring it point by point, typing a final score, ending a match early and correcting a result. Use `organizer`, `lakeside-owner`, `lakeside-scorer`, `outsider`, a `new user` and a court code.

> **Badminton scoring in one minute**
>
> - Two sides play. In singles each side is one player. In doubles each side is two players.
> - A **rally** is one exchange of shots. The side that wins the rally gets 1 point, whoever served.
> - A **game** goes to 21 points. You must lead by 2 points. So 21-19 ends a game, but 21-20 does not.
> - If the score is 20-20, play goes on until one side leads by 2 (22-20, 23-21 and so on). The limit is 30 points, so at 29-29 the next point wins, 30-29.
> - A **match** is the best of 3 games. The first side to win 2 games wins. Game 3 is played only if each side has won one game. It is called the **deciding game**.
> - The side that wins a rally serves next. The server stands in the right court when their own score is even (0, 2, 4) and in the left court when it is odd (1, 3, 5).
> - At 11 points there is a short break. Players change ends (swap sides of the court) after each game, and at 11 points in the deciding game.
> - **Walkover**: one side did not play at all. **Retirement**: one side stopped after play had started.

## Before you start

1. As `organizer`, make your own tournament named `QA-...` with the default scoring. Add one singles event with at least 4 players and one doubles event with at least 4 pairs. Make knockout draws (the loser is out, the winner goes to the next round) and start the tournament.
2. In the tournament open Settings, then the Access tab. Under **Volunteer Access**, switch on **Let helpers without an account score**. Each court shows an 8-digit code. "scorekeeper PIN" in the cases below means the code of the court your match is on, in your own tournament. A code opens that court only.
3. To make a match ready, open Match Control and assign it to a court. It then appears under "Ready to Play" in the match list.
4. "Score page" means the page with two large score boxes. "Match list" means the page named "Score matches".
5. `lakeside-scorer` can only score in Lakeside Autumn Classic 2026, which is shared. In that tournament score only a match you agreed with your team, and do not test wrong results there.

## Getting in to score

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-01 | P1 | scorekeeper PIN | 1. Use a phone where nobody is signed in. Open the scoring link from the Access tab (**Copy link**).<br>2. Type the court code and press **Enter Volunteer Mode**.<br>3. Find the match on that court and press **Score**.<br>4. Choose who serves first and press **Start Match**.<br>5. Score the match to the end. | You need no account and no help. The page shows your tournament name. At the end you see "Match Complete" and the right winner. |
| SCORE-02 | P1 | new user | 1. Sign up with a new test email. Sign out.<br>2. As lakeside-owner, open Settings of your `QA-` tournament, Access tab, Team card. Type the new email, choose the Scorekeeper role and press **Add**.<br>3. Sign in as the new user and open the tournament.<br>4. Open a match that is in progress and score one point.<br>5. Try to open the tournament settings. | The new user is in the Team list as a scorekeeper. They can open the score page and add the point. They cannot change the settings. |
| SCORE-03 | P1 | lakeside-scorer | 1. Sign in.<br>2. Open Lakeside Autumn Classic 2026.<br>3. Press **Score matches**. | The match list opens with the title "Score matches". |
| SCORE-04 | P1 | lakeside-scorer | 1. In the match list, press **Score** on a match under "In Progress".<br>2. Press the back arrow. | The score page opens with two large score boxes. The back arrow returns you to the match list. |
| SCORE-05 | P2 | lakeside-scorer | 1. On the tournament's dashboard, find "Ready Queue".<br>2. Tap a match that is marked ready. | The score page opens. It asks "Who serves first?" and has a **Start Match** button. Leave without starting. |
| SCORE-06 | P1 | lakeside-scorer | 1. Copy the address of Match Control and of Settings from an organizer's browser.<br>2. Open each address as the scorekeeper. | Both are refused. You are sent to a page you may use and see a message about your role. |
| SCORE-07 | P1 | outsider | 1. Copy the address of a score page from an organizer's browser.<br>2. Open it. | You cannot score. You are sent to another page. |
| SCORE-08 | P1 | signed out | 1. Open the address of a score page that an organizer used. | The sign-in page opens. No score can be changed. |

## Court codes

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-09 | P2 | signed out | 1. Open the scoring link of your `QA-` tournament.<br>2. Leave the code empty.<br>3. Type 5 digits and press **Enter Volunteer Mode**. | The button cannot be pressed while the code is empty. With 5 digits you see "A court code has 8 digits". |
| SCORE-10 | P1 | signed out | 1. Open the same link.<br>2. Type a wrong 8-digit code once and press **Enter Volunteer Mode**.<br>3. Type a right court code. | The wrong code shows "The tournament, role or PIN is not valid." The right code then works. |
| SCORE-11 | P2 | signed out | 1. Do this last: it can block other testers on the same internet connection for up to 15 minutes.<br>2. Type a wrong 8-digit code 5 times in your `QA-` tournament.<br>3. Type a right court code. | The right code is refused with "Too many failed PIN attempts. Try again later or ask an organizer." It works again within 15 minutes. |
| SCORE-12 | P2 | scorekeeper PIN | 1. Press **Exit volunteer mode**.<br>2. Press the browser's Back button. | You are out. You must type a court code before you can score again. |
| SCORE-13 | P1 | scorekeeper PIN | 1. Start scoring a match.<br>2. On another device, as organizer, press **New codes** in Settings, Access, and confirm.<br>3. On the first device add a point. | A box named "Session expired" opens and asks for the court code. It cannot be closed without one. |
| SCORE-14 | P1 | scorekeeper PIN | 1. In the "Session expired" box, type the old code.<br>2. Then type the new code of the same court and press **Renew session**. | The old code is refused. With the new code you see "Session renewed. Points saved on this device are syncing now." The point you added is kept, once. |
| SCORE-15 | P2 | scorekeeper PIN | 1. Open a match on the score page that is in progress.<br>2. Look for ways to type a final score, end the match early or correct a result. | There are none. You see "Need to fix a result or record a walkover? Ask the organizer." |

## Court QR code

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-16 | P1 | organizer | 1. Open your tournament's dashboard menu and choose **Mobile App QR Codes**.<br>2. Choose **Court stickers**, pick 24 hours and press **Print**. | A new tab opens with one QR code for each court, each with its court name. |
| SCORE-17 | P1 | scorekeeper PIN | 1. Scan the QR code of a court that has a match, with a phone camera.<br>2. Press **Score on the web with the court code** and type the code. | The page is named "Score" and the court name. After the code, the match on that court opens for scoring. |
| SCORE-18 | P2 | scorekeeper PIN | 1. Open the page of a court that has no match.<br>2. On another device, as organizer, assign a match to that court.<br>3. Wait. Do not refresh. | First you see "Waiting for match assignment". Then the match appears by itself. |
| SCORE-19 | P1 | scorekeeper PIN | 1. On the court page, score the match to the end.<br>2. As organizer, assign the next match to the same court. | The page moves to the next match by itself. It starts at 0-0 with the new names. The finished score does not change. |

## Match list

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-20 | P1 | scorekeeper PIN | 1. Open the match list when your tournament has matches in progress, ready, not ready and completed. | Each match is in the right group. The counts at the top match the groups. Matches that wait for players are under "Not ready". |
| SCORE-21 | P2 | scorekeeper PIN | 1. Open **Filters**.<br>2. Search for a player name, then choose a court.<br>3. Search for a name that does not exist.<br>4. Press **Clear Filters**. | The list shows only matches that fit. For the unknown name you see "No matches match your filters". After clearing, all matches are back. |
| SCORE-22 | P2 | scorekeeper PIN | 1. Tap a match under "Scheduled".<br>2. Tap a match under "Completed". | Neither opens for scoring. The completed score does not change. |

## Starting a match and serving

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-23 | P1 | scorekeeper PIN | 1. Open a ready singles match.<br>2. Look at **Start Match** before you choose anything.<br>3. Under "Who serves first?" choose a player and press **Start Match**. | **Start Match** cannot be pressed until you choose. Then you see "Match started!" and 0-0. The player you chose is marked "Serving" in the "Right court". |
| SCORE-24 | P1 | scorekeeper PIN | 1. Open a ready doubles match.<br>2. Choose the side that serves first.<br>3. Choose the player who serves and press **Start Match**. | **Start Match** works only after you choose both the side and the player. The "Serving" mark shows that player's name. |
| SCORE-25 | P1 | scorekeeper PIN | 1. Start a singles match with side A serving.<br>2. Add a point to A, then a point to B, then a second point to B. | After 1-0, A serves from the left court. After 1-1, B serves from the left court. After 1-2, B serves from the right court. |

## Adding points and undo

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-26 | P1 | scorekeeper PIN | 1. Start a match.<br>2. Tap one score box 3 times and the other 2 times, about one second apart. | The score is 3-2. Every tap adds exactly 1 point to the side you tapped. |
| SCORE-27 | P1 | scorekeeper PIN | 1. At 3-2, press **Undo last point** once.<br>2. Press it again. | Each press removes only the last point. The "Serving" mark also goes back. |
| SCORE-28 | P2 | scorekeeper PIN | 1. Tap the left box and the right box in turn, 10 times each, as fast as you can.<br>2. Wait until no "pending sync" message is shown.<br>3. Refresh. | The score after the refresh is the same as before it. No point disappears or is added later. |
| SCORE-29 | P2 | scorekeeper PIN | 1. Double-tap one score box quickly.<br>2. Look at the score, then refresh. | The score goes up by 1 or 2 and stays the same after the refresh. It never goes up by more than 2. The page does not zoom. |
| SCORE-30 | P2 | scorekeeper PIN | 1. Press **Swap sides**.<br>2. Add a point to the player now on the left.<br>3. Refresh. | The players change places on the screen. Each keeps their own score. The point goes to the player you tapped. The places are the same after the refresh. |

## End of a game: exact limits

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-31 | P1 | scorekeeper PIN | 1. Score a game to 20-0.<br>2. Add one more point to the leader. | At 20-0 you see "Game point" and the player's name. At 21-0 the boxes stop taking points and you see **Confirm game 1**. |
| SCORE-32 | P1 | scorekeeper PIN | 1. Score a game to 20-20.<br>2. Add a point to make 21-20. | At 20-20 and at 21-20 the game goes on. There is no confirm button. |
| SCORE-33 | P1 | scorekeeper PIN | 1. From 21-20, add a point to the leader. | At 22-20 the game is over and you see **Confirm game 1**. |
| SCORE-34 | P1 | scorekeeper PIN | 1. Score a game to 29-29, keeping the two sides within 1 point after 20-20.<br>2. Add one more point. | At 29-29 the game goes on. At 30-29 it is over. Nobody can get 31 points. |
| SCORE-35 | P1 | scorekeeper PIN | 1. Reach a final game score, for example 21-15.<br>2. Do not confirm. Press **Undo last point**. | The score goes back to 20-15 and you can add points again. |
| SCORE-36 | P1 | scorekeeper PIN | 1. Reach 21-15 in game 1 and press **Confirm game 1**. | Game 2 starts at 0-0. You see "Change ends. Sides swapped on the pad." and the players change places. The winner of game 1 serves first. "Games" shows 1-0. |
| SCORE-37 | P1 | scorekeeper PIN | 1. Win one game for each side.<br>2. In game 3, score until one side has 11 points.<br>3. Press **Swap sides** in the box. | A box named "Change ends" opens. After you press **Swap sides** the players change places and the scores stay with the right players. |

## Finishing a match

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-38 | P1 | scorekeeper PIN | 1. Win 2 games for the same side.<br>2. Press **Confirm game and end match**.<br>3. Read the box, then press **End match**. | The box "End the match?" shows the right winner and scores. Then you see "Match complete. Result sent." and "Match Complete". There is no game 3. |
| SCORE-39 | P1 | scorekeeper PIN | 1. Reach the last point of a match and press **Confirm game and end match**.<br>2. In the box press **Undo last point**. | The match is not ended. The last point is removed and you can go on. |
| SCORE-40 | P1 | organizer | 1. Finish a first-round match.<br>2. Open the draw and Match Control. | The winner is in the next round. The court is free again. The score is the same everywhere. |
| SCORE-41 | P2 | scorekeeper PIN | 1. After "Match Complete", press **Back to Matches**.<br>2. Press the browser's Back button to open the finished match again. | The finished match shows the winner and the score. You cannot add points. |

## Typing a final score

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-42 | P1 | organizer | 1. In the match list, press **Enter final score** on a match in progress. Then do the same on a match under "Ready to Play".<br>2. Type 21-15 and 21-18 and leave game 3 empty.<br>3. Press **Save Scores**. | You see "Scores saved". Each match is completed and its winner goes to the next round. |
| SCORE-43 | P1 | organizer | 1. Open **Enter final score** for another match.<br>2. In game 1 type 21-20, then 25-10, then 31-29. Leave the row after each one. | Each one shows an error under the game. For 25-10 it says "is not a possible score". **Save Scores** cannot be used. |
| SCORE-44 | P2 | organizer | 1. In the same box, try these scores one at a time in game 1: 21-0, 21-19, 22-20, 30-28, 30-29. | All of them are accepted. No error is shown for the game. |
| SCORE-45 | P2 | organizer | 1. Type 21-10 and 21-12 for the same side, and also 21-5 in game 3.<br>2. Try to save. | It is refused. The message says game 3 was not needed. |
| SCORE-46 | P1 | lakeside-scorer | 1. In the match list, press **Score** on a match under "Ready to Play".<br>2. Choose who serves first and press **Start Match**. Add one point.<br>3. Go back, press **Enter final score** on another ready match, then press **Cancel**. | **Score** opens the score page with **Start Match**, not a box for the final score. The point counts. In step 3 the box "Enter final score" opens, and after **Cancel** that match is still ready. |

## Ending a match early

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-47 | P1 | organizer | 1. Open **Manual Entry** on the score page of a match with no points yet.<br>2. Press **End match early**.<br>3. Choose the winner and press **Record walkover**. | "Walkover: one side did not play" is chosen for you. The button works only after you choose a winner. The result is W/O and the winner goes to the next round. |
| SCORE-48 | P1 | organizer | 1. Score a match to 21-18 and then 11-9.<br>2. Press **End match early**, choose the winner and press **Record retirement**. | "Walkover" cannot be chosen, because play has started. The result shows 21-18, 11-9 ret. The side you chose goes to the next round, even if it was behind. |

## Correcting a finished score

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-49 | P1 | organizer | 1. Finish a match 21-15, 21-18.<br>2. Press **Correct** in the match list and change game 2 to 21-16.<br>3. Choose a reason and press **Confirm & Log Changes**. | You see "Result corrected". The new score is shown. The winner and the next round do not change. |
| SCORE-50 | P1 | organizer | 1. Finish a first-round match. Do not start the next match.<br>2. Correct the scores so that the other side wins. | You see a warning that the winner will change. After saving, the new winner is in the next match instead of the old one. |
| SCORE-51 | P1 | organizer | 1. Finish a first-round match and start the winner's next match. Score a few points.<br>2. Correct the first match so that the other side wins.<br>3. Read the list, then press **Reset these matches and save**. | Before saving, you see which matches have started and that their scores will be cleared. After saving, the next match has the new player and no score, and its court is free. |
| SCORE-52 | P2 | organizer | 1. Open **Correct** on a finished match.<br>2. Change a score but give no reason. Try to save.<br>3. Then put the old score back, choose a reason and try to save. | You cannot save without a reason. With the old score you see that the scores are the same as the current result. |
| SCORE-53 | P2 | organizer | 1. Two people open **Correct** on the same finished match, one as organizer and one as lakeside-owner.<br>2. Both type a different score. One saves, then the other saves. | The second person sees "Someone else changed this result" and can press **Start again from the current result**. The first change is not lost without a message. |
| SCORE-54 | P1 | lakeside-scorer | 1. Look at a completed match in the match list and open its score page if you can. | There is no **Correct** and no **Correct Score** button. |
| SCORE-72 | P1 | organizer | 1. Finish a first-round match. Do not start the winner's next match.<br>2. Press **Correct**, then **Clear result**.<br>3. Choose a reason and confirm.<br>4. Look at the draw and the public page, then play the match again. | You cannot clear without a reason. You see "Result cleared. The match can be played again." The winner is gone from the next match. The public page follows within about a minute. After the match is played again, only the new result counts. |
| SCORE-73 | P2 | organizer | 1. Finish a first-round match and start the winner's next match.<br>2. Open **Correct** on the first match and press **Clear result**. Choose a reason.<br>3. Read the list before you confirm. | Before anything is cleared, you see which later matches have started and will be reset. If you go back, nothing changes. |
| SCORE-55 | P2 | organizer | 1. Score some points in a match.<br>2. In Match Control press **Release** on its court.<br>3. Choose "Clear scores and restart match" and press **Release**.<br>4. Assign the match to a court again. | The match is back in the queue. It starts again with no points. |

## Two devices, refresh and lost connection

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-56 | P1 | scorekeeper PIN | 1. Open the same match in progress on two devices.<br>2. Add a point on device 1 and wait a few seconds.<br>3. Add a point on device 2. | Each device shows the other's point without a refresh. The score is the same on both. |
| SCORE-57 | P1 | scorekeeper PIN | 1. Open the same match on two devices.<br>2. Tap on both at the same time, several times.<br>3. Wait 30 seconds. | Both devices end with the same score. If a point was not counted, that device says so: "Score changed on another device; showing the latest score." |
| SCORE-58 | P1 | scorekeeper PIN | 1. In the middle of a game, refresh the page. | The score, the games, the server and the players' places are the same as before. |
| SCORE-59 | P1 | scorekeeper PIN | 1. Turn off the internet in the middle of a game.<br>2. Add 3 points. | The score goes up at once. You see a message that starts "Offline: points are saved on this device" and "3 points pending sync". |
| SCORE-60 | P1 | scorekeeper PIN | 1. After the case above, press **Undo last point** once.<br>2. Turn on the internet and wait up to 30 seconds. | The pending message goes away. The score is right, with each point counted once. Another device shows the same score. |
| SCORE-61 | P1 | scorekeeper PIN | 1. Turn off the internet and add 2 points.<br>2. Close the tab.<br>3. Turn on the internet, open the scoring link in the same browser, type the court code and open the match. | The 2 points are still there and are sent. They are counted once. |
| SCORE-62 | P1 | scorekeeper PIN | 1. At 20-10, turn off the internet and add the last point.<br>2. Try to confirm the game.<br>3. Turn on the internet and wait. | Offline the game cannot be confirmed. You see that a point is still syncing. When the internet is back and the point is sent, the confirm button works. |
| SCORE-63 | P2 | scorekeeper PIN | 1. On device 1, turn off the internet and add 2 points.<br>2. On device 2, add 1 point to the same match.<br>3. Turn on the internet on device 1. | Device 1 shows the score from device 2 and says that 2 points were not applied. Both devices show the same score. |
| SCORE-64 | P1 | scorekeeper PIN | 1. Open a match on device 1.<br>2. As organizer on device 2, finish the match with a final score.<br>3. On device 1 tap a score box. | The point is not added. Device 1 shows the finished result or a message that the match is already final. |

## Phone use

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-65 | P1 | scorekeeper PIN | 1. On a phone, score 10 points with one hand. | The two score boxes are large and easy to hit. You can read the score at arm's length. **Undo last point** is not easy to hit by mistake. |
| SCORE-66 | P2 | scorekeeper PIN | 1. Turn the phone sideways during a game, add a point, then turn it back. | The score is right. Both score boxes and **Undo last point** can be reached. |
| SCORE-67 | P1 | scorekeeper PIN | 1. Lock the phone for 5 minutes during a game.<br>2. Unlock it and add a point. | The score is the same as before. The new point is added once. |

## Other scoring formats

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SCORE-68 | P1 | organizer | 1. Make a new `QA-` tournament. In Settings, Scoring, choose "21x1 (Single game, first to 21)" and save.<br>2. Make the draw, start the tournament and score a match to 21-10. | The match ends after one game. The button is **Confirm game and end match**. |
| SCORE-69 | P2 | organizer | 1. In another new `QA-` tournament choose "15x3 (Best of 3, first to 15)" and save.<br>2. Score one game to 15-10 and one game to 20-20 and then 21-20. | The first game ends at 15-10. In the second game, 15-14 does not end it. It ends at 21-20, because 21 is the limit. |
| SCORE-70 | P2 | organizer | 1. In a new `QA-` tournament choose "Custom". Set 1 game, 5 points, win by 2 and a cap of 7. Save.<br>2. Read "Match Format Preview".<br>3. Score a match to 5-4, 5-5, 6-5, 6-6 and 7-6. | The preview shows your numbers. The game goes on at 5-4, 5-5, 6-5 and 6-6. It ends at 7-6. |
| SCORE-71 | P2 | organizer | 1. Start a tournament.<br>2. Open Settings, Scoring. | A message says the scoring format is locked. The scoring preset cannot be changed. |
