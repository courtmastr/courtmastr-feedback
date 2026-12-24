# Players and registration
This area covers how players enter a tournament, how the organizer manages entries, and the club's list of players. Use `organizer` (Lakeside) for the organizer cases, a new user for the player cases, and `outsider`, `riverside-organizer` and `lakeside-checkin` for the permission cases.

**Before you start**

- As `organizer`, create a tournament named `QA-<date>-<initials>-reg` with three events: Men's Singles, Men's Doubles and Mixed Doubles. Use exactly these names, because the import samples need them.
- Open registration for it. In its settings, on the Registration tab, keep "Allow Self-Registration" and "Require Admin Approval" on.
- Do every case that changes data in this tournament, never in a shared live tournament.
- For the player cases, sign up a new user with a first and last name, and confirm the email. The registration page is the tournament's address with `/register` at the end.

**Words used here**

- Singles: one player against one player. Doubles: two players against two. Mixed doubles: each pair is one man and one woman.
- Entry or registration: a player or pair in one event. The app also calls an event a "category".
- Bracket or draw: the plan of who plays whom. Bye: a free pass to the next round when there are not enough players.
- Bib: the number a player wears. The app gives it at check-in.

## Player self-registration
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| REG-01 | P1 | new user | 1. Open the registration page.<br>2. Tick Men's Singles.<br>3. Click "Submit entry". | You see "Entry sent", the event name and "The organizer will confirm your entry." |
| REG-02 | P1 | new user | 1. After REG-01, click "My dashboard".<br>2. Look under "My registrations". | The tournament is listed with Men's Singles (Pending). You see only your own entries. |
| REG-03 | P1 | new user | 1. Open the registration page.<br>2. Tick Men's Doubles.<br>3. Type a partner's first and last name. Leave the partner's email empty.<br>4. Click "Submit entry". | The entry is sent. The organizer sees one doubles entry with both names. |
| REG-04 | P2 | new user | 1. Open the registration page.<br>2. Tick no event.<br>3. Click "Submit entry". | You see "Choose at least one event." Nothing is sent. |
| REG-05 | P2 | new user | 1. Tick Mixed Doubles.<br>2. Leave "Partner's name" empty.<br>3. Click "Submit entry". | You see "Enter your partner's name." Nothing is sent. |
| REG-06 | P1 | new user | 1. After REG-01, open the registration page again.<br>2. Tick Men's Singles again.<br>3. Click "Submit entry". | The second entry is refused with an error message. The organizer still sees one Men's Singles entry for you. |
| REG-07 | P2 | new user | 1. Open the registration page.<br>2. Try to change "First name", "Last name" and "Email". | You cannot change them. They come from your account. |
| REG-08 | P1 | signed out | 1. Open the registration page.<br>2. Sign in as a new user when asked. | You are sent to the sign-in page first. After you sign in, you return to the registration page. |
| REG-09 | P1 | new user | 1. Ask the organizer to turn off "Allow Self-Registration" and save.<br>2. Open the registration page. | You see "Registration is currently closed". There is no form to send. Turn the setting on again afterwards. |
| REG-10 | P2 | new user | 1. Ask the organizer to turn off "Require Admin Approval" and save.<br>2. Enter an event you are not in yet. | You see "Your entry is confirmed." The dashboard shows the entry as Approved. Turn the setting on again afterwards. |
| REG-11 | P3 | new user | 1. Tick an event and type a partner's name.<br>2. Refresh the page before you send it.<br>3. Ask the organizer to look for your entry. | No half-finished entry was made. You can fill in the form again. |

## Adding players and entries by hand
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| REG-12 | P1 | organizer | 1. Open Registrations.<br>2. In the page's extra menu, choose "Add Player".<br>3. Enter a made-up first name, last name and example.com email.<br>4. Click "Confirm". | You see "Player added successfully". The player can now be picked in "Add Registration". |
| REG-13 | P1 | organizer | 1. Click "Add Registration".<br>2. Pick Men's Singles and the player from REG-12.<br>3. Click "Confirm". | You see "Registration added". The new entry is Approved, and the Approved count goes up by 1. |
| REG-14 | P1 | organizer | 1. Add a second player.<br>2. Click "Add Registration" and pick Men's Doubles, a player and a partner.<br>3. Click "Confirm". | One entry is added and shows both names. The first player is not offered in the Partner list. |
| REG-15 | P2 | organizer | 1. Click "Add Registration".<br>2. Pick Men's Doubles and a player, but no partner.<br>3. Click "Confirm". | You see "Please select a partner for doubles registration". Nothing is added. |
| REG-16 | P2 | organizer | 1. Click "Add Registration".<br>2. Pick nothing.<br>3. Click "Confirm". | You see "Please select category and player". The window stays open. |
| REG-17 | P1 | organizer | 1. Add the player from REG-13 to Men's Singles a second time. | You see "A player in this entry is already entered in this category." No second entry appears. |
| REG-18 | P2 | organizer | 1. Open "Add Player" and fill in all fields.<br>2. Click "Cancel".<br>3. Look for that name in the Player list of "Add Registration". | The player was not added. |

## Import from a file
Save the samples as plain text files that end in `.csv`, or paste them on the "Paste Data" tab. All names and emails are made up. Do not put a comma inside a value.

Valid sample, 4 rows:

```csv
First Name,Last Name,Email,Phone,Skill Level (1-10),Category,Partner First Name,Partner Last Name,Partner Email,Partner Phone,Partner Skill Level (1-10)
Omar,Testwell,omar.testwell@example.com,555-0101,7,Men's Singles,,,,,
Felix,Samplton,felix.samplton@example.com,555-0102,5,Men's Singles,,,,,
Hugo,Mockford,hugo.mockford@example.com,555-0103,,Men's Singles,,,,,
Ivan,Trialson,ivan.trialson@example.com,555-0104,6,Men's Doubles,Theo,Draftley,theo.draftley@example.com,555-0105,6
```

Invalid sample, 5 wrong rows and 1 good row:

```csv
First Name,Last Name,Email,Phone,Skill Level (1-10),Category,Partner First Name,Partner Last Name,Partner Email,Partner Phone,Partner Skill Level (1-10)
Amos,Wrongskill,amos.wrongskill@example.com,555-0201,11,Men's Singles,,,,,
Basil,,basil@example.com,555-0202,5,Men's Singles,,,,,
Cyrus,Noemail,,555-0203,5,Men's Singles,,,,,
Dario,Noevent,dario.noevent@example.com,555-0204,5,Moon Singles,,,,,
Edgar,Nopartner,edgar.nopartner@example.com,555-0205,5,Men's Doubles,,,,,
Frank,Goodrow,frank.goodrow@example.com,555-0206,5,Men's Singles,,,,,
```

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| REG-19 | P1 | organizer | 1. Open Registrations and choose "Import File" in the extra menu.<br>2. On "Upload File", choose the valid sample. | The preview says "Preview (4 rows)" and shows no issues. Hugo has skill 5, because an empty skill becomes 5. |
| REG-20 | P1 | organizer | 1. After REG-19, click "Import 4 Rows". | You see "Imported 4 rows, created 4 registrations". All 4 entries are Approved. Ivan and Theo are one doubles entry. |
| REG-21 | P1 | organizer | 1. Import the valid sample a second time. | You see "No rows were imported. 4 failed, see the reasons in the list." The window stays open and gives a reason for each row. No player or entry appears twice. |
| REG-22 | P1 | organizer | 1. Open "Import File" and the "Paste Data" tab.<br>2. Paste the invalid sample.<br>3. Click "Preview Rows". | You see "Issues found (5)" for rows 2 to 6. Each line says what is wrong. The preview shows only Frank Goodrow. |
| REG-23 | P2 | organizer | 1. After REG-22, click "Import 1 Rows". | You see "Imported 1 row, created 1 registration". Only Frank Goodrow is added. None of the 5 wrong rows is added. |
| REG-24 | P2 | organizer | 1. Open the "Paste Data" tab.<br>2. Leave the box empty.<br>3. Click "Preview Rows". | You see "Paste data first". |
| REG-25 | P2 | organizer | 1. Paste one new, valid row and click "Preview Rows".<br>2. Click "Start Over".<br>3. Click "Cancel". | "Start Over" brings back the first step. Nothing was added. |
| REG-26 | P3 | organizer | 1. On "Upload File", click "Download Template".<br>2. Open the file. | The first line has the same 11 column names, in the same order, as the samples above. |

## Approve, reject, withdraw and reinstate
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| REG-27 | P1 | organizer | 1. Find a Pending entry.<br>2. Choose "Approve". | You see "Registration approved". Pending goes down by 1 and Approved goes up by 1. |
| REG-28 | P1 | organizer | 1. Find another Pending entry.<br>2. Choose "Reject". | You see "Registration rejected". The entry is Rejected and no longer counts in "Bracket ready". |
| REG-29 | P1 | organizer | 1. Find an Approved entry.<br>2. Choose "Withdraw". | You see "Registration withdrawn". The entry is still listed as Withdrawn, and "Bracket ready" goes down by 1. |
| REG-30 | P1 | organizer | 1. Find the Withdrawn entry.<br>2. Choose "Reinstate", which means put the entry back. | You see "Registration reinstated". The entry is Approved again. |
| REG-31 | P2 | organizer | 1. Tick 3 Pending entries.<br>2. Click "Approve All". | You see "3 registrations approved". Only the 3 ticked entries change. |
| REG-32 | P2 | new user | 1. Ask the organizer to reject your entry.<br>2. Refresh your dashboard.<br>3. Enter the same event again. | The dashboard shows Rejected. The new entry is accepted. |
| REG-53 | P1 | organizer | 1. Find a Rejected entry.<br>2. Choose the action that reinstates it. | The entry is active again and is not Rejected. If the app refuses, it says why. |

## Change an entry
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| REG-33 | P2 | organizer | 1. Open the three-dot menu of a singles entry.<br>2. Choose "Edit name".<br>3. Change the last name and click "Save". | You see "Player name updated". The new name shows in the list, also after a refresh. |
| REG-34 | P2 | organizer | 1. Open the three-dot menu of a singles entry.<br>2. Choose "Reassign player", which means give the entry to another player.<br>3. Pick a player who is not in this event and click "Save". | You see "Player reassigned". The entry shows the new player. |
| REG-54 | P1 | organizer | 1. Finish a match, then open the three-dot menu of one of its entries.<br>2. Choose "Reassign player" and pick a player who is not in this event.<br>3. Read the warning and press Cancel.<br>4. Do it again and press "Move results and swap". | The warning says how many results will move, and from whom to whom. After Cancel nothing has changed. After step 4 the entry and its result show the new player. |
| REG-35 | P3 | organizer | 1. Open "Edit name" for an entry.<br>2. Change the name and click "Cancel". | The old name stays. |
| REG-36 | P2 | organizer | 1. Open the details of an entry.<br>2. Click the "unpaid" label next to Payment.<br>3. Click it again. | You see "Marked as paid", then "Marked as unpaid". The label changes each time. |

## Search, filters and counts
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| REG-37 | P2 | organizer | 1. Type part of a player's name in Search.<br>2. Type letters that match nobody.<br>3. Clear the search. | First you see only matching entries, then none, then all entries again. |
| REG-38 | P2 | organizer | 1. Click each count: Pending, Approved, Withdrawn and Rejected. | The list shows only entries with that status. The number of rows equals the count. |
| REG-39 | P2 | organizer | 1. Choose Men's Singles in the category filter.<br>2. Refresh the page.<br>3. Click "Show All". | The filter stays after the refresh. A summary shows the players in the bracket and any byes. "Show All" brings every event back. |

## Participants page
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| REG-40 | P2 | organizer | 1. On Registrations, click "Participants". | You see players with an Approved or Checked in entry. Players with only pending, rejected or withdrawn entries are not listed. |
| REG-41 | P2 | organizer | 1. Click the pencil of a player.<br>2. Change the phone number and click "Save Changes".<br>3. Refresh and open the player's row. | You see "Player updated successfully". The new phone number is still there. |

## Club players and profiles
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| REG-43 | P1 | organizer | 1. Open Players in the main menu.<br>2. Search for a player from the import. | The player is found once, with entries, status and record. |
| REG-44 | P2 | organizer | 1. In Players, open someone who played in a finished tournament.<br>2. Compare wins, losses and "Match History" with that tournament's results. | The numbers and scores match. |
| REG-45 | P3 | organizer | 1. In Players, open someone who has never played a match. | You see "No stats yet. Stats are computed after tournament completion." and "No completed matches found." |

## Duplicate players
Merging joins two records of the same person into one. A club can only ask for it. CourtMastr reviews the request. Use only players you made up.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| REG-46 | P2 | organizer | 1. Make two players with the same full name and different example.com emails. If the app shows possible matches, choose to create a new player.<br>2. Open Players.<br>3. Click "Possible duplicates". | The merge page opens. In Players, the two records show extra text so you can tell them apart. |
| REG-47 | P2 | organizer | 1. Click "Merge players".<br>2. Pick the duplicate under "Player One" and the record to keep under "Player Two".<br>3. Click "Confirm Merge".<br>4. In the question, click "Merge Players". | You see "Merge requested. A platform admin will review it." Both players are still in the list. |
| REG-48 | P2 | organizer | 1. Pick two players on the merge page.<br>2. Click "Confirm Merge".<br>3. In the question, click "Cancel". | No request is sent. Both players stay the same. |
| REG-49 | P3 | organizer | 1. Repeat REG-47 with the same duplicate player. | The second request is refused, because the player already has an open merge request. |

## Who can open these pages
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| REG-50 | P1 | outsider | 1. Copy the address of the Lakeside tournament's Registrations page.<br>2. Open it as this login. | You see "That page is for tournament staff." You do not see the entries, emails or phone numbers. |
| REG-51 | P1 | riverside-organizer | 1. Open the same Lakeside address. | You see "That page is for tournament staff." You cannot see or change Lakeside's entries. |
| REG-52 | P1 | lakeside-checkin | 1. Open the Registrations address of Lakeside Autumn Classic 2026. | You see "That page is for tournament organizers. Here is what your role can do." The Check-in page opens instead. |
