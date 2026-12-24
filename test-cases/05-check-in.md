# Check-in
This area covers marking players as present at the venue: at the front desk, by a volunteer with a PIN, on a shared kiosk, and by the players themselves. Use `organizer` and `lakeside-checkin`, the check-in PIN of your own tournament, and a new user as the player. The new user must not be a member of any club.

**Before you start**

- As `organizer`, create a tournament named `QA-<date>-<initials>-checkin` with Men's Singles and Men's Doubles.
- Add at least 12 approved players. Put one player in both events. Do not make the draw yet, because you can only open or close check-in before the draw.
- In its settings, on the Access tab, turn on "Enable Check-in access" and make a check-in PIN. Use this PIN in the cases below. Never change a PIN in a shared live tournament.
- For PIN cases, use a private browser window where nobody is signed in. For cases with two people, use two testers or two browsers.
- The front desk is the "Check-in" item in the tournament menu. The self check-in page is the tournament's address with `/self-checkin` at the end.

**Words used here**

- Check in: mark a player as present today. One check-in covers all the player's events that day.
- Bib: the number a player wears. The app gives the next free number at the first check-in at a staff desk.
- Rapid: check in one person at a time. Bulk: check in many at once.
- Kiosk: a shared tablet where players check themselves in.

## Front desk: Rapid
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CHK-01 | P1 | organizer | 1. Open Check-in.<br>2. Type 2 or more letters of a singles player's name.<br>3. Click "Check In" on that player's row. | You see the player's name with "checked in" and a bib number. The count goes up by 1. The player is first in "Recent Check-ins". |
| CHK-02 | P1 | organizer | 1. Check in the player who is in both singles and doubles.<br>2. Open Registrations and look at both events. | The player is counted once at the desk. The singles entry is Checked in. The doubles entry stays Approved until the partner is checked in too. |
| CHK-03 | P1 | organizer | 1. Check in one player.<br>2. Click "Undo last check-in". | You see "Last check-in undone: the player is absent in all their events today". The count goes down by 1. |
| CHK-04 | P2 | organizer | 1. After CHK-03, type that player's bib number in the box.<br>2. Click the large "Check In" button. | The same player is checked in and keeps the same bib number. |
| CHK-05 | P2 | organizer | 1. Type a bib number that nobody has.<br>2. Click the large "Check In" button. | You see "Check-in failed" and "No matching participant for scanned code". The count stays the same. |
| CHK-06 | P2 | organizer | 1. Type a name that is not in the tournament. | You see "No player matches" with the text you typed. |
| CHK-07 | P1 | organizer | 1. Search for a player who is already checked in. | The row says the player is checked in and has no "Check In" button. |
| CHK-08 | P2 | organizer | 1. Type part of a name.<br>2. Use the down arrow key to choose a row and press Enter.<br>3. Type another name and press Escape. | Enter checks in the chosen player. Escape clears the box and checks in nobody. |
| CHK-09 | P2 | organizer | 1. Click "Bib start" and enter 500.<br>2. Check in a player who has no bib yet.<br>3. Check in one more. | The bibs are the next free numbers from 500 up. No two players have the same bib. |
| CHK-10 | P2 | organizer | 1. Check in two players.<br>2. Refresh the page. | The count is the same. Both players are still in "Recent Check-ins". |

## Doubles partners
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CHK-11 | P1 | organizer, then check-in PIN | 1. Check in one player of a doubles pair.<br>2. Read the message, then click "Dismiss". | The message says that the partner is not here yet. The partner stays absent, and the pair shows "1 of 2 here". |
| CHK-12 | P1 | organizer, then check-in PIN | 1. Check in one player of another pair.<br>2. Click "Check in partner too". | Both players are checked in. The count goes up by 2 in total. |

## Front desk: Bulk
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CHK-13 | P1 | organizer | 1. Click "Bulk".<br>2. Tick 3 players.<br>3. Click "Check In Selected (3)". | You see "3 participants checked in". Only those 3 change. Each has a bib. |
| CHK-14 | P1 | organizer | 1. Check in 2 players with Bulk.<br>2. Click "Undo Bulk" within 10 seconds. | You see "2 check-ins undone". Both players are Approved again and can be ticked. |
| CHK-15 | P3 | organizer | 1. Open Bulk with nobody ticked.<br>2. Look at a player who is already checked in. | "Check In Selected (0)" cannot be clicked. The checked-in player has no tick box. |

## Check-in from Registrations
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CHK-16 | P2 | organizer | 1. Open Registrations and its "Check-In" tab.<br>2. Check in one singles entry.<br>3. Open the front desk. | The same player is checked in at the front desk too. |
| CHK-17 | P2 | organizer | 1. Try to check in an entry that is Pending, and one that is Withdrawn. | Neither has a "Check In" button in Registrations. Neither is found at the front desk, unless the player has another approved entry. |
| CHK-18 | P1 | organizer | 1. Do this after the draw is made, in a tournament that has started.<br>2. Put a match with a checked-in player on a court.<br>3. In Registrations, choose "Undo Check-In" for that player. | The undo is refused with a message. The player stays checked in and the match is not changed. |

## History and a new day
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CHK-19 | P2 | organizer | 1. Check in 2 singles players.<br>2. Open the "History" tab.<br>3. Look at the "Next day" button. | Both players are listed with event and time, and are marked "Staff". The "Next day" button cannot be clicked today. |
| CHK-20 | P2 | organizer | 1. Open "History" one day after you checked players in. The day follows the club's time zone.<br>2. Click "Previous day". | You see the players who were checked in on that day. |
| CHK-21 | P1 | organizer | 1. Open the front desk one day after you checked players in. The day follows the club's time zone. | Players must check in again: the count starts at 0. Bib numbers stay the same. |

## Volunteer with a PIN
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CHK-22 | P1 | organizer | 1. Open the tournament settings, then the Access tab.<br>2. On the Check-in card, click "Generate PIN".<br>3. Copy the PIN and the link.<br>4. Refresh the page. | You see "New Check-in PIN generated. It is shown only once." After the refresh the PIN is no longer shown. |
| CHK-23 | P1 | check-in PIN | 1. Signed out, open the link from CHK-22.<br>2. Enter the PIN.<br>3. Click "Enter Volunteer Mode". | The check-in desk opens without an account. The page shows the tournament's name and "Volunteer mode". |
| CHK-24 | P1 | check-in PIN | 1. Search for a player and click "Check In".<br>2. Click "Undo" in "Recent Check-ins". | The count goes up by 1, then down by 1. The player can be checked in again. |
| CHK-41 | P1 | check-in PIN | 1. Search for the surname of a player in a doubles pair.<br>2. Click "Check In" for that player only.<br>3. Click "Check in partner too".<br>4. In "Recent Check-ins" click "Undo" for one of the two. | Each player of the pair has their own row. After step 2 you see "1 of 2 here" and a message that the partner is not here yet. After step 4 only that player is taken back. The partner stays checked in. |
| CHK-40 | P2 | check-in PIN | 1. Sign in with a check-in PIN.<br>2. Look for a History tab. | There is no History tab for a PIN. Check-in and undo still work. |
| CHK-25 | P1 | check-in PIN | 1. On the PIN page, enter a wrong 6-digit PIN. | You see "The tournament, role or PIN is not valid." You stay on the PIN page. |
| CHK-26 | P3 | check-in PIN | 1. Enter only 4 digits.<br>2. Click "Enter Volunteer Mode". | You see "PIN must be 6 to 8 digits". |
| CHK-27 | P2 | check-in PIN | 1. Do this case last, because it can block PIN sign-in from your office for up to 15 minutes.<br>2. Enter a wrong 6-digit PIN 5 times, one after the other.<br>3. Enter the right PIN. | You see "Too many failed PIN attempts. Try again later or ask an organizer." The right PIN works again after at most 15 minutes. |
| CHK-28 | P2 | check-in PIN | 1. At the desk, click "Exit volunteer mode".<br>2. Press the browser's Back button. | You are back at the PIN page. You must enter the PIN again to use the desk. |
| CHK-29 | P1 | check-in PIN | 1. Ask the organizer to generate a new check-in PIN.<br>2. On the PIN page, enter the old PIN.<br>3. Enter the new PIN. | The old PIN is refused. The new PIN opens the desk. |

## Kiosk
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CHK-30 | P1 | check-in PIN | 1. As organizer, open Categories and choose "Open Check-in" in the menu of Men's Singles.<br>2. In a new private window, open the self check-in page.<br>3. Enter the PIN under "Front-desk PIN" and click "Unlock Kiosk".<br>4. Type a singles player's name, choose it and click "Check In Me". | You see that the player is checked in. After about 2 seconds the page clears itself for the next player. |
| CHK-31 | P2 | check-in PIN | 1. As organizer, choose "Open Check-in" for Men's Doubles.<br>2. At the kiosk, choose a doubles pair.<br>3. Click "Check In Me + Partner". | You see that the player and partner are checked in. Both count at the front desk. |
| CHK-32 | P2 | check-in PIN | 1. As organizer, choose "Close Check-in" for Men's Singles.<br>2. At the kiosk, search for a player who is only in Men's Singles. | You see "No matching participants found." Choose "Open Check-in" again afterwards. |

## Players check themselves in
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CHK-33 | P1 | new user | 1. Make sure you have an approved singles entry and check-in is open for it.<br>2. Open the self check-in page.<br>3. Click "Check in". | You see "You are checked in." and the time. You also count as checked in at the front desk. |
| CHK-34 | P1 | new user | 1. Ask the organizer to choose "Close Check-in" for your event.<br>2. Open the self check-in page before you are checked in. | You see "Check-in is not open yet." There is no "Check in" button. |
| CHK-35 | P2 | new user | 1. Ask the organizer to turn off "Players can check themselves in" on the Registration tab of the settings, and save.<br>2. Open the self check-in page before you are checked in. | You see "Self check-in is off for this tournament. See the front desk." |
| CHK-36 | P2 | outsider | 1. Open the self check-in page of a tournament you have not entered. | You see "No entry found". You cannot search for or check in other players. |

## Two people at once, and permissions
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| CHK-37 | P1 | organizer | 1. Two testers open the front desk in two browsers.<br>2. Both search for the same player.<br>3. Both click "Check In" at the same moment.<br>4. Both refresh. | The player is counted once and has one bib number. Both testers see the same count. |
| CHK-38 | P1 | lakeside-checkin | 1. Sign in.<br>2. Open Check-in for Lakeside Autumn Classic 2026. Do not check anyone in.<br>3. Type the address of that tournament's settings. | The Check-in page opens. The settings do not open, and a message says the page is for tournament organizers. |
| CHK-39 | P1 | lakeside-scorer | 1. Type the Check-in address of Lakeside Autumn Classic 2026. | The Check-in page does not open. You are sent to the match list. |
