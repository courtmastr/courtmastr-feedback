# Public pages and displays
This area covers every page that people can open without an account, and the screens that a venue shows on a TV or in a video stream. Most cases use "signed out" (use a private browser window). Use riverside-organizer, summit-organizer or lakeside-owner when a case needs club staff.

Words used here:
- **Public page**: the page of one tournament for players and visitors. Its address is the site address, then `/t/`, then the short name of the tournament. Staff can copy the address from the **Public Page** card on the tournament dashboard.
- **Division** (also called category or event): one competition inside a tournament, for example Men's Singles.
- **Pool**: a small group where everyone plays everyone. **Bracket** (or draw): the knockout part, where the loser goes out.
- **Tournament ID**: the long code after `/tournaments/` in the address bar when staff open a tournament.

## Tournament page: open and header
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| PUB-01 | P1 | signed out | 1. Open the public page of Lakeside Autumn Classic 2026 in a private window.<br>2. Look at the top of the page. | The page opens without sign-in. The top shows the club name, the tournament name, the dates and a **Live** badge. It also shows "Updated" with a time, for example "Updated Just now". |
| PUB-02 | P2 | signed out | 1. Open the public page of Riverside City Championships 2026.<br>2. Click the club name at the top. | The public page of the club opens. |
| PUB-03 | P1 | signed out | 1. Open the site address followed by `/t/qa-no-such-tournament`. | The page shows "Tournament not found" and "Check the link, or ask the organizer for the tournament page." A **Home** button opens the home page. |
| PUB-04 | P1 | riverside-organizer | 1. Create a tournament named `QA-Draft-` and your initials. Do not open registration.<br>2. On its dashboard, read the **Public Page** card.<br>3. Type the address shown on the card in a private window. | The card shows **Private** and says that the public page goes live when you open registration. The button says **Not public yet** and is disabled. The private window shows "Tournament not found". |
| PUB-05 | P1 | riverside-organizer | 1. Use a `QA-` tournament in Draft with one division.<br>2. Open **Match Control** and choose **Move to Registration Open**, then **Open registration**.<br>3. Open its public page in a private window. | The **Public Page** card now shows **Public**. The public page opens with a **Registration open** badge. |
| PUB-06 | P2 | riverside-organizer | 1. Open the dashboard of your public `QA-` tournament.<br>2. In the **Public Page** card, click **Update now**. | A message says "Public page updated." The card shows "Last update Just now." |
| PUB-07 | P2 | signed out | 1. Open the public page of a `QA-` tournament with registration open.<br>2. Look for the **Register** button.<br>3. Click it. | The **Register** button is visible. After the click, the app asks you to sign in before you can enter. |

## Tournament page: divisions and tabs
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| PUB-08 | P1 | signed out | 1. Open the public page of a live tournament with two or more divisions.<br>2. Click each name in the **Division** row. | The content changes to the chosen division each time. Matches from other divisions are not mixed in. |
| PUB-09 | P1 | signed out | 1. Open the public page of a live tournament.<br>2. Open the **Schedule** tab. | Matches are in groups by day, with a count such as "4 matches". Live matches come first in their day and show **LIVE**. Finished matches show **Final** and a check mark next to the winner. |
| PUB-10 | P1 | signed out | 1. Open a division that has pools.<br>2. Open the **Pools** tab. | There is one card for each pool with the number of teams and matches. The table shows team, wins (W), losses (L) and point difference (+/−). A pool with matches left shows **In play**. |
| PUB-11 | P1 | signed out | 1. Open a division that has pools or round robin.<br>2. Open the **Standings** tab.<br>3. Check two rows by hand from the finished matches. | A win gives 2 points and a played loss gives 1 point. The rows are in the right order. If no match is finished, the page says "Standings appear after the first results." |
| PUB-12 | P2 | signed out | 1. Open a division that is knockout only.<br>2. Look at the tab names. | There is no **Pools** tab and no **Standings** tab. **Schedule** and **Bracket** are there. |
| PUB-13 | P1 | signed out | 1. Open a division with a knockout draw.<br>2. Open the **Bracket** tab. | Rounds have clear names, such as Quarter-finals, Semi-finals and Final. Each winner appears in the next round. A place with no player yet shows text such as "Winner of QF2" or "To be decided". |
| PUB-14 | P2 | signed out | 1. Open the public page on a phone, or make the browser window very narrow.<br>2. Open the **Bracket** tab.<br>3. Tap the round names (for example QF, SF, Final).<br>4. Swipe left and right. | One round is shown at a time. Tapping or swiping moves to another round. Names are readable and nothing is cut off. |

## Tournament page: search and sharing
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| PUB-15 | P1 | signed out | 1. Open the **Schedule** tab of a live tournament.<br>2. Type part of a player name in "Search player, round, pool…". | Only matches that fit the text stay in the list. Clearing the box brings all matches back. |
| PUB-16 | P2 | signed out | 1. Open the **Schedule** tab.<br>2. Search for `zzzz`. | The page says that no matches were found for "zzzz". The page does not break. |
| PUB-17 | P1 | signed out | 1. Open a live tournament.<br>2. Choose the second division and the **Bracket** tab.<br>3. Copy the address from the address bar.<br>4. Open it in another browser. | The second browser opens the same division and the same tab. |
| PUB-18 | P2 | signed out | 1. Open a live tournament and choose a tab other than **Schedule**.<br>2. Refresh the browser. | The same division and tab are shown after the refresh. |
| PUB-19 | P3 | signed out | 1. Open a public page and choose the **Bracket** tab.<br>2. In the address bar, change the word `bracket` to `abc` and press Enter. | The page opens on the **Schedule** tab. There is no error page. |

## Tournament page: live updates and privacy
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| PUB-20 | P1 | riverside-organizer | 1. Open the public page of your live `QA-` tournament in a private window next to your staff window.<br>2. In the staff window, start a match and add 3 points.<br>3. Watch the public page. Do not refresh it. | The match shows **LIVE** and the new score within about 30 seconds. Write down the real time you measured. |
| PUB-21 | P1 | riverside-organizer | 1. Keep the public page of your live `QA-` tournament open.<br>2. In the staff window, finish the match.<br>3. Wait up to one minute. | Without a refresh, the match changes to **Final**. The winner is marked. The pool table or the bracket also shows the result. |
| PUB-22 | P2 | signed out | 1. Open the public page of a live tournament.<br>2. Switch to another browser tab for 5 minutes.<br>3. Return to the page. | The page catches up with the latest scores by itself within about 30 seconds. |
| PUB-23 | P2 | signed out | 1. Open the public page of a live tournament.<br>2. Turn off the internet connection for one minute.<br>3. Turn it on again and wait one minute. | The page keeps the last information while offline. It updates again after the connection returns. |
| PUB-24 | P1 | signed out | 1. Open every tab of a live tournament.<br>2. Look for email addresses, phone numbers, birth dates and payment notes of players. | Players appear by name only. No private information is shown on any tab. |
| PUB-25 | P2 | riverside-organizer | 1. Generate a schedule in your `QA-` tournament but do not publish it.<br>2. Look at the **Schedule** tab of its public page.<br>3. Publish the schedule and look again. | Before publishing, the public page does not show the planned times. After publishing, the times appear. |
| PUB-26 | P3 | signed out | 1. Open a public page on an Android phone in Chrome for the first time.<br>2. Wait 5 seconds.<br>3. If a message about the home screen appears, close it with the X.<br>4. Refresh the page and wait again. | If Chrome allows it, a message offers "Add CourtMastr to your home screen for live scores" with an **Add** button. After you close it, it does not come back in that browser. |

## Player lookup, player search and champions
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| PUB-27 | P2 | signed out | 1. Open the site address, then `/tournaments/`, the tournament ID of a live shared tournament, then `/player`.<br>2. Type one letter in "Search your name".<br>3. Type the full name of a player in that tournament. | With one letter, the page says "Type at least 2 characters to search". With the full name, it shows the next match of the player and "Your Schedule". |
| PUB-43 | P3 | signed out | 1. On the page from PUB-27, search for a name that is not in the tournament.<br>2. As organizer, add a player with that name to an event.<br>3. Search again now, and once more after two minutes. | The page says that no player was found, and that new entries can take a minute or two to show. After two minutes the new player is found. |
| PUB-28 | P2 | signed out | 1. Open the site address followed by `/find`.<br>2. Type the first letters of the last name of a player in a shared tournament. | Matching players appear by name. No email address or phone number is shown. |
| PUB-29 | P2 | signed out | 1. Open `/find`.<br>2. Search for `Qqqzzz`.<br>3. Clear the box. | The page says that no player was found and suggests checking the spelling. After clearing, no old results stay on the page. |
| PUB-30 | P2 | signed out | 1. Open the site address, then `/tournaments/`, the tournament ID, then `/champions`. Use a tournament with a finished final.<br>2. Use a tournament with no finished division. | The first page is "Hall of Champions" and shows the champion of the finished division. The second page says "No champions crowned yet". |

## Club page and other links
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| PUB-31 | P1 | signed out | 1. Open the public page of a shared tournament and click the club name.<br>2. Read the tournament lists.<br>3. Click a tournament. | Live tournaments are under "Live Now". Others are under "Upcoming & Open" or "Past Tournaments". Draft tournaments are not in any list. The click opens the right public page. |
| PUB-32 | P3 | signed out | 1. Open the site address followed by `/qa-no-such-club`. | The page says "Organization not found" and has a **Go Home** button that works. |
| PUB-33 | P2 | signed out | 1. Open the site address followed by `/l/QAQAQA`. This is the kind of short link that a QR code uses, but with a wrong code. | The page says "This code has expired" and "Ask the tournament desk for a fresh QR code." **Go to home** opens the home page. |
| PUB-34 | P2 | signed out | 1. Open the site address followed by `/abc/def`.<br>2. Click **Go to home**. | The page says "Page not found" and "The link may be old or mistyped." The button opens the home page. |

## Home and information pages
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| PUB-35 | P1 | signed out | 1. Open the home page.<br>2. Click **Create a free account**.<br>3. Go back and click **Sign in**. | The first button opens the sign-up page. The second opens the sign-in page. |
| PUB-36 | P2 | new user | 1. Sign in.<br>2. Open the home page. | The page offers **Go to dashboard** in place of the sign-up button. The button opens your tournaments. |
| PUB-37 | P2 | signed out | 1. Open `/about`, `/pricing`, `/terms` and `/privacy`.<br>2. Scroll to the end of each page.<br>3. Read the browser tab title of each page. | Each page opens without sign-in. Terms and Privacy show a "Last updated" date. Pricing says "Free during the beta". Each title fits its page. |
| PUB-38 | P2 | signed out | 1. Open `/delete-account`.<br>2. Read the page.<br>3. Click **Sign in to delete**. Do not delete an account. | The page explains what is deleted and what is kept. The button opens the sign-in page. |

## Help center
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| PUB-39 | P2 | signed out | 1. Open `/help`.<br>2. Type `court` in "Search help topics".<br>3. Open one result.<br>4. Click the link back to the Help Center. | The list becomes shorter and shows the number of topics for "court". The topic shows steps and common problems. The link returns to the topic list. |
| PUB-40 | P2 | signed out | 1. Open `/help`.<br>2. Under "Filter by role", choose **Players**.<br>3. Type `zzzz` in the search box.<br>4. Click **Clear filters**. | Only topics for players stay after step 2. After step 3 the page says "No help topics found". After step 4 all topics are back. |

## Reviews
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| PUB-41 | P2 | new user | 1. Signed out, open the home page and click **Leave a review** at the bottom.<br>2. Sign in from that window.<br>3. Choose a rating, type a name, and write a review of about 50 characters that starts with `QA test`.<br>4. Click **Submit Review**. | The window asks you to sign in first and brings you back afterwards. Then you see "Thank you for your review. We read each one before it is published." The review does not appear on the home page yet. |
| PUB-42 | P3 | new user | 1. Open **Leave a Review**.<br>2. Leave the name empty and click **Submit Review**.<br>3. Type a name, write `ok` as the review, and submit again.<br>4. Click **Cancel**, then open the window again. | Step 2 shows "Please enter your name." Step 3 shows "Please write at least 10 characters." After step 4 the form is empty again and nothing was sent. |

## Overlays page
An overlay is a small web page that a video tool can place on top of a stream. You can test it in a normal browser tab.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DISP-01 | P1 | riverside-organizer | 1. Open Riverside City Championships 2026.<br>2. Open **Overlay Links** in the menu.<br>3. Click **Copy** in the "Tournament Board" row.<br>4. Paste the address in a private window. | A message says "Link copied!". The board opens in the private window without sign-in. |
| DISP-02 | P2 | riverside-scorer | 1. Sign in.<br>2. Open the site address, then `/tournaments/`, the tournament ID of Riverside City Championships 2026, then `/overlays`. | The page does not open. A message says that the page is for tournament organizers. You go to a page that your role can use. |
| DISP-03 | P1 | riverside-organizer | 1. In "Per Court Overlays", open the **Preview** of a court with a live match.<br>2. Open the **Preview** of a court with no match. | The live court shows **LIVE**, the players, the points and the game number. The empty court shows **UP NEXT** with its next match, or **IDLE**. |
| DISP-04 | P2 | riverside-organizer | 1. Open **Preview** in the "All Courts Ticker" row.<br>2. Watch it for one minute.<br>3. Compare it with **Match Control**. | A line of text moves across the screen. It has one part for each court with the right state: LIVE, UP NEXT or IDLE. |
| DISP-05 | P1 | riverside-organizer | 1. Open the "Tournament Board" of your live `QA-` tournament in a second window.<br>2. In **Match Control**, call a match to a court with **Call next**.<br>3. Watch the board. | The board shows "Report to" and the court name, with both sides of the match and "Called just now". When the match starts, the call goes away. |
| DISP-06 | P3 | summit-organizer | 1. Open the "Tournament Board" of a tournament with more than 4 courts.<br>2. Watch it for 30 seconds. | The board shows 4 courts at a time and changes to the next courts about every 9 seconds. |
| DISP-07 | P3 | riverside-organizer | 1. On the **Overlay Links** page, choose a division under "Bracket Embed Code". This is code that a club can paste into its own website.<br>2. Click **Preview**. | A page opens with only the bracket of the chosen division and "Powered by CourtMastr". |

## Scoreboards for video streams
OBS is a free program for video streams. You do not need it: open the addresses in a browser.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DISP-08 | P2 | signed out | 1. Open the site address, then `/obs/`, the tournament ID of a live shared tournament, then `/scoreboard`.<br>2. Add `?theme=light` to the end of the address and press Enter. | The page shows the number of live matches and their scores. If nothing is live, it says "No matches in progress". Step 2 shows the same content in light colors. |
| DISP-09 | P2 | riverside-organizer | 1. Open the scoring page of a live match in your `QA-` tournament and copy the match ID from the address bar.<br>2. In a private window, open the site address, then `/obs/`, the tournament ID, `/match/` and the match ID.<br>3. Add a point in the staff window. | The page shows both sides and the score of that match. The new point appears without a refresh. |

## Venue displays
A venue display is a set of private links for a screen in the hall. Create displays only in your own `QA-` tournament.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DISP-10 | P1 | riverside-organizer | 1. Open **Overlay Links** in your public `QA-` tournament.<br>2. In **Venue Displays**, type `QA Lobby` and click **Create display**.<br>3. Click **Copy link** for the TV board.<br>4. Open the link in a private window. | A window lists the links and warns that they will not be shown again. The TV board opens without sign-in. It shows a clock, "Now Playing", "Up Next" and a QR code. |
| DISP-11 | P2 | riverside-organizer | 1. In **Venue Displays**, leave the name empty and look at the button.<br>2. Create displays until you have 2.<br>3. Try to create a third one. | With no name, **Create display** is disabled. With 2 displays, the page shows "2 of 2 free displays used" and you cannot add another. If the page says "live scores: no limit", note it: this limit then does not apply. |
| DISP-12 | P1 | riverside-organizer | 1. Open a link of `QA Lobby` in a second window.<br>2. In **Venue Displays**, click **Revoke** for `QA Lobby`.<br>3. Click **Cancel** and check the list.<br>4. Click **Revoke** again and confirm.<br>5. Wait two minutes and add a point in a live match. | After **Cancel** nothing changes. After confirming, a message says "QA Lobby revoked" and one place becomes free. The open screen still shows scores, but new points can arrive more slowly. |
| DISP-13 | P1 | riverside-organizer | 1. Open the TV board on a computer that does not go to sleep.<br>2. Leave it open for at least 2 hours while scores change in your `QA-` tournament.<br>3. Look at it every 30 minutes. | The clock is right and the scores are current each time. The page does not freeze, go blank or ask for a sign-in. |
| DISP-14 | P1 | riverside-organizer | 1. Open the TV board on a second computer during a live match.<br>2. Turn off the internet on that computer for 2 minutes.<br>3. Add 3 points in the staff window on the first computer.<br>4. Turn the internet on again. Do not refresh. | The screen keeps the last information while it is offline. Within about one minute after the connection returns, it shows the right score. |
| DISP-15 | P3 | riverside-organizer | 1. Open the TV board link and refresh the page.<br>2. Click **Exit Display**. | After the refresh the board opens again in the same way. **Exit Display** leaves the TV view and opens a normal public page. |
