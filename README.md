# The test files: 3 AIs, 5 real jobs

French version: [LISEZ-MOI.md](LISEZ-MOI.md)

These are the exact files we gave to ChatGPT (GPT-6.2 Astra), Gemini (Gemini 4 Neon) and Claude (Fable 5.2) on 29 Nov 2026, in the video.

Everything is made up: the company Quillmere Home & Garden Ltd, its supplier Torvick, the Ripple brand, the customers, the employees, the addresses. No real data.

## How to redo a job

1. Pick a folder, from `1-ventes` to `5-page-de-lancement`.
2. Open a **new conversation** in your AI.
3. Attach the files in the folder (except `prompt-to-paste.txt`).
4. Paste the text of `prompt-to-paste.txt` **as it is**, in English, without changing anything.
5. If your AI stops before the end, you get **one single follow-up**, word for word: it is in `follow-up-message-allowed-once.txt`.
6. Score the job out of 10 with the `noter-ton-ia/` folder (open it only afterwards, it contains the answers). The English scoring guide is [scoring-guide-and-answers-open-after.md](noter-ton-ia/scoring-guide-and-answers-open-after.md).
7. Tell me in the comments, under the video: your AI, the job, and your score.

## What is in each folder

| Folder | The job | Files to attach |
|---|---|---|
| `1-ventes` | A year of sales to analyze: dashboard, key figures, problems in the file, three decisions | `quillmere-sales-2025.csv` (20,000 rows) and `quillmere-sales-2025-data-dictionary.md` |
| `2-appli-planning` | A scheduling app for 40 employees, in January 2027 | `quillmere-employees.csv`, `quillmere-leave-requests.csv`, `quillmere-rota-rules.md` |
| `3-contrat` | A 34-page supplier contract to review | `quillmere-torvick-master-supply-agreement.pdf` (the `.md` text version is only for when your AI cannot read the PDF) |
| `4-etude-de-marche` | A study on selling a plant pot in Germany, with sources | no file: turn on your AI's web search |
| `5-page-de-lancement` | The launch page for the pot, with an animation | `ripple-brand-guide.md` |

If your AI refuses an `.md` file, rename it to `.txt`: the content is the same.

## Good to know

- **Code made by an AI** (the scheduling app, the launch page): open it in a browser, preferably on a computer or an account that holds nothing important. It is code that nobody has reviewed.
- **The contract and the market study are exercises**, not legal or tax advice.
- **In the video's test**, the thinking settings were: ChatGPT "Extra High", Gemini "High", Claude "High". The scores are the average of three families of AI judges (Claude, ChatGPT, Gemini), who saw each answer under a letter, without the name of the AI.
- Models change fast: since the test, OpenAI has released GPT-6.3 Astra (on 11 Dec 2026). If you redo a job with a newer model, say so in your comment.
