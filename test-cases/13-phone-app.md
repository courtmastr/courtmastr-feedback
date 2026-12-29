# Phone app

This area covers the CourtMastr Staging app on iPhone and Android: accounts, a player's matches, scoring, referee turns, alerts and stats. Install it first: see section 9 of the [testing guide](../TESTING.md#9-test-the-phone-app). The app shows **CM Staging** under its icon.

## Before you start

1. You need one phone with the app, and a laptop for the organizer's steps.
2. Make your own player account once (APP-01). Use it for every "new user" case. Sign-up emails are limited.
3. On the website, as `organizer` or your own organizer login, make a tournament named `QA-...` that starts today. Add a singles event with 4 players or more and a doubles event, approve the entries, add 2 courts, make the draws, publish the match times and start the tournament. Set up referees first if you will run APP-31.
4. To link your app account to one of those players: in **Registrations**, open the row menu of the player and choose **Copy player code**.
5. Some cases need a second person with a second phone and player account.
6. Cases that need a finished tournament: finish all matches and complete your `QA-` tournament.

## Accounts and linking

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| APP-01 | P1 | new user | 1. Open the app and tap **Create an account**.<br>2. Fill in **Name**, **Email**, **Password** and **Confirm password**, accept the terms and tap **Create account**.<br>3. Enter the code from your email and tap **Confirm**.<br>4. Sign in if the app asks. | You are signed in. The tabs include **Today**, **Matches** and **Me**. |
| APP-02 | P2 | signed out | 1. On the sign-up screen, try a one-letter name, two different passwords, and no tick on the terms.<br>2. Open **Read the terms** and **Read the privacy policy**. | Each mistake shows a clear message and keeps what you typed. Both documents open. |
| APP-03 | P1 | new user | 1. Sign out. On the sign-in screen tap **Forgot password?**<br>2. Enter your email, tap **Send code**, then enter the code and a new password.<br>3. Tap **Save new password** and sign in. | You see "Your password is changed. Sign in with the new one." The new password works. |
| APP-04 | P1 | new user | 1. In **Me**, tap **Enter player code** and type the code from the organizer.<br>2. Tap **Link my entry**. | A message says "Linked to", with the player and the tournament. **Today** shows that player's matches. |
| APP-05 | P2 | new user | 1. Type a code with 5 characters.<br>2. Type a wrong code with 8 characters.<br>3. With a second account, type a code that is already used. | Each time you get a clear message and nothing is linked. |

## Without an account

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| APP-06 | P1 | signed out | 1. On the first screen tap **Find a tournament**.<br>2. Open a tournament, then close it. | The page opens inside the app, with a close button. You come back to the app. |
| APP-07 | P2 | signed out | 1. Under **Watch a tournament**, type the last part of a public page address, such as `summit-grand-prix-2026`, and tap **Open**.<br>2. Type `hello!!` and tap **Open**. | The first opens the public page inside the app. The second says it is not a CourtMastr tournament or court code. |

## My matches

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| APP-08 | P1 | new user | 1. After linking, open **Today** and **Matches**, both **Upcoming** and **Results**.<br>2. Tap a match, then **Tournament page**. | Times, courts and opponents match the website. |
| APP-09 | P1 | organizer, then new user | 1. Keep **Today** open on the phone.<br>2. On the website, call the player's match to a court. Do not refresh the app. | The call shows by itself, with the court. |
| APP-10 | P1 | organizer, then new user | 1. On the website, open check-in for the player's event.<br>2. In the app tap **Check in**, then **I am here**. | You see "You are checked in." The front desk on the website shows the same. |
| APP-11 | P2 | organizer, then new user | 1. Open the tournament's dashboard menu, **Mobile App QR Codes**, and print the venue check-in poster.<br>2. In the app tap **Check in**, then **Scan venue QR**, and scan the poster.<br>3. For another match, scan a court sticker instead. | The poster checks you in. The court sticker is refused as not the venue check-in code. |
| APP-12 | P2 | new user | 1. On the day of the tournament, open **Matches** and tap **My day**. | It lists your check-in, matches and referee turns with times. |

## Alerts

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| APP-13 | P1 | new user | 1. When the app asks "Get court alerts?", tap **Turn on** and allow notifications. If it does not ask, tap **Turn on alerts**. | Alerts are on. **Me** no longer says "Alerts are off on this phone". |
| APP-14 | P1 | organizer, then new user | 1. Close the app fully and lock the phone.<br>2. On the website, call your match to a court.<br>3. Tap the notification. | The notification arrives and names the court. Tapping it opens your match. |
| APP-15 | P2 | new user | 1. In **Me**, under **Tell me when**, turn off **Court ready**.<br>2. Ask the organizer to call your match. | No "Court ready" notification arrives. The setting is still off after you close and open the app. |
| APP-16 | P2 | new user | 1. Turn off the app's notifications in the phone's settings.<br>2. Open **Me**. | It says "Alerts are off on this phone" and how to turn them on. |
| APP-17 | P2 | organizer, then new user | 1. On your next match, tap **Show on lock screen**, if the button is there.<br>2. Lock the phone. Ask the organizer to call the match, then score it.<br>3. Tap **Stop showing on lock screen**. | A match card on the lock screen shows the court and then the result. The last step removes it. |

## Scoring with a court code or as staff

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| APP-18 | P1 | scorekeeper PIN | 1. Organizer: in Settings, under **Volunteer Access**, switch on **Let helpers without an account score**, and put a match on a court.<br>2. In the app tap **I'm scoring a match**.<br>3. Enter the **Tournament code** and **Court code**, then tap **Start scoring**. | The match on that court opens. You need no account. |
| APP-19 | P1 | signed out | 1. Tap **I'm scoring a match**, then **Scan QR code**, and scan a printed court sticker.<br>2. Type the code of another court, then the code of this court. | The other court's code is refused. The right code opens the match on that court. |
| APP-20 | P1 | organizer | 1. Sign in to the app. In **Score**, open your `QA-` tournament, then a court with a match.<br>2. Choose who serves first and tap **Start match**.<br>3. Score to the end, using **Undo** once, and confirm each game. | Each tap adds one point. The website shows the same score. At the end you see **Match complete** and "Result sent." |
| APP-21 | P2 | organizer | 1. Open a match on a court that has not started.<br>2. Tap **A side did not come** and follow the steps. | A walkover is recorded, and the side you chose wins. |
| APP-22 | P1 | organizer | 1. During a game, turn the phone sideways and back.<br>2. Lock the phone for 5 minutes, then unlock it and add a point. | The score stays right. All score buttons can be reached. |

## Players score their own match

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| APP-23 | P1 | organizer, then new user | 1. In your tournament's Settings, switch on **Players can score their own match** and save.<br>2. Put your player's match on a court.<br>3. In the app tap **Score this match**, score it and tap **Send result**. | The match says "Waiting for the other side to confirm the result." The result is not final yet. |
| APP-24 | P1 | new user | 1. The other player, signed in on a second phone, answers "Is this result right?" with **Yes, it is right**. | They see "Result confirmed." The result is final on both phones and on the website. |
| APP-25 | P1 | new user | 1. Score another match. The other player taps **No, it is wrong**. | The last game opens again. The result is not final. |
| APP-26 | P2 | organizer | 1. Let a player score a match where the other player has no account. | The organizer is asked to confirm the result on the website. |
| APP-27 | P1 | organizer, then new user | 1. Switch **Players can score their own match** off.<br>2. Look at your next match in the app. | There is no **Score this match** button. |

## Referee turns

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| APP-28 | P1 | organizer, then new user | 1. In Match Control, on a match your player is not in, choose **Ask a player to referee** and pick your player.<br>2. In the app, open **Today**. | You see "Can you referee this match?" with **Yes, I will** and **I can't**. |
| APP-29 | P1 | new user | 1. Tap **Yes, I will**. When the app asks "Are you here to referee?", tap **I'm here**.<br>2. Tap **Open score pad** and score. | You can score this match without a court code. |
| APP-30 | P1 | new user | 1. Say yes to another request, then tap **I can't** and then **Stop refereeing**. | The organizer is asked to find someone else. You can no longer score that match. |
| APP-31 | P1 | organizer, then new user | 1. Before the tournament starts, open the **Planner**, switch on **Referee after you play** and finish the setup.<br>2. Publish the match times, start the tournament and look at **Today**. | Near your own match you see **Then referee one match** or your referee turn. It is never at the same time as your own match. |
| APP-32 | P2 | new user | 1. On a referee turn, tap **I can't make it** and confirm.<br>2. Tap **I'm away for a while**, choose **30 minutes**, then tap **I'm back**. | You still play your own match. While you are away nobody asks you to referee. |
| APP-33 | P2 | organizer, then new user | 1. With referees on, have every person who is asked tap **I can't**, until nobody else is free to be asked. | A free player sees "A referee is needed". The first who taps **I'm here, I will referee** gets the match. |

## Results, stats and leagues

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| APP-34 | P1 | new user | 1. After your tournament is completed, open **Matches**, then **Recap**. | Matches won, scores and point-by-point charts match what happened. |
| APP-35 | P2 | new user | 1. In **Me**, open **My stats**.<br>2. Tap a badge. | Numbers match your finished tournaments. A badge shows its levels. Badges you have not earned are grey. |
| APP-36 | P3 | new user | 1. When you earn a badge or finish a tournament, tap **Share as a picture**. | The phone's share window opens with a picture. A badge picture does not show your name. |
| APP-37 | P2 | new user | 1. Win a final. | The match, the alert and the recap call you **Champion**. |
| APP-38 | P2 | lakeside-owner, then new user | 1. On the website, in **Organization**, under **Season**, start a season that covers your completed `QA-` tournament.<br>2. In the app tap **See the season table**. | Your place and points match the club's season table. |
| APP-39 | P2 | organizer, then new user | 1. Make a `QA-` league, add your player, mark them present and lock the lineup.<br>2. Publish the fixtures and open **Today**. | A card shows the session, "In the lineup" and your fixtures. |

## Connection, screens and account

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| APP-40 | P1 | organizer | 1. Turn on flight mode in the middle of a game.<br>2. Add 3 points, close the app and open it again.<br>3. Turn flight mode off and open the match. | With no connection the pad shows "Offline" and the number saved. After you reconnect it shows "Synced". Each point is counted once. |
| APP-41 | P1 | new user | 1. Close the app, turn on flight mode and open it.<br>2. Turn flight mode off. | The app says there is no connection. It does not treat you as signed out. Your matches come back. |
| APP-42 | P2 | new user | 1. Set the largest text size in the phone's settings.<br>2. Open **Today**, **Me**, **My day** and the sign-in screen. | Names, alert switches and buttons are not cut off. |
| APP-43 | P2 | new user | 1. Use the app with the phone in light mode, then dark mode. | The app stays dark in both and all text can be read. |
| APP-44 | P2 | new user | 1. Turn each screen sideways and back.<br>2. Repeat on the smallest and largest phone or tablet you have. | Nothing is cut off or hidden behind the edge of the screen. |
| APP-45 | P1 | new user | 1. In **Me**, tap **Sign out** and confirm.<br>2. Ask the organizer to call your match. | You return to the first screen. No alert for that account arrives on this phone. |
| APP-46 | P1 | new user | 1. Do this last. In **Me**, tap **Delete account**.<br>2. Type something else, then try again and type `DELETE`. | The wrong word does not delete. `DELETE` deletes the account and you can no longer sign in. |
