# Scoring

**Why it is there.** The scorer adds each point during the match. The other screens use this score.

**How to open it.** This is not in the sidebar. A scorekeeper uses the **Score matches** button. An organizer uses **Score** in Match Control. A volunteer uses the scoring link or the court's QR code, with the court code. The [phone app](21-phone-app.md) also scores.

> **Score Entry** in the sidebar opens the public page. It does not open scoring.

![Scoring screen for a match in play](images/score-pad.jpg)

**What you can do.** Choose who serves first, start the match, tap the side that won the point, undo, swap sides, and confirm each game. A scorekeeper or organizer with an account can also type a final score (**Manual Entry**) or end a match early. A volunteer with a court code cannot do these two things.

**Special things here**

- If the internet stops, points are kept on the device and sent later.
- If two people score the same match, one of them sees a message that the score changed on another device.
- Only an organizer can correct a finished match, and must give a reason.

**Must always be true**

- A normal game ends at 21 points with a lead of 2. At 29–29, the next point wins, so 30–29 is the highest score.
- No point is lost or counted twice.
- A corrected result also corrects the draw, the leaderboard and the public page.

**Edge cases we worry about**

- 20–20, 29–29, and undo right after the winning point.
- Very fast taps, or two fingers.
- The phone goes to sleep or loses the internet in the middle of a game.
- You correct the winner after the next round has started.
- Other formats: one game to 21, or best of 3 to 15.

**Test cases:** [Scoring](../test-cases/08-scoring.md), SCORE-01 to SCORE-73.

---

← [Live View](09-live-view.md) · [All modules](README.md) · [Brackets](11-brackets.md) →
