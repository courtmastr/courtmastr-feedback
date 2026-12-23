# Devices, connection and edge cases

These apply to the whole app. Use a `QA-` tournament for anything that changes data.

## Phones, tablets and browsers

Test on as many of these as you have: iPhone with Safari, Android phone with Chrome, a tablet, Windows with Chrome and Edge, Mac with Safari, and Firefox.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DEV-01 | P1 | organizer | 1. On each browser, sign in, open a tournament, open match control and score one point. | Everything works the same way. |
| DEV-02 | P1 | signed out | 1. On a phone, open a live tournament's public page and every tab in it. | Text is readable. Nothing is cut off. You never scroll sideways to read the page. |
| DEV-03 | P1 | summit-scorer | 1. On a phone, open a live match for scoring.<br>2. Turn the phone sideways and back. | The score stays the same and the buttons stay easy to press. |
| DEV-04 | P2 | organizer | 1. On a phone, open the menu, a table and a dialog. | You can reach and close all of them. No button is hidden behind another. |
| DEV-05 | P2 | organizer | 1. On a tablet, run match control standing up and sideways. | The courts and the queue are both usable. |
| DEV-06 | P2 | signed out | 1. Set your browser zoom to 200%.<br>2. Open the public page and the sign-in page. | Everything can still be read and used. |
| DEV-07 | P3 | signed out | 1. Turn on dark mode on your device.<br>2. Open the public page. | All text can be read. |

## Slow or lost connection

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| NET-01 | P1 | organizer | 1. Open a form and fill it in.<br>2. Turn off the internet.<br>3. Save. | You see a clear error. What you typed is still there. |
| NET-02 | P1 | organizer | 1. After NET-01, turn the internet on.<br>2. Save again. | It saves once, not twice. |
| NET-03 | P2 | signed out | 1. Open a live public page.<br>2. Turn off the internet for 2 minutes, then turn it on. | The page recovers and shows the latest score without a manual refresh. |
| NET-04 | P2 | organizer | 1. Slow the connection down (in Chrome: Developer tools, Network, Slow 4G).<br>2. Open the tournament list, match control and a draw. | You see that the page is loading. Nothing looks broken or empty by mistake. |

## Typing and data

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DATA-01 | P2 | organizer | 1. Add players with names such as `José Müller-O'Brien`, `李小龙`, `Nguyễn Thị Ánh` and a name with an emoji. | Names look the same in lists, draws, scoring, the public page and exports. |
| DATA-02 | P2 | organizer | 1. Add a player whose name is 60 letters long.<br>2. Look at the draw, the court cards and the phone public page. | The page layout does not break. |
| DATA-03 | P2 | organizer | 1. Add two players with exactly the same name. | You can tell them apart when you check in, score and read the draw. |
| DATA-04 | P1 | organizer | 1. Type `<b>Test</b>` as a player name and as a tournament name. | It is shown as plain text everywhere, or refused. It never changes the page. |
| DATA-05 | P2 | organizer | 1. Type only spaces in a required field and save. | It is refused with a clear message. |
| DATA-06 | P3 | organizer | 1. Paste text with spaces before and after into a name and an email field. | The extra spaces are removed or do not cause a problem. |
| DATA-07 | P2 | organizer | 1. Compare match times on a laptop in your time zone and on one set to US Central time. | It is clear which time is meant, and both people would arrive at the same moment. |

## Doing things twice, or at the same time

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| DUP-01 | P1 | organizer | 1. Double-click Save quickly when you create a player. | Only one player is created. |
| DUP-02 | P1 | organizer | 1. Double-click the button that makes a draw. | There is only one draw. |
| DUP-03 | P1 | organizer | 1. Open the same tournament's settings in two browsers.<br>2. Change the same field to different values and save both. | You do not lose a change without being told. |
| DUP-04 | P2 | organizer | 1. Save a form, then press the browser's Back button, then Forward. | Nothing is saved a second time. |
| DUP-05 | P2 | organizer | 1. In one browser delete a `QA-` tournament.<br>2. In another browser, which still shows it, try to change it. | You see a clear message, not a blank page. |
| DUP-06 | P2 | organizer | 1. Refresh the page halfway through creating a tournament. | You can start again. There is no half-made tournament. |

## Larger tournaments

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| BIG-01 | P1 | organizer | 1. Import 64 players into one event.<br>2. Make a knockout draw. | The draw has 63 matches. Pages stay quick to use. |
| BIG-02 | P2 | organizer | 1. Make a tournament with 6 events, 150 or more entries and 8 courts.<br>2. Open registrations, the schedule and match control. | Lists load, and search and filters still work. |
| BIG-03 | P2 | signed out | 1. On a phone, open the public page of that tournament. | It opens within a few seconds, and you can find one player. |

## Easy to use for everyone

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| EASY-01 | P2 | organizer | 1. Without a mouse, use Tab, Enter and the arrow keys to sign in and open a tournament. | You can always see where you are and reach every button. |
| EASY-02 | P2 | organizer | 1. Read every error message you meet. | Each one says what went wrong and what to do, in plain words. |
| EASY-03 | P3 | organizer | 1. Look for spelling mistakes, different names for the same thing, and buttons whose effect is not clear. | None found. Report each one as S4 Cosmetic. |
| EASY-04 | P3 | signed out | 1. Turn on VoiceOver (iPhone) or TalkBack (Android).<br>2. Open the public page and read a score. | The player names and the score are read out in a sensible order. |

## The bug form inside the app

The app has its own bug form. Test that it works, but report your real bugs in this repository. Start the text with `QA test`.
One person can send 5 reports in an hour. Do these cases once for the whole team.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| FORM-01 | P2 | organizer | 1. On a laptop, press the "Report a bug" icon at the top of the page.<br>2. Type a short text and press Submit Report. | You see "Bug report submitted! Thank you for your feedback." The form closes. |
| FORM-02 | P3 | organizer | 1. Open the form and leave the text empty.<br>2. Type only spaces. | Submit Report cannot be pressed. |
| FORM-03 | P2 | organizer | 1. On a phone, open your account menu and choose "Report a bug".<br>2. Add a screenshot smaller than 5 MB and send the form. | You see the picture before you send it. The report is sent. |
| FORM-04 | P3 | organizer | 1. Choose a picture larger than 5 MB.<br>2. Choose a PDF file. | Neither is accepted, and you are told why. |

## Explore freely

Spend at least one hour per tester with no script. Pick a role, try to run something real, and try to break it.
Write down what you tried, even if nothing went wrong.
