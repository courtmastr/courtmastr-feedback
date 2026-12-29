# Clubs and roles
This area covers the club's Organization page, club staff, the public club page, and what each role can open and do. Use the owner, organizer, scorer and check-in logins, `outsider`, and accounts you sign up yourself ("new user"). The clubs are shared: write down the old value before you change it, and put it back after the test.

## Club dashboard and tournament list
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CLUB-01 | P1 | lakeside-owner | 1. Sign in.<br>2. Look at the Tournaments page. | The list shows Lakeside tournaments, including Lakeside Autumn Classic 2026. Create tournament is shown. |
| CLUB-02 | P2 | lakeside-owner | 1. Type the address of the site followed by /dashboard.<br>2. Compare the live and upcoming numbers with the tournament list. | The numbers match the list. Live tournaments are under Live now. |
| CLUB-03 | P2 | lakeside-owner | 1. On the dashboard, click the button on a tournament under Live now. | The button says Manage. That tournament opens. |

## Organization page: profile
Only a Club admin can change the club. Owner logins are Club admins.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CLUB-04 | P1 | lakeside-owner | 1. Open Organization in the left menu.<br>2. Click each tab: Profile, Branding, Tournaments, Staff, Sponsors. | The club name is at the top. Each tab opens and shows only Lakeside data. |
| CLUB-05 | P1 | lakeside-owner | 1. Open the Profile tab.<br>2. Change About / Description.<br>3. Click Save Profile.<br>4. Refresh the page. | "Organization profile saved" shows. The new text is still there after the refresh. |
| CLUB-06 | P2 | lakeside-owner | 1. Open the Profile tab.<br>2. Clear Organization Name.<br>3. Try to save.<br>4. Refresh the page. | The empty name is not saved. The old name is back after the refresh. |
| CLUB-07 | P2 | lakeside-owner | 1. Open the Profile tab.<br>2. Type example.com in Website URL, without https://.<br>3. Save and refresh the page. | The value is saved. After the refresh it shows as https://example.com. |
| CLUB-08 | P3 | lakeside-owner | 1. Open the Profile tab.<br>2. Try Founded Year 1799, then 2101.<br>3. Try 2018 and save. | 1799 and 2101 are not saved. 2018 is saved. |
| CLUB-09 | P2 | lakeside-owner | 1. Open the Profile tab.<br>2. Try to change URL Slug (the short club name in the web address). | The field cannot be changed. The text says "Slug cannot be changed after creation". |
| CLUB-10 | P3 | lakeside-owner | 1. Change City / Location, but do not save.<br>2. Refresh the page. | The old city is back. |

## Organization page: branding and sponsors
Use your own simple test pictures. If the club already has a logo or banner, save a copy first and put it back.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CLUB-11 | P2 | summit-owner | 1. Open Organization, then Branding.<br>2. Click Upload new logo and choose a PNG smaller than 2 MB.<br>3. Click Save Logo.<br>4. Refresh the page. | "Logo updated" shows. The logo is still there after the refresh. |
| CLUB-12 | P2 | summit-owner | 1. On the Branding tab, choose a PDF file as the logo.<br>2. Then choose a picture larger than 2 MB. | Both files are refused with a message. The second message says "Branding assets must be 2 MB or smaller." |

## Organization page: staff
Staff are people who work for the club. A Club admin manages the club. An Organizer can create and run tournaments. Remove every person you add.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CLUB-13 | P1 | summit-owner | 1. Open Organization, then Staff.<br>2. Click Add staff.<br>3. Type the email of a new user account that is already confirmed.<br>4. Choose Organizer and click Add staff. | "Member added successfully" shows. The person is in the list as Organizer. |
| CLUB-14 | P1 | new user | 1. After CLUB-13, refresh the page or sign in again.<br>2. Open Tournaments. | You see the Summit tournaments and a Create tournament button. You see no other club. |
| CLUB-15 | P1 | summit-owner | 1. Add a second new user account with the role Club admin.<br>2. Ask that user to refresh and open Organization, then Staff. | The person is in the list as Club admin. They can see Add staff. |
| CLUB-16 | P2 | summit-owner | 1. Click Add staff.<br>2. Type the email of a person who is already in the list.<br>3. Click Add staff. | A message says the user is already a member. The list still shows the person once. |
| CLUB-17 | P2 | summit-owner | 1. Click Add staff.<br>2. Type the email of your own login.<br>3. Click Add staff. | You are not added again. Your role does not change. |
| CLUB-18 | P3 | summit-owner | 1. Click Add staff.<br>2. Leave Search User empty.<br>3. Type an email, then click Cancel. | Add staff is disabled while the field is empty. After Cancel, nobody is added. |
| CLUB-19 | P1 | summit-owner | 1. Click Add staff.<br>2. Type an email you own that has no account yet.<br>3. Choose Organizer and click Add staff. | "Invite saved. Share the sign-in link with them." shows. The email is in the list with the word Pending and an end date 14 days from now. |
| CLUB-20 | P1 | new user | 1. After CLUB-19, sign up with the invited email.<br>2. Confirm the code.<br>3. Open Tournaments. | You are a Summit organizer and can create a tournament. In the Staff tab, the person is no longer Pending. |
| CLUB-21 | P2 | summit-owner | 1. Invite an email with no account as Organizer.<br>2. Invite the same email again as Club admin. | There is one invite, not two. It shows Club admin. |
| CLUB-22 | P1 | summit-owner | 1. Invite an email with no account.<br>2. Click the remove button on the Pending row.<br>3. Click Cancel, then remove it again and click Confirm.<br>4. Sign up with that email. | Cancel keeps the invite. Confirm shows "Invite removed". The new account has no club. |
| CLUB-23 | P3 | summit-owner | 1. On the Staff tab, click Copy sign-in link.<br>2. Paste it in a private window. | "Sign-in link copied" shows. The link opens the sign-in page. |
| CLUB-24 | P1 | summit-owner | 1. Find a new user you added to the club staff. Also add them to one of your `QA-` tournaments, in its Settings, Access.<br>2. In the Staff tab click the remove button and read the window.<br>3. Tick the `QA-` tournament and confirm.<br>4. Ask the user to refresh and open Tournaments. | The window lists the tournaments of this club where they have a role. Nothing is ticked at first. "Staff member removed" shows. The user no longer sees the club or that tournament. A tournament you leave unticked stays open to them. |
| CLUB-32 | P2 | summit-owner | 1. Ask a new user on your club staff to create a `QA-` tournament, so that they are its only owner.<br>2. In the Staff tab click the remove button for that user.<br>3. Look at that tournament in the window, then cancel. | That tournament cannot be ticked. The text says that they are the only owner, and to choose Make owner for another organizer first. |
| CLUB-25 | P1 | summit-owner | 1. On the Staff tab, find your own row. | There is no remove button on your own row. You cannot leave the club without an admin by mistake. |
| CLUB-26 | P2 | summit-owner | 1. On the Staff tab, look at Tournament volunteers. Volunteers help at one tournament only. | The summit scorer and check-in logins are listed with their tournament and their role. |

## Organization page: sponsors and tournaments
A sponsor is a company that supports the club.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CLUB-27 | P2 | summit-owner | 1. Open Organization, then Sponsors.<br>2. Type a Sponsor Name without a logo and look at Add Sponsor.<br>3. Add a logo picture and click Add Sponsor.<br>4. Delete this sponsor. | Add Sponsor is disabled without a logo. Then "Sponsor added" shows and the count goes up by 1. After the delete, "Sponsor removed" shows. |
| CLUB-28 | P3 | summit-owner | 1. Open Organization, then Tournaments.<br>2. Click the arrow on one tournament. | Only Summit tournaments are listed. The tournament you clicked opens. |

## Public club page
This page is for everybody. Its address is the site address, then /, then the club URL Slug from the Profile tab.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CLUB-29 | P1 | signed out | 1. Open the Lakeside public club page.<br>2. Click a tournament. | The page shows the club name and its tournaments without sign-in. The tournament page opens. |
| CLUB-30 | P2 | lakeside-owner | 1. Change City / Location and save.<br>2. Open the public club page in a private window. Refresh it for up to 2 minutes.<br>3. Put the old city back. | The public page shows the new city. |
| CLUB-31 | P3 | signed out | 1. Type the site address followed by /no-such-club-qa.<br>2. Click Go Home. | "Organization not found" shows. Go Home opens the home page. |

## What each role sees
A scorekeeper enters match scores. A check-in volunteer marks players as arrived. Both work for one tournament only.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| ROLE-01 | P1 | lakeside-owner | 1. Open Lakeside Autumn Classic 2026.<br>2. Look at the left menu. Open Tournament Settings, Registrations, Match Control and Check-in. Change nothing. | All four pages open. |
| ROLE-02 | P1 | organizer | 1. Create a tournament named QA-role-organizer.<br>2. Open its Tournament Settings, Registrations, Courts and Categories. | You can create it and all four pages open. |
| ROLE-03 | P1 | lakeside-scorer | 1. Sign in.<br>2. Open Lakeside Autumn Classic 2026 and its list of matches. | You can open the matches to score. Create tournament, Organization, Players and Tournament Settings are not in the menu. |
| ROLE-04 | P1 | lakeside-checkin | 1. Sign in.<br>2. Open Check-in for Lakeside Autumn Classic 2026. | The check-in page opens with the players. Create tournament, Organization, Players and Tournament Settings are not in the menu. |
| ROLE-05 | P1 | outsider | 1. Sign in.<br>2. Open Tournaments. | No club tournaments are listed. There is no Create tournament button and no Organization in the menu. |
| ROLE-06 | P2 | signed out | 1. Open the home page, then the public page of Lakeside Autumn Classic 2026. | The public page opens. There are no buttons to change the tournament. |

## Typing a page address directly
First sign in as `lakeside-owner`, open Lakeside Autumn Classic 2026 and copy its address. Add the ending named in each case. Use a private window for the second login.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| ROLE-07 | P1 | lakeside-scorer | 1. Open the tournament address with /settings at the end. | Settings do not open. You go to the match list. The message says "That page is for tournament organizers. Here is what your role can do." |
| ROLE-08 | P1 | lakeside-scorer | 1. Open the tournament address with /registrations, then /match-control, at the end. | Neither page opens. You go to the match list each time. |
| ROLE-09 | P1 | lakeside-scorer | 1. Open the tournament address with /checkin at the end. | Check-in does not open. You go to the match list. |
| ROLE-10 | P1 | lakeside-checkin | 1. Open the tournament address with /settings at the end. | Settings do not open. You go to the check-in page with a message. |
| ROLE-11 | P1 | lakeside-checkin | 1. Open the tournament address with /matches at the end. | You cannot open the scoring list. You go to the check-in page. |
| ROLE-12 | P1 | outsider | 1. Open the tournament address with /settings, /registrations and /checkin at the end. | None of the pages open. The message says "That page is for tournament staff." and the public page opens. You see no email or phone number. |
| ROLE-13 | P1 | outsider | 1. Type the site address followed by /org/profile.<br>2. Then try /tournaments/create and /players. | None of the pages open. The message says "You do not have access to that page." and the dashboard opens. |
| ROLE-14 | P1 | signed out | 1. Open the tournament address with /settings at the end. | The sign-in page opens. No tournament data shows. |
| ROLE-15 | P2 | lakeside-owner | 1. Type the site address followed by /super/dashboard. This page is only for the company that runs CourtMastr. | The page does not open. The message says "You do not have access to that page." |

## Club admin and organizer: the difference
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| ROLE-16 | P1 | organizer | 1. Open Organization, then Staff. | You can see the staff names. There is no Add staff button, no remove button and no email addresses. |
| ROLE-17 | P1 | organizer | 1. Open Organization.<br>2. Look at the Profile, Branding and Sponsors tabs.<br>3. Try to change About / Description. | You can read the three tabs but not change them. There is no save button. |
| ROLE-18 | P1 | organizer | 1. Ask `lakeside-owner` to create a tournament named QA-role-owner.<br>2. Open its address with /settings at the end. | The settings do not open. Being a club Organizer does not let you manage a tournament that another person created. |
| ROLE-19 | P1 | lakeside-owner | 1. Open the tournament QA-role-organizer, created by `organizer` in ROLE-02.<br>2. Open Tournament Settings. | The settings open. A Club admin can manage every tournament of the club. |

## Tournament organizer
A tournament organizer runs one tournament. This is set in Tournament Settings, on the Access tab.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| ROLE-20 | P1 | lakeside-owner | 1. Open Tournament Settings of QA-role-owner, then Access.<br>2. In the Team card, enter the email of a confirmed new user account that has no club.<br>3. Choose the Organizer role and click Add.<br>4. Ask that user to refresh and open the tournament settings. | "Team member added" shows. The new user can open the settings of this tournament. |
| ROLE-21 | P1 | new user | 1. After ROLE-20, open Tournaments.<br>2. Type the address of Lakeside Autumn Classic 2026 with /settings at the end. | Your list shows only QA-role-owner. The settings of Lakeside Autumn Classic 2026 do not open. |
| ROLE-22 | P2 | lakeside-owner | 1. In the Team card, enter an email that has no account.<br>2. Click Add. | A message says that no signed-up user has this email. Nobody is added. |
| ROLE-23 | P1 | lakeside-owner | 1. Remove the new user from the Team card.<br>2. Ask the user to refresh the tournament settings page. | "Team member removed" shows. The new user can no longer open the settings. |
| ROLE-24 | P2 | lakeside-owner | 1. Open the Team card and find the person marked Owner.<br>2. Try to remove that person. | You cannot remove the only owner. A tournament always keeps at least one owner. |
| ROLE-34 | P1 | lakeside-owner | 1. In a `QA-` tournament that you created, add a new user as Organizer in the Team card.<br>2. Press **Make owner** next to them and confirm.<br>3. As the new owner, remove the first owner from the team. | A message says that the person is now an owner. Both people are owners after step 2. In step 3 the first owner can be removed, because there is another one. |

## Clubs cannot see each other
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| ROLE-25 | P1 | riverside-owner | 1. Open Tournaments, then Organization and its Staff and Tournaments tabs. | Only Riverside tournaments and staff are shown. Nothing from Lakeside or Summit shows. |
| ROLE-26 | P1 | riverside-owner | 1. Open the address of Lakeside Autumn Classic 2026 with /settings, then /registrations, at the end. | Neither page opens. The message says "That page is for tournament staff." |
| ROLE-27 | P1 | riverside-scorer | 1. Open the address of Lakeside Autumn Classic 2026 with /matches at the end. | The match list for scoring does not open. |
| ROLE-28 | P1 | summit-organizer | 1. Create a tournament named QA-role-summit.<br>2. Ask `riverside-organizer` to look for it in Tournaments. | The Riverside organizer does not see the tournament. |

## Volunteers with a PIN
A check-in PIN or a court code lets a helper work without an account. "scorekeeper PIN" in the Login column means a court code. Use a private window. Open the tournament address with /scoring-access or /checkin-access at the end.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| ROLE-29 | P1 | scorekeeper PIN | 1. Open the /scoring-access page of your club's live tournament.<br>2. Type a court code and click Enter Volunteer Mode. | The scoring page opens. The top says Volunteer mode and the tournament name. There are no settings or registrations. Only the match on that court can be scored. |
| ROLE-30 | P1 | check-in PIN | 1. Open the /checkin-access page of the live tournament.<br>2. Type the check-in PIN and click Enter Volunteer Mode.<br>3. Now open the /scoring-access page. | The check-in page opens. The scoring page asks for a court code; you cannot score. |
| ROLE-31 | P2 | signed out | 1. Open the /scoring-access page.<br>2. Type 5 digits and click Enter Volunteer Mode. | "A court code has 8 digits" shows. You do not get in. |
| ROLE-32 | P1 | check-in PIN | 1. Open the /scoring-access page.<br>2. Type the check-in PIN once and click Enter Volunteer Mode. | An error shows. You do not get in, because this PIN is for the other job. |
| ROLE-33 | P2 | scorekeeper PIN | 1. Enter volunteer mode with a court code.<br>2. Click Exit volunteer mode.<br>3. Press the browser Back button. | The code page shows after you exit. Back does not let you score without the code. |
