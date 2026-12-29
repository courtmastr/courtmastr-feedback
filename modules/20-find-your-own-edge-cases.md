# How to find your own edge cases

The test cases do not cover everything. In every module, ask these eight questions:

| Ask | Example |
|---|---|
| **None, one, many?** | A category with 0, 1, 2, 3 or 33 entries |
| **Exactly at the limit?** | The last minute before entries close |
| **Two people at once?** | Two organizers send two matches to the same court |
| **Twice?** | Double-click Save. Press Back, then Save again |
| **Wrong order?** | Withdraw a player after the draw is made |
| **Go back?** | Undo a check-in after the match started |
| **Interrupted?** | Lose the internet or refresh in the middle of a step |
| **Same person in two places?** | One player in two categories at the same time |

After every change, look at the **other** screens too: Match Control, Brackets, Leaderboard and the public page must agree.

When you find a good new case, test it and add it as a new row in your results sheet.

---

← [League](19-league.md) · [All modules](README.md) · [Phone app](21-phone-app.md) →
