# Phone app

**Why it is there.** Players see when and where they play. Scorers and referees score on their own phone. Organizers keep using the website.

**How to open it.** Install **CourtMastr Staging** from TestFlight (iPhone) or Google Play (Android). The testing guide says how. It only shows the test site.

**The screens**

| Screen | Who sees it | What it is for |
|---|---|---|
| First screen | Signed out | Sign in, create an account, score with a court code, find or watch a tournament |
| **Today** | Players | Your next match, check-in, referee turns, requests to score |
| **Matches** | Players | Upcoming matches and results, **My day**, **Recap** |
| **Score** | Staff, referees and people with a court code | Courts and the score pad |
| **Me** | Everyone signed in | Alerts, player code, **My stats**, sign out, delete account |

**What you can do.** Link your account to your entry with a player code. Check in. Get alerts when your court is ready. See your next match on the lock screen. Score a match, referee after you play, and follow your stats, badges and season place.

**Special things here**

- There are three ways to score: a staff login, a court code (one court only), or being asked to referee.
- Players can score their own match only if the organizer allows it (in a league it is allowed unless turned off). The other side or an organizer then confirms.
- The app is always dark.
- Points scored with no connection are kept on the phone and sent later.

**Must always be true**

- Nobody except an organizer scores a match they play in, unless players are allowed to score their own match.
- No point is lost or counted twice.
- On a shared phone, the next person never sees the last person's matches or alerts.

**Edge cases we worry about**

- The connection drops while the last point is scored.
- The app is closed, or the phone is locked, when your court is called.
- Two phones score the same match.
- Very large text, small phones, tablets, turning the phone.

**Test cases:** [Phone app](../test-cases/13-phone-app.md), APP-01 to APP-46.

---

← [How to find your own edge cases](20-find-your-own-edge-cases.md) · [All modules](README.md)
