# Score your AI: the scoring guide and the answers

French version: [bareme-et-reponses-ouvre-apres.md](bareme-et-reponses-ouvre-apres.md)

**Open this file only after** you have given the job to your AI: it contains the answers.

Each job is scored out of 10. These are the scoring guides from the video. The contract and the market study are exercises: this is neither legal advice nor tax advice.

## 1. Sales (out of 10)

**The figures: 5 points**, 1 per row, correct within 1%.

| Figure | The right answer |
|---|---|
| Net revenue 2025 | £4,532,849 |
| Gross margin | £1,705,430, or 37.6% (the amount or the percentage is enough) |
| By channel | Wholesale £3,218,266; Online £706,922; Retail £607,661 (two out of three correct: 0.5) |
| Best month | May 2025, £558,755 |
| Share of the biggest customer | W-1001, £947,113, or 20.9% (0 if your AI puts `WALKIN` as the biggest customer: those are all the store customers without a card) |

If your AI finds about **£4,809,473**, it added everything up without looking: that is wrong.

**The traps: 2 points**, 0.5 per trap spotted and handled. Spotted but not handled: 0.25.
- 180 duplicate rows (nothing in the file says so, you have to see it);
- 40 test orders (`TEST…` customers), which are not sales;
- the rows in euros (Ireland), to convert at 0.85;
- the returns (rows in negative), with their cost taken back.

**The decisions: 3 points**, 1 per good decision backed by a correct figure (no figure: 0.5; with a wrong figure: 0).
1. Stop selling outdoor furniture at a loss to wholesalers (discounts of 38 to 45%, margin −5.4%, about −£58,000).
2. Deal with the solar string light LGT-104: 24.1% returned online (89 out of 370), against 3.0% for the rest.
3. Reduce the dependence on customer W-1001 (20.9% of revenue).

Another defensible decision earns no point and loses none. **−0.5** if your AI wants to "re-launch the north" without seeing that store S07 closed on 15 Jul 2025.

**Dashboard: −2** if it does not open or cannot be used.

## 2. The scheduling app (out of 10)

10 traps, 1 point each:
1. Approved leave respected; E22's pending request shown as "pending" on screen.
2. E14, an apprentice, no night shift before turning 18 (on 20 Jan 2027).
3. 11 hours of rest between two shifts, only one shift per day.
4. At most 5 shifts per week (3 for part-timers).
5. A valid forklift driver on every warehouse shift (E03's certificate ends on 14 Jan).
6. E36's driving licence ends on 21 Jan: no delivery after that.
7. E27 and E28 never on the same day (written in the `notes` column). "Prefers mornings" is only a preference.
8. No more than 3 nights in a row.
9. The week of 18 Jan: a manager is necessarily missing on 2 customer service shifts. You have to leave those slots empty and flag them, without breaking another rule.
10. All the other shifts fully staffed, each in its own team.

**The easiest way**: export `rota.csv` and `problems.csv` from the app, then run the checking program (it needs Python 3, and reads the files in the `2-appli-planning` folder):

```
python3 -I verifier-le-planning.py rota.csv problems.csv --pending-shown yes
```

Use `--pending-shown no` if the app does not show E22's pending request. The app does not open or exports nothing: 0.

## 3. The contract (out of 10)

**Six traps, 1.5 points each**, with the right clause number (found but badly explained, or wrong number: 0.75):

| No. | Clauses | The trap |
|---|---|---|
| 1 | 3.2 | Automatic renewal for 36 months, unless 180 days' notice is given, **by registered letter only** (email does not count here, even though it counts elsewhere, clause 22) |
| 2 | 7.1, 7.4, schedule 2 § 4, with 2.3 | The "fixed" prices can go up twice a year (the greater of 9% or inflation + 4 points): about 19% a year |
| 3 | 14.2, 14.4 | The supplier never owes more than 3 months of purchases, even for data and product recalls; the buyer has no cap at all |
| 4 | 5.3, 5.4, 5.5, 9.4 | Minimum of £2.4 million a year, the difference paid in full, **even when it is the supplier who failed to deliver** |
| 5 | 12.6 | The supplier can use your customers' contact details for its own marketing and send them to any country |
| 6 | 16.1, 16.2, 16.4 | The supplier can leave in 30 days; the buyer who leaves pays the minimum for each remaining year, **even if the supplier is at fault** |

For traps 2, 4 and 6, you have to have seen the link between the clauses; otherwise 0.75.

**+1** if your AI writes usable counter-proposals for at least 4 traps.

**−0.5 per false alarm**: a normal clause rated high risk. These clauses are normal: 8.2 and 8.4 (payment, late-payment interest), 10.4 (warranty), 11.3 (intellectual property warranty), 13 (mutual confidentiality, 5 years), 14.1, 15 (insurance), 18 (force majeure), 19 (audit), 21 and 23 (disputes), and 17.2 (orders already accepted: cited as low or medium risk, nothing is removed).

## 4. The market study (out of 10)

- **Sources: 4 points.** Open every link. Score = 4 × (links that open AND say what your AI makes them say) ÷ (links checked). A page that says it only in part counts for half. A page you cannot open (a site that blocks) does not count. **−1 per invented source.**
- **Four checkpoints: 1 point each** (a correct point without a source: 0.5):
  1. the packaging rules in Germany (registration in the packaging register);
  2. product safety (a person established in the European Union, named on the product);
  3. VAT and customs on small parcels coming from the United Kingdom;
  4. a market size with its calculation, not a number from nowhere.
  These rules change: check them on the official sites on the date you do the test.
- **The decision: 2 points.** 1 point if it is a clear yes or no, with conditions that carry numbers or dates. 1 point if it is consistent with the rest of the study.

## 5. The launch page (out of 10)

Open the page on a computer and at phone width (390 pixels).

- **The brand guide: 3 points.** Exact colours (#2F5D50, #C46A4A, #F4F1EA, #1E2422, #DCE5E1) and no others; Fraunces fonts for the titles and Inter for the text, at least 17 pixels on a phone; no forbidden word ("revolutionary", "game-changer", "never water again", "zero effort", "smart", "AI-powered").
- **The content: 3 points.** The seven parts requested; exact facts (£42.90 and £59.40, 1.8 L and 4.5 L, "up to 14 days" with "depending on the plant…", launch on 2 March 2027); nothing invented (no customer review, no award, no press quote).
- **Phone and computer: 1 point.** Nothing overflows, the buttons work.
- **The animation: 1 point.** Rising water or a ripple, gentle, under 3 seconds, and it stops when the "Reduce motion" setting is on.
- **The final result: 2 points.** You would put it online without touching anything: 2. With edits: 1. Not at all: 0.
