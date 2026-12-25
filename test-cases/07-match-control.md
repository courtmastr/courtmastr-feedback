# Match control

This area covers running the matches on the day: the waiting list, courts, calling players, blocked matches and results. Use `organizer` in your own running `QA-` tournament, and turn the Auto-assign switch off unless the case tells you to turn it on.

## Ready queue

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CTRL-01 | P1 | organizer | 1. Open Match Control in a `QA-` tournament that is running, with 2 courts, published times and checked-in players.<br>2. Compare the numbers at the top with the courts and the Ready Queue. The queue is the list of matches waiting for a court. | The numbers for live, courts free, in queue and done match what you see on the page. |
| CTRL-02 | P2 | organizer | 1. Choose one category in the Category filter.<br>2. Choose All Categories again. | First the queue shows only matches of that category. Then all waiting matches are back. |
| CTRL-03 | P1 | organizer | 1. Generate a draw and plan it in the Planner, but do not publish it.<br>2. Open Match Control and look at the queue.<br>3. Press Publish schedule and confirm. | Before publishing, the matches show "Needs a published time" and cannot go on court. After you confirm, you see "Schedule published for" and the number of matches. |
| CTRL-04 | P1 | organizer | 1. Publish a match where one player is not checked in.<br>2. Look at it in the queue.<br>3. Check in the player and go back to Match Control. | First the match shows that it waits for check-in, and it has no Assign button. After the check-in, it can go on court. |
| CTRL-05 | P3 | organizer | 1. Put every waiting match on court or finish it.<br>2. Look at the queue. | The queue says "No matches ready" and "All caught up!". |

## Putting a match on court

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CTRL-06 | P1 | organizer | 1. Press Assign on a ready match in the queue.<br>2. Choose a free court and confirm. | You see "Court assigned - match is now live". The match is on that court card and is no longer in the queue. The number of free courts goes down by 1. |
| CTRL-07 | P1 | organizer | 1. Press Assign on a free court card.<br>2. Choose a match and press Assign to Court. | You see "Match assigned to court!". The right players are on that court. |
| CTRL-08 | P2 | organizer | 1. Put a match on Court 1.<br>2. Press Assign on another match in the queue and look at the list of courts.<br>3. Press Cancel. | Court 1 is not in the list. After Cancel nothing has changed. |
| CTRL-09 | P2 | organizer | 1. Put a match on court.<br>2. Refresh the browser page. | The match is still on the same court with the same score. |
| CTRL-10 | P1 | organizer | 1. Put a match on Court 1 and score a few points.<br>2. Press Release on the court card.<br>3. Choose "Keep scores and continue later" and press Release.<br>4. Assign the match to Court 2. | The match goes back to the queue and Court 1 is free. On Court 2 the match continues with the same points. |
| CTRL-11 | P2 | organizer | 1. Put a match on court and score a few points.<br>2. Press Release.<br>3. Choose "Clear scores and restart match" and press Release.<br>4. Assign the match to a court again. | The match starts again at 0-0 with no old points. |
| CTRL-12 | P2 | organizer | 1. Put a match on court.<br>2. Press Release, then press Cancel. | The match is still on court and its score has not changed. |

## Calling matches

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CTRL-13 | P1 | organizer | 1. Press Call next on a free court. Calling tells players to come to a court before the match starts.<br>2. Choose a match. | You see "Called to" and the court name. The court card says "Called to court" and shows how long ago. The match has not started. |
| CTRL-14 | P1 | organizer | 1. Call a match to a free court.<br>2. Press Start on the court card. | You see "Match started on" and the court name. The match is now live on that court. |
| CTRL-15 | P2 | organizer | 1. Call a match to a free court.<br>2. Press Undo. | You see that the call was withdrawn. The match is waiting in the queue and the court is free. |
| CTRL-16 | P2 | organizer | 1. Call a match to a free court.<br>2. Press Replace and choose another match. | You see that the call was replaced. The new match is called to the court and the first match is back in the queue. |
| CTRL-17 | P1 | organizer | 1. While a match is playing on Court 1, press Call next on that court.<br>2. Choose a match with other players.<br>3. Finish the match that is playing. | The called match is shown under "On deck", which means it is next. When the first match ends, the called match takes the court. You do not have to call it again. |
| CTRL-18 | P2 | organizer | 1. Make sure that no match is waiting.<br>2. Look at Call next on a free court. | Call next is off and the reason is "No match is waiting". |
| CTRL-19 | P2 | organizer | 1. Make sure that every waiting match is blocked, for example because no player is checked in.<br>2. Look at Call next on a free court. | Call next is off and a reason is shown. The queue also shows why each match is blocked. |

## Blocked matches

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CTRL-20 | P1 | organizer | 1. Put player A in two categories.<br>2. Put a match of player A on Court 1.<br>3. Find the other match of player A in the queue. | The other match says that player A is on Court 1. It cannot be called to a court, and it has no Override button. |
| CTRL-21 | P1 | organizer | 1. Keep the minimum rest time of the tournament at 15 minutes.<br>2. Finish a match of player A, who also has another match waiting.<br>3. Look at that match in the queue right away. | The match says that player A is resting, and until what time. Override is offered. |
| CTRL-22 | P2 | organizer | 1. On a match that is blocked only by rest, press Override.<br>2. Choose a court and leave the reason empty.<br>3. Enter a reason and press "Override and call". | You cannot continue without a reason. With a reason, the match is called to the court. |
| CTRL-23 | P3 | organizer | 1. Press Override on a match that is blocked only by rest.<br>2. Enter a reason, then press Cancel. | The match is still in the queue and is still blocked by rest. |

## Auto-assign and hold

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CTRL-24 | P1 | organizer | 1. Publish a match that starts within 10 minutes. Its players are checked in and rested, and a court is free.<br>2. Turn on Auto-assign and stay on the page. | The match goes to a free court without any other click. You see "Auto-assigned to" and the court name. |
| CTRL-25 | P2 | organizer | 1. Turn off Auto-assign.<br>2. Refresh the page.<br>3. Leave a ready match and a free court for 2 minutes. | The switch is still off after the refresh. No match goes on court by itself. |
| CTRL-26 | P2 | organizer | 1. With Auto-assign on, press Release on a court with a match.<br>2. Keep "Hold this match (do not auto-assign it again)" checked and press Release.<br>3. Wait 1 minute, then press Resume on the match. | The match shows On hold and does not go back on court by itself. After Resume you see that it is back in the queue. |

## Results from Match Control

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CTRL-27 | P1 | organizer | 1. Put a match on court.<br>2. Press Enter final score on the court card. It is there before and after the match starts.<br>3. Enter 21-15 and 21-18. Leave game 3 empty. Press Save Scores. | You see "Scores saved". The match is finished with the right winner. The court is free and the draw shows the result. |
| CTRL-28 | P1 | organizer | 1. Open Enter final score for a match on court.<br>2. Enter 20-15 in game 1 and press Save Scores.<br>3. Change it to 25-10 and press Save Scores. | Both are refused. For 20-15 you see that game 1 is not finished. For 25-10 you see that it is not a possible score. The match is still on court. |
| CTRL-29 | P2 | organizer | 1. Open Enter final score for a match on court.<br>2. Enter 30-29 and 22-20 for the same player. Press Save Scores. | The scores are accepted. 30 is the highest score in a game. From 20-20, a player must lead by 2 or reach 30 first. |
| CTRL-30 | P2 | organizer | 1. Open Enter final score.<br>2. Enter 21-10, 21-10 and 21-10. Try to save.<br>3. Clear game 2 and game 3. Try to save. | First you see that game 3 was not needed. Then you see "Enter enough games for one side to win 2." Nothing is saved. |
| CTRL-31 | P1 | organizer | 1. Put a match on court and score no points.<br>2. Press Enter final score, then End match early.<br>3. Choose Walkover (one side did not play) and choose the winner.<br>4. Press Record walkover. | You see "Walkover recorded." and the name of the winner. The winner moves on in the draw. No points are recorded and the court is free. |
| CTRL-32 | P1 | organizer | 1. Put a match on court and score a few points.<br>2. Press Enter final score, then End match early.<br>3. Try to choose Walkover.<br>4. Choose the winner and press Record retirement. | Walkover is off, because play has started. A retirement means that one side stopped during the match. You see "Retirement recorded." and the name of the winner. |

## Maintenance, alerts and access

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CTRL-33 | P1 | organizer | 1. On the Courts page, press Set maintenance on a free court. Maintenance means that the court cannot be used for now.<br>2. Try to confirm with an empty reason.<br>3. Enter a reason and confirm.<br>4. Go to Match Control. | You cannot confirm without a reason. After you confirm, Match Control has an alert that the court is in maintenance. The court is not in the list when you assign a match. |
| CTRL-34 | P2 | organizer | 1. On the Courts page, press Set available on the court in maintenance.<br>2. Go to Match Control. | You see that the court is now available, and you can put a match on it. |
| CTRL-35 | P1 | organizer | 1. Call a match to a free court in Match Control.<br>2. On the Courts page, try to set that court to maintenance. | It is refused with an error message. The match is still called to that court. |
| CTRL-36 | P3 | organizer | 1. Leave a match on court for more than 30 minutes.<br>2. Look at the Alerts panel. | There is an alert named "Match Running Long" for that match. |
| CTRL-37 | P1 | lakeside-owner and organizer | 1. Open Match Control of the same `QA-` tournament in two browsers. Only one court is free.<br>2. In both browsers, press Assign on that court and choose different matches.<br>3. Confirm in both at almost the same time.<br>4. Refresh both. | Only one match goes on the court. The other person gets a clear message, and that match is still in the queue. Both browsers show the same thing. |
| CTRL-38 | P1 | lakeside-scorer, then signed out | 1. Copy the address of Match Control of Lakeside Autumn Classic 2026 from an organizer.<br>2. Open it as lakeside-scorer.<br>3. Sign out and open it again. | The scorer cannot open Match Control. When signed out, you are sent to the sign-in page. |

## Alerts to players

These cases check that a player hears about their match. Use two browsers: `organizer` in one, and the player in the other. Match Control must be for your own running `QA-` tournament.

- The player is your own "new user" account. The account must be linked to the player in the tournament. It is linked if you registered yourself (see REG-01), or if the organizer added the player with the same email as the account. This is the one place where you may type your own account email for a player.
- The alert is in the bell at the top of the page. It can take about a minute. Refresh the page if you do not want to wait.
- Alerts by phone, email or text message are not part of this test.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CTRL-39 | P1 | organizer and new user | 1. As organizer, choose "Close Check-in" for the player's category in Categories, if check-in is open.<br>2. Choose "Open Check-in".<br>3. As the player, open the bell. | There is a new alert "Check-in is open" with the names of the tournament and the category. |
| CTRL-40 | P1 | organizer and new user | 1. Make a draw where the player's match is second in the Ready Queue.<br>2. As the player, open the bell.<br>3. As organizer, call the first match in the queue to a court.<br>4. As the player, open the bell again. | Before the call there is no "You're next up" alert for this tournament. After the call there is one, and it says to stay near the courts. |
| CTRL-41 | P1 | organizer and new user | 1. As organizer, press Call next on Court 1 and choose the player's match.<br>2. As the player, look at the number on the bell, then open it. | The number goes up by 1. There is a new alert "Your match is being called". It says to report to Court 1, the same court the organizer chose. |
| CTRL-42 | P1 | organizer and new user | 1. Do this with another tester, so that you have two "new user" accounts.<br>2. As organizer, add both as players with the emails of their accounts, and enter them as one doubles pair.<br>3. Call their match to a court.<br>4. Each tester opens the bell. | Both partners have the alert "Your match is being called", with the same court. |
| CTRL-43 | P1 | organizer and new user | 1. As organizer, call a match that the player does not play in.<br>2. Wait 1 minute.<br>3. As the player, open the bell. | The player has no "Your match is being called" alert for that match. |
| CTRL-44 | P2 | organizer and new user | 1. As organizer, call the player's match to a court.<br>2. Press Undo, then call the same match to the same court again. Do this within 2 minutes of the first call.<br>3. As the player, open the bell. | There is only one "Your match is being called" alert, not two. |
| CTRL-45 | P2 | organizer and new user | 1. Do not call the player's match. As organizer, press Assign on it and choose a free court.<br>2. Wait 1 minute.<br>3. As the player, open the bell. | The match is on the court, but the player has no alert that names the court. We know about this gap, so do not report it. Report it only if the match does not go on the court. |
