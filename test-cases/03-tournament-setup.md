# Tournament setup
This area covers how a club makes and prepares a tournament: the create steps, the dashboard, settings, categories, courts, volunteer PINs, the public page and the tournament states. Use lakeside-owner and organizer for most cases, and change only your own tournaments with names that start with `QA-`.

## Tournament list
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-01 | P1 | lakeside-owner | 1. Sign in.<br>2. Click "Tournaments" in the left menu. | The page title is "Tournaments". Each row shows the name, dates, format, status label and a next step, for example "Set up categories" or "Open match control". The newest start date is first. |
| SETUP-02 | P1 | outsider | 1. Sign in.<br>2. Type the address of the site followed by /tournaments/create. | The create page does not open. A message says "You do not have access to that page." |
| SETUP-03 | P1 | riverside-owner | 1. Copy the address of the Lakeside Autumn Classic 2026 dashboard from another tester.<br>2. Sign in as riverside-owner.<br>3. Paste the address with /settings at the end. | The Settings page does not open. A message says "That page is for tournament staff." |

## Create a tournament (4 steps)
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-04 | P1 | lakeside-owner | 1. Open "Tournaments" and click "Create tournament".<br>2. Type the name QA-SETUP and your initials. Choose a start date next week and an end date one day later. Click "Continue".<br>3. Tick "Men's Singles" and "Women's Doubles". Click "Continue".<br>4. Keep "Court 1". Click "Add Court". Click "Continue".<br>5. Keep the settings and click "Create Tournament". | A message says "Tournament created." The dashboard of the new tournament opens with "Draft Mode". It has 2 categories (events such as Men's Singles) and 2 courts. Use this tournament in the cases below when they say "your QA tournament". |
| SETUP-05 | P2 | lakeside-owner | 1. Open "Create Tournament".<br>2. Leave all fields empty.<br>3. Type only 2 letters in "Tournament Name" and choose both dates.<br>4. Type a third letter. | "Continue" is disabled when the form is empty and when the name has 2 letters. It is enabled when the name has 3 letters. |
| SETUP-06 | P1 | lakeside-owner | 1. Open "Create Tournament".<br>2. Type a name.<br>3. Choose an end date that is before the start date. | The message "End date must be on or after the start date." is shown. "Continue" stays disabled. |
| SETUP-07 | P2 | lakeside-owner | 1. Open "Create Tournament" and fill the name and both dates.<br>2. In "Registration Deadline (Optional)" choose a day after the start date.<br>3. Change it to the start date.<br>4. Change it to a day before the start date. | First the message "Registration deadline must be on or before the start date." is shown and "Continue" is disabled. After step 3 and step 4 there is no message. |
| SETUP-08 | P1 | lakeside-owner | 1. In the create steps, go to "Categories".<br>2. Do not tick anything. | The hint "Add at least one category to continue." is shown. "Continue" is disabled. |
| SETUP-09 | P2 | lakeside-owner | 1. Create a new tournament with a name that starts with QA-CUSTOM.<br>2. In "Categories" click "Add Custom Category".<br>3. Type "Under 15 Fun" as Category Name. Choose Type "Doubles" and Gender "Open".<br>4. Finish all steps.<br>5. Open "Categories" in the left menu. | The category "Under 15 Fun" is in the new tournament and shows as doubles. |
| SETUP-10 | P2 | lakeside-owner | 1. In the create steps, go to "Courts".<br>2. Try to delete "Court 1" when it is the only court.<br>3. Click "Add Court" two times.<br>4. Delete the middle court. | The only court cannot be deleted. After you add courts there are 3. After the delete there are 2, named "Court 1" and "Court 2". |
| SETUP-74 | P2 | lakeside-owner | 1. In "Create Tournament", go to the categories step and add a custom category.<br>2. Leave its name empty and try to continue.<br>3. Type a name and continue. | With no name you see "Name every custom category, or remove the ones you do not need." and you cannot continue. With a name you can. |
| SETUP-11 | P2 | lakeside-owner | 1. In the create steps, go to "Settings".<br>2. Open the "Scoring format" list.<br>3. Turn off "Allow Self-Registration". | The list has "3 games to 21, rally point (BWF)", "1 game to 21, rally point" and "3 games to 15, rally point". The first is chosen by default. (Rally point: every rally gives a point. BWF: the world badminton body.) When self-registration is off, "Require Admin Approval" is disabled. |
| SETUP-12 | P2 | lakeside-owner | 1. In the create steps, fill the first 3 steps.<br>2. Click "Back" until you are on the first step.<br>3. Click "Continue" again. | Your name, dates, categories and courts are still filled in. |
| SETUP-13 | P3 | lakeside-owner | 1. Fill the first create step with the name QA-REFRESH. Go to the second step.<br>2. Refresh the browser.<br>3. Open "Tournaments". | The form starts again and is empty. No tournament named QA-REFRESH is in the list. |
| SETUP-14 | P1 | lakeside-owner | 1. Fill all create steps with the name QA-DOUBLE and your initials.<br>2. On the last step, click "Create Tournament" two times very fast.<br>3. Open "Tournaments". | Only one tournament with this name is in the list. |
| SETUP-15 | P1 | organizer | 1. Sign in as organizer.<br>2. Create a tournament with the name QA-ORG and your initials. | The tournament is created and the dashboard opens. A club organizer can create a tournament. |

## Dashboard and Setup Checklist
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-16 | P1 | lakeside-owner | 1. Open your QA tournament while it is a draft.<br>2. Look at the "Setup Checklist" card. | The card shows how many steps are done, for example "1/7". "Courts Configured" is complete and shows how many courts are ready. |
| SETUP-17 | P2 | lakeside-owner | 1. Open the dashboard of your QA tournament.<br>2. Open the "Manage" menu.<br>3. Click "Export Backup (.xlsx)". | A spreadsheet file is downloaded. A message says "Backup exported". |
| SETUP-18 | P2 | lakeside-scorer | 1. Sign in.<br>2. Open Lakeside Autumn Classic 2026.<br>3. Look at the dashboard. Do not change anything. | The main button is "Score matches". There is no "Manage" menu with "Settings" or "Delete Tournament". |

## Settings: General
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-19 | P1 | lakeside-owner | 1. Open your QA tournament. Click "Tournament Settings" in the left menu.<br>2. Compare Start Date and End Date with the dates you chose when you created it. | The dates are the same as the dates you chose. |
| SETUP-20 | P1 | lakeside-owner | 1. In the "General" tab, change Description and Location.<br>2. Click "Save changes".<br>3. Refresh the page. | Before saving, a bar shows "Unsaved changes" and "Basic information". After saving, a message says "Basic information saved". After the refresh the new text is still there. |
| SETUP-21 | P2 | lakeside-owner | 1. In the "General" tab, change Location.<br>2. Click the "Scoring" tab, then go back to "General".<br>3. Refresh the page without saving. | The change is kept when you switch tabs. After the refresh the old saved Location is shown. |
| SETUP-22 | P2 | lakeside-owner | 1. In the "General" tab, set End Date before Start Date.<br>2. Click "Save changes".<br>3. Refresh the page. | An error message is shown. After the refresh the old dates are shown. |
| SETUP-23 | P2 | lakeside-owner | 1. In "Scheduling Settings", change the rest time to 20 minutes and the match duration to 40 minutes.<br>2. Click "Save changes".<br>3. Refresh the page. | A message says "Scheduling settings saved". The values are still 20 and 40. |

## Settings: Scoring and ranking
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-24 | P1 | lakeside-owner | 1. Open the "Scoring" tab of a draft QA tournament.<br>2. Choose each Scoring Preset: 21x3, 21x1 and 15x3.<br>3. Leave 15x3 chosen and click "Save changes".<br>4. Refresh the page. | "Match Format Preview" changes with each preset. A message says "Scoring settings saved". 15x3 is still chosen after the refresh. (15x3: best of 3 games, first to 15 points.) |
| SETUP-25 | P2 | lakeside-owner | 1. Open the "Scoring" tab of a draft QA tournament.<br>2. Choose 21x3.<br>3. Change "Points to Win Game" to 11.<br>4. Save and refresh. | The preset changes to "Custom". The value 11 is still there after the refresh. |
| SETUP-26 | P2 | lakeside-owner | 1. In the "Scoring" tab, open one category in "Category Overrides (Optional)".<br>2. Turn on "Use category-specific scoring".<br>3. Choose different values and click "Save changes".<br>4. Refresh the page. | The values of this category are saved. The scoring of the tournament and of other categories did not change. |
| SETUP-27 | P2 | lakeside-owner | 1. In "Leaderboard Ranking Settings", open "Default Ranking Preset".<br>2. Choose "Simple Ladder".<br>3. Click "Save changes" and refresh. | The choices are "CourtMastr Default", "BWF Strict" and "Simple Ladder". (A ranking preset decides the order when players have equal results.) A message says "Leaderboard ranking settings saved". "Simple Ladder" is still chosen. |
| SETUP-28 | P3 | lakeside-owner | 1. Change "Default Progression Mode" to "Phase Reset (Elimination Only)".<br>2. Click "Save changes" and refresh. | The new choice is kept. The other choice is "Carry Forward (Pool + Elimination)". |

## Settings: Registration
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-29 | P1 | lakeside-owner | 1. Open the "Registration" tab.<br>2. Turn off "Allow Self-Registration".<br>3. Click "Save changes" and refresh. | "Require Admin Approval" becomes disabled. A message says "Registration settings saved". The switch is still off after the refresh. |
| SETUP-30 | P2 | lakeside-owner | 1. Open the "Registration" tab.<br>2. Change "Players can check themselves in" and "Require check-in before a match".<br>3. Save and refresh. | Both switches keep the new position. (Check-in: the player tells the desk that they are at the venue.) |

## Settings: Logo and sponsors
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-31 | P2 | lakeside-owner | 1. Open the "Public page" tab.<br>2. Use "Upload tournament logo" to choose a PNG or JPEG picture smaller than 2 MB.<br>3. Click "Save changes" and refresh. | You see a preview of the logo. A message says "Branding saved". The logo is still there after the refresh. |
| SETUP-32 | P2 | lakeside-owner | 1. Open the "Public page" tab.<br>2. Choose a picture bigger than 2 MB as the logo.<br>3. Click "Save changes" if the button is shown.<br>4. Refresh the page. | The message "Branding assets must be 2 MB or smaller." is shown. The logo did not change. |
| SETUP-33 | P2 | lakeside-owner | 1. Open the "Public page" tab.<br>2. Choose a GIF picture as the logo.<br>3. Click "Save changes" if the button is shown.<br>4. Refresh the page. | The message "Branding assets must be PNG, JPEG or WebP images." is shown. The logo did not change. |
| SETUP-34 | P2 | lakeside-owner | 1. Click "Add Sponsor".<br>2. Type a Sponsor Name and choose a Sponsor Logo.<br>3. Type https://example.com in "Website (Optional)".<br>4. Save and refresh. | The sponsor is saved and the counter shows "1/20". |
| SETUP-35 | P2 | lakeside-owner | 1. Click "Add Sponsor".<br>2. Click "Save changes" with an empty name.<br>3. Type a name but no logo. Save again. | First: "Every sponsor needs a name before saving." Then a message says that the sponsor needs a logo before saving. The sponsor is not saved. |
| SETUP-36 | P3 | lakeside-owner | 1. Add a sponsor with a name and a logo.<br>2. Type hello in "Website (Optional)".<br>3. Click "Save changes". | A message says that the sponsor needs a valid website URL. The sponsor is not saved. |

## Settings: Volunteer PINs and organizers
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-37 | P1 | lakeside-owner | 1. Open the "Access" tab of your QA tournament.<br>2. In the "Scorekeeper" card click "Generate PIN".<br>3. Refresh the page. | A new PIN is shown one time. A message says it is shown only once. After the refresh "Current PIN" shows "Configured" and not the PIN. (PIN: a short number code for volunteers who have no account.) |
| SETUP-38 | P2 | lakeside-owner | 1. In the "Check-in" card, type 5 digits in "Set or Reset PIN".<br>2. Click "Save PIN". | The message "PIN must be 6 to 8 digits" is shown. The PIN is not saved. |
| SETUP-39 | P2 | lakeside-owner | 1. In the "Check-in" card, type the same digit 6 times.<br>2. Click "Save PIN". | An error says to choose a PIN that is not one repeated digit or a run of digits. The PIN is not saved. |
| SETUP-40 | P1 | scorekeeper PIN | 1. Copy the Scorekeeper "Direct Access Link" of your QA tournament.<br>2. Open it in a private window. Type the PIN of your QA tournament and click "Enter Volunteer Mode".<br>3. In the first window, as the owner, click "Generate PIN" in the "Scorekeeper" card.<br>4. Refresh the private window. | The first PIN opens volunteer mode. After the new PIN is made, the old volunteer session ends. The old PIN does not work. The new PIN works. |
| SETUP-41 | P1 | scorekeeper PIN | 1. In a private window, sign in to your QA tournament with its Scorekeeper PIN.<br>2. In the first window, as the owner, turn off "Enable Scorekeeper access".<br>3. Refresh the private window. | The volunteer can no longer work in the tournament. The PIN is refused. |
| SETUP-42 | P1 | lakeside-owner | 1. Open the "Access" tab. Go to the "Team" card.<br>2. Type the email of your "new user" account, choose the Organizer role and click "Add".<br>3. Sign in as the new user in a private window and open "Tournaments". | A message says "Team member added". The new user sees your QA tournament and can open its settings. |
| SETUP-43 | P2 | lakeside-owner | 1. In the "Team" card, type an email that has no account, for example nobody-qa@example.com.<br>2. Click "Add". | An error says that no signed-up user has this email. The list does not change. |
| SETUP-44 | P1 | lakeside-owner | 1. In the "Team" card, remove the new user that you added.<br>2. As the new user, refresh the settings page of the tournament. | A message says "Team member removed". The new user can no longer open the settings. |
| SETUP-45 | P2 | lakeside-owner | 1. Open the "Team" card of a QA tournament that you created.<br>2. Try to remove yourself, the Owner. | You cannot remove the only owner. After you make another organizer an owner with **Make owner**, you can be removed. |
| SETUP-75 | P1 | lakeside-owner | 1. In Settings, note the start date, end date and registration deadline.<br>2. Change only the description and save.<br>3. Refresh the page. If you can, repeat on a computer set to a United States time zone. | All three dates are the same as before. Under the deadline you can read "Entries close at 11:59 PM on this date". |

## Categories
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-46 | P1 | lakeside-owner | 1. Open "Categories" in the left menu of your QA tournament.<br>2. Click "Add Category".<br>3. Open the "Format" list. | The formats are "Single Elimination" (lose once and you are out), "Double Elimination" (lose twice and you are out), "Round Robin" (everyone plays everyone) and "Pool Play to Elimination" (small groups first, then knockout). |
| SETUP-47 | P1 | lakeside-owner | 1. Click "Add Category".<br>2. Choose Type, Gender, an Age Group and the format "Round Robin".<br>3. Click "Add".<br>4. Add one more category with each other format. | "Category Name" fills in by itself when you change type, gender or age group. A message says "Category added" each time. Each new card shows its format. |
| SETUP-48 | P2 | lakeside-owner | 1. Click "Add Category".<br>2. Delete all text in "Category Name".<br>3. Click "Add".<br>4. Click "Cancel". | The message "Category name is required" is shown. After "Cancel" no new category is in the list. |
| SETUP-49 | P1 | lakeside-owner | 1. On a category card, open the menu with three dots.<br>2. Click "Edit Category".<br>3. Change the name and the format. Click "Update".<br>4. Refresh the page. | A message says "Category updated". The card shows the new name and format after the refresh. |
| SETUP-50 | P1 | lakeside-owner | 1. On the card of a QA category with no matches, open the menu and click "Delete Category".<br>2. Click "Cancel".<br>3. Repeat and click "Delete". | The dialog title is "Delete Category?". "Cancel" keeps the category. "Delete" removes it and shows "Category deleted". |
| SETUP-51 | P1 | lakeside-owner | 1. Use a QA category that has at least 2 approved entries and no matches.<br>2. Open the menu on the card and click "Open Check-in".<br>3. Open the menu again and click "Close Check-in". | The messages are "Check-in is now open" and "Check-in closed". With fewer than 2 approved entries these menu items are not shown. |

## Courts and venue
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-52 | P1 | lakeside-owner | 1. Open "Courts" in the left menu of your QA tournament.<br>2. Click "Add Court". Type the name "Court A" and a number that is not used.<br>3. Save and refresh. | A message says "Court added". "Court A" is in the list after the refresh. |
| SETUP-53 | P2 | lakeside-owner | 1. Click "Add Multiple".<br>2. Type 0, then 21, and try to add.<br>3. Type 3 and add. | For 0 and 21 the message is "Please enter a number between 1 and 20". For 3 a message says "Added 3 courts". |
| SETUP-54 | P2 | lakeside-owner | 1. Open the menu "More actions" on the first court.<br>2. Click "Move later".<br>3. Refresh the page. | The court is now second and stays there after the refresh. "Move earlier" is disabled for the first court and "Move later" is disabled for the last court. |
| SETUP-55 | P1 | lakeside-owner | 1. On a court with no match, click "Set maintenance".<br>2. Try to confirm without a reason.<br>3. Type the reason "Wet floor" and confirm.<br>4. Click "Set available". | A reason is needed. Then a message says the court is set to maintenance (it cannot be used for matches). After "Set available" a message says the court is now available. |
| SETUP-56 | P1 | lakeside-owner | 1. Open the menu on a court with no match and click "Delete".<br>2. Confirm in the "Delete Court?" dialog. | A message says "Court deleted". The court is not in the list. |
| SETUP-57 | P2 | lakeside-owner | 1. Use a QA tournament that you do not need.<br>2. Open "Courts" and delete all courts one by one.<br>3. Click "Add Courts" in the empty page and add 1 court. | After the last delete the page says "No courts configured. Add courts to start scheduling matches." After you add a court it is in the list. |
| SETUP-58 | P3 | lakeside-owner | 1. Use a QA tournament with no matches. Open "Courts". Click "Edit" next to "Plays on: Own courts".<br>2. Type a name that starts with QA-VENUE in "New venue name".<br>3. Click "Create and move". | A message says "Now playing at" and the new name. The line "Plays on" shows the new venue. (Venue: the place with the courts.) |
| SETUP-59 | P2 | lakeside-owner | 1. Open "Match Control" in the left menu and click "Planner".<br>2. Find "Court time". Choose a court. Set "To" earlier than "From".<br>3. Set "To" later than "From" and click "Add".<br>4. Remove the row again. | "Add" is disabled while "To" is not later than "From". Then the messages are "Court time added" and "Court time removed". (Court time: the hours when a court can be used.) |

## Public page panel
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-60 | P1 | lakeside-owner | 1. Open the dashboard of a draft QA tournament.<br>2. Look at the "Public Page" card. | The label is "Private". The text says that the public page goes live when you open registration. The button "Not public yet" is disabled. |
| SETUP-61 | P1 | lakeside-owner | 1. Use a QA tournament with open registration.<br>2. In the "Public Page" card, copy the link.<br>3. Open it in a private window without signing in. | The label is "Public". The page shows the tournament name and dates to a person who is not signed in. |
| SETUP-62 | P2 | lakeside-owner | 1. In the "Public Page" card of a QA tournament, click the pencil next to the address.<br>2. Type QA My Event and your initials. Save.<br>3. Open the new address in a private window. | A message says "URL updated". Capital letters become small letters and spaces become "-". The page opens with the new address. |
| SETUP-63 | P3 | lakeside-owner | 1. Open the QR button in the "Public Page" card of a public QA tournament.<br>2. Click "Download QR". Then click "Copy Link". | The window title is "Share Public Page". A QR picture is saved. A message says "Link copied to clipboard". |

## Tournament states
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-64 | P1 | lakeside-owner | 1. Open a draft QA tournament.<br>2. Open the "Manage" menu and click "Open Registration".<br>3. Look at the menu again. | The label changes to "Registration Open". The main button is "Review Registrations". "Open Registration" is no longer in the menu. |
| SETUP-65 | P1 | lakeside-owner | 1. Use a QA tournament with open registration. Open "Tournament Settings".<br>2. Click the "Move to" button at the top.<br>3. Click Cancel.<br>4. Click it again and click "Close registration". | The dialog says "Close registration?". Cancel changes nothing. After you confirm, a message says the tournament is now Registration Closed. The top of the page shows that roster registration is closed. |
| SETUP-66 | P1 | lakeside-owner | 1. Continue with the same QA tournament on "Tournament Settings".<br>2. Click the "Move to" button and confirm, one step at a time, until the tournament is Live.<br>3. Read each dialog. | The dialogs come in this order: "Start seeding?", "Finish seeding?", "Lock the draw?", "Start the tournament?". You cannot skip a step. At the end the label is Live. (Seeding: strong players are placed apart in the draw.) |
| SETUP-67 | P1 | lakeside-owner | 1. Use the QA tournament that is Live. Open "Tournament Settings" and the "Scoring" tab.<br>2. Try to change the tournament "Scoring Preset". | The tournament scoring fields are disabled. A message says the scoring format is locked in this state. |
| SETUP-68 | P2 | lakeside-owner | 1. Use the QA tournament that is Live.<br>2. Open the "Manage" menu on the dashboard and click "Share Scoring Link".<br>3. Copy the link and open it in a private window. | A message says "Scoring link copied!". The link opens the "Scorekeeper PIN" page of your QA tournament. |
| SETUP-69 | P1 | lakeside-owner | 1. Use a QA tournament that is Live and has matches that are not played. No match is on a court.<br>2. On "Tournament Settings" click the button to move to Completed.<br>3. Try to confirm without the tick.<br>4. Tick "I understand unfinished matches will have no result" and click "Complete anyway". | The dialog title is "Complete with matches unfinished?" and it shows how many matches are not played. "Complete anyway" is disabled until you tick the box. Then the tournament is Completed. |
| SETUP-70 | P1 | lakeside-owner | 1. Use a QA tournament that is Live and has a match on a court.<br>2. Try to complete the tournament. | The tournament is not completed. An error says which matches are called, on court or in progress. |
| SETUP-71 | P1 | lakeside-owner | 1. Open "Tournament Settings" of a completed QA tournament.<br>2. Click "Reopen tournament" and confirm. | A message says "Tournament reopened. It is Live again." Categories, entries and results are still there. |

## Delete a tournament
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| SETUP-72 | P1 | lakeside-owner | 1. Open "Tournament Settings" of a QA tournament that you do not need. It must not be Live.<br>2. In "Danger Zone" click "Delete Tournament".<br>3. Type a wrong name.<br>4. Type the exact name and click "Delete Tournament". | The "Delete Tournament" button in the window is disabled until the name is exactly the same. Then the tournament is not in the list. |
| SETUP-73 | P1 | lakeside-owner | 1. Use a QA tournament that is Live and has no match on a court.<br>2. Try to delete it in "Tournament Settings".<br>3. Open the tournament list. | A message says why it cannot be deleted. A Live tournament must be completed first. The tournament is still in the list. |
