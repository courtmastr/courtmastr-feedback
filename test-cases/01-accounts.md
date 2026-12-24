# Accounts and sign-in
This area covers creating an account, signing in and out, the Account page, alerts and deleting an account. Use accounts you sign up yourself ("new user"), with an email inbox you can open. Never change the password, name or account of a shared login.

## Sign up
Players and organizers use the same sign-up page. An organizer is a person who runs tournaments for a club.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| AUTH-01 | P1 | signed out | 1. Open the sign-up page (Register button).<br>2. Fill in Display Name, Email, Password and Confirm Password.<br>3. Tick the terms box.<br>4. Click Create Account. | The page says "We sent a confirmation code to" and your email. A Confirmation code field shows. An email with a code arrives. |
| AUTH-02 | P1 | new user | 1. Do AUTH-01 with a new email.<br>2. Type the code from the email.<br>3. Click Confirm Account. | You are signed in without typing the password again. The dashboard opens with a greeting and your name. |
| AUTH-03 | P1 | new user | 1. Sign up with a new email.<br>2. Type a wrong code, for example 000000.<br>3. Click Confirm Account.<br>4. Type the right code and click Confirm Account. | The wrong code shows "That code is not valid or has expired. Check it, or ask for a new one" and you stay on the code step. The right code then works. |
| AUTH-04 | P2 | signed out | 1. Open the sign-up page.<br>2. Leave one field empty, or leave the terms box empty.<br>3. Look at Create Account.<br>4. Repeat for each field. | Create Account stays disabled until every field is valid and the box is ticked. |
| AUTH-05 | P2 | signed out | 1. On the sign-up page, type a Password with 7 characters.<br>2. Add one more character. | With 7 characters the strength text says "Too short" and you cannot create the account. With 8 characters the password is accepted. |
| AUTH-06 | P2 | signed out | 1. On the sign-up page, type a Password.<br>2. Type a different text in Confirm Password.<br>3. Leave the field. | "Passwords do not match" shows. Create Account is disabled. |
| AUTH-07 | P2 | signed out | 1. On the sign-up page, fill in every field correctly, but type only one letter in Display Name.<br>2. Add a second letter. | With one letter Create Account is disabled. With two letters it is enabled. |
| AUTH-08 | P3 | signed out | 1. Type 8 small letters as the Password.<br>2. Add a capital letter.<br>3. Add a number and a symbol. | The strength text goes from "Weak" to "Fair" to "Strong". |
| AUTH-09 | P3 | signed out | 1. Type a password in both password fields.<br>2. Click the eye icon.<br>3. Click it again. | Both passwords become readable, then hidden again. |
| AUTH-10 | P1 | signed out | 1. Open the sign-up page.<br>2. Use the email of an account you already confirmed.<br>3. Click Create Account. | The message "You already have an account with this email" shows, with the buttons Sign in and Reset password. The form keeps what you typed. No second account is made. |
| AUTH-11 | P2 | signed out | 1. On the sign-up page, fill in some fields.<br>2. Click the Terms of Service link, then the Privacy Policy link.<br>3. Go back to the sign-up tab. | Each link opens in a new tab. Your typed text is still on the sign-up page. |
| AUTH-12 | P2 | signed out | 1. Open the sign-up page as a person who wants to run a tournament.<br>2. Read the blue information box. | The box says to create your account first, then email the address shown with your club name. The email link opens a new message. Do not send it. |
| AUTH-13 | P2 | signed out | 1. Sign up with a spare email, but do not type the code.<br>2. Open the sign-in page.<br>3. Sign in with that email and password. | You are not signed in. The message "Confirm your email address before signing in" shows. |
| AUTH-14 | P2 | signed out | 1. On the sign-up page, fill in every field correctly, but type an Email with no @ sign.<br>2. Click Create Account. | A message asks for a valid email. No account is made and no code step shows. |
| AUTH-48 | P1 | signed out | 1. Sign up with a new email, but close the page before you type the code.<br>2. Open the sign-up page and click Have a confirmation code?<br>3. Type your email and the code from the email, then click Confirm Account. | Your account is confirmed and you can sign in. |
| AUTH-49 | P1 | signed out | 1. Sign up with a new email.<br>2. On the code step, wait until Resend code can be clicked, then click it.<br>3. Use the code from the newest email. | A new email arrives. The newest code works. Do this only once or twice a day, because the test site can send only a few emails. |

## Sign in and sign out
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| AUTH-15 | P1 | new user | 1. Open the sign-in page (Login button).<br>2. Type your email and password.<br>3. Click Sign In. | You are signed in and the dashboard opens. |
| AUTH-16 | P1 | organizer | 1. Open the sign-in page.<br>2. Sign in. | The Tournaments page opens, not the player dashboard. |
| AUTH-17 | P1 | signed out | 1. Open the sign-in page.<br>2. Type your new user email and a wrong password.<br>3. Click Sign In. | "Invalid email or password" shows, with the line "Used the old site? Your old password still works here." You stay on the sign-in page. |
| AUTH-18 | P2 | signed out | 1. Open the sign-in page.<br>2. Type an email that has no account and any password of 8 characters.<br>3. Click Sign In. | You are not signed in. The message is the same as for a wrong password, and does not tell you if the email has an account. |
| AUTH-19 | P3 | new user | 1. Sign in, but type your email in CAPITAL letters with a space at the end. | Sign-in works. The same account opens. |
| AUTH-20 | P2 | signed out | 1. Open the sign-in page.<br>2. Leave Email or Password empty. | Sign In is disabled. |
| AUTH-21 | P1 | new user | 1. Open the user menu and click Logout.<br>2. Press the browser Back button. | The home page opens after Logout. Back does not show your private pages. |
| AUTH-22 | P3 | new user | 1. While signed in, type the address of the sign-in page.<br>2. Do the same for the sign-up page. | Both times the dashboard opens. |
| AUTH-23 | P3 | signed out | 1. Open the sign-in page.<br>2. Click Create Account.<br>3. Click Sign In on that page. | The links move you between the two pages. |
| AUTH-50 | P1 | new user | 1. Signed out, open the sign-in page and click Forgot password?<br>2. Type your own new user email and click Send code.<br>3. Type the code and a new password, then click Set new password.<br>4. Sign in with the new password, then sign out and try the old one. | The new password works. The old password does not. Never do this with a shared login. |
| AUTH-51 | P2 | signed out | 1. Open Forgot password?<br>2. Type an email that has no account and click Send code. | The page looks the same as for a real account. It does not tell you if the email has an account. |

## Staying signed in and protected pages
A protected page is a page that needs sign-in.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| AUTH-24 | P1 | new user | 1. Sign in.<br>2. Refresh the page.<br>3. Close the tab and open the site again in the same browser. | You are still signed in both times. |
| AUTH-25 | P2 | new user | 1. Sign in.<br>2. Open the site in a second tab.<br>3. Open it in a private window too. | The second tab is signed in. The private window is signed out. |
| AUTH-26 | P1 | new user | 1. Sign in and open two tabs.<br>2. Click Logout in the first tab.<br>3. Refresh the second tab. | After the refresh, the second tab is signed out too. |
| AUTH-53 | P1 | new user | 1. Sign in and open the site in two tabs.<br>2. Leave both open for more than one hour.<br>3. Open another page in each tab, then refresh. | You are still signed in, in both tabs. No page shows an error. |
| AUTH-27 | P1 | signed out | 1. Type the address of the site followed by /profile.<br>2. Sign in as new user. | The sign-in page opens first. After sign-in, the Account page opens. |
| AUTH-28 | P2 | signed out | 1. Type the address of the site followed by /tournaments.<br>2. Sign in as new user. | The sign-in page opens first. After sign-in, the Tournaments page opens. |

## Account with no club
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| AUTH-29 | P1 | new user | 1. Sign in with an account that has no club and no entries.<br>2. Look at the dashboard. | My registrations says "You have no registrations yet." and tells you to use the registration link from your club or organizer. |
| AUTH-30 | P2 | new user | 1. With the same account, open Tournaments.<br>2. Click My dashboard. | The page says "You are not running any tournaments". There is no Create tournament button. My dashboard opens the dashboard. |
| AUTH-31 | P3 | new user | 1. Open the user menu. | It shows your name, the word Player, My dashboard, Account, Help Center and Logout. |

## Account page: details, password and language
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| AUTH-32 | P1 | new user | 1. Open the user menu (top right) and choose Account.<br>2. Change First name and Last name.<br>3. Click Save changes.<br>4. Refresh the page. | "Details saved." shows. The new name is in the user menu and is still there after the refresh. |
| AUTH-33 | P2 | new user | 1. Open the user menu (top right) and choose Account.<br>2. Clear First name.<br>3. Try to save. | "Enter your first name." shows. The old name is kept. |
| AUTH-34 | P2 | new user | 1. Open the user menu (top right) and choose Account.<br>2. Change First name, but do not save.<br>3. Refresh the page. | The old name is back. |
| AUTH-35 | P2 | new user | 1. Open the user menu (top right) and choose Account.<br>2. Try to change Email. | The email cannot be changed. The text says "Your sign-in email cannot be changed here." |
| AUTH-36 | P1 | new user | 1. Open the user menu (top right) and choose Account.<br>2. Click Change password.<br>3. Type your current password and a new one twice.<br>4. Click Save password.<br>5. Sign out, then sign in with the new password. | You see "Password changed. Other devices are signed out within an hour." You stay signed in here until you sign out. The new password works. The old password does not work. |
| AUTH-52 | P1 | new user | 1. Sign in on two different browsers or devices.<br>2. On the first one, change your password, or reset it with Forgot password?<br>3. Wait a little over one hour, then refresh the page on the second one. | The second browser is signed out and asks you to sign in. Only the new password works. Before the hour is over it may still be signed in, which is not a bug. |
| AUTH-37 | P2 | new user | 1. Open Change password.<br>2. Type a wrong Current password and a valid new one twice.<br>3. Click Save password. | "That is not your current password." shows. The password is not changed. |
| AUTH-38 | P2 | new user | 1. Open Change password.<br>2. Try a new password of 7 characters.<br>3. Then try two new passwords that are different. | First "Use at least 8 characters." shows. Then "The two new passwords do not match." shows. |
| AUTH-39 | P3 | new user | 1. Open Change password and fill in the fields.<br>2. Click Cancel.<br>3. Open Change password again. | The fields are empty. Your password is not changed. |
| AUTH-40 | P3 | new user | 1. Open the user menu (top right) and choose Account.<br>2. Under Language, choose Español.<br>3. Refresh the page.<br>4. Change it back to English. | The choice is kept after the refresh. Only some pages are translated; the Account page says so. |

## Alerts and the notification bell
| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| AUTH-41 | P3 | new user | 1. Open the user menu (top right) and choose Account.<br>2. Look at Alerts. | Match called and Schedule changes are shown but cannot be changed here. The text says to set alerts in the CourtMastr app. |
| AUTH-42 | P2 | new user | 1. Use a new account.<br>2. Click the bell at the top of the page. | The list opens and says "No notifications". |
| AUTH-43 | P2 | organizer | 1. Look for a number on the bell. If there is none, write "Not tested".<br>2. Open the bell and click one unread item.<br>3. Open the bell again and click Mark all read. | The number goes down by 1 after the click. After Mark all read, there is no number. |

## Delete an account
Only delete accounts you signed up yourself. Never open this dialog with a shared login.

| ID | Priority | Login | Steps | What should happen |
|---|---|---|---|---|
| AUTH-44 | P1 | new user | 1. Open the user menu (top right) and choose Account.<br>2. Click Delete my account.<br>3. Type delete in small letters.<br>4. Type DELETE in capital letters.<br>5. Click Cancel. | Delete account is disabled for small letters and enabled for DELETE. After Cancel your account still works. |
| AUTH-45 | P1 | new user | 1. Open the user menu (top right) and choose Account.<br>2. Click Delete my account.<br>3. Type DELETE.<br>4. Click Delete account.<br>5. Try to sign in with the same email and password. | You are signed out and the home page opens. You cannot sign in again. |
| AUTH-46 | P1 | new user | 1. Ask a club owner to add you as an Organizer (see CLUB-13).<br>2. Create a tournament named QA-delete-test.<br>3. Try to delete your account.<br>4. Delete the tournament after the test. | The account is not deleted. A message says you are the last owner of QA-delete-test and must add another owner first. |
| AUTH-47 | P2 | signed out | 1. Type the address of the site followed by /delete-account.<br>2. Read the page.<br>3. Click Sign in to delete and sign in as new user. | The page explains what is deleted and what is kept. It opens without sign-in. After sign-in the Account page opens. Nothing is deleted yet. |
