# The Daily Dhaka — Bangla news + magazine + games

Bangla by default. One click on **English** (top bar) switches the whole site, including which news is shown.

## Files
| File | What it does |
|---|---|
| `index.html` | The whole website (style + code inside one file) |
| `data/news.json` | The latest headlines. Updated automatically — do not edit by hand |
| `scripts/fetch_news.py` | Reads the news feeds and writes `data/news.json` |
| `scripts/feeds.json` | **The list of news sources.** Add / remove sources here |
| `.github/workflows/update-news.yml` | Runs the script every hour on GitHub (free) |

## Set up (one time, ~5 minutes)
1. Upload ALL of these files to your GitHub repo **keeping the folders**.
   - If your computer won't upload the hidden `.github` folder: on GitHub click **Add file → Create new file**, type the name `.github/workflows/update-news.yml` (typing `/` makes folders) and paste the contents of that file.
2. Repo → **Settings → Pages** → Branch `main`, folder `/ (root)` → Save.
3. Repo → **Settings → Actions → General → Workflow permissions** → choose **Read and write permissions** → Save.
4. Repo → **Actions** tab → click **Update news** → **Run workflow** (green button).
   Wait about a minute. Open the finished run and read the log: it shows which sources worked (`OK`) and which didn't (`FAIL`).
5. Reload your site. News appears on the home page and the **📰 News** page. From now on it refreshes itself every hour, and the page re-checks every 10 minutes while open.

## Good to know
- Only the **headline, a short excerpt, source name, time and a link** are stored. Readers tap through to the publisher's own website for the full story.
- Some news sites block automated requests or change their feed address. Failed sources are skipped. To fix or add one, edit `scripts/feeds.json` (`"lang": "bn"` for Bangla, `"en"` for English). BBC feeds are the most stable.
- Bangla mode shows Bangla sources; English mode shows English sources.
- If the hourly run ever stops (GitHub pauses schedules on repos with no activity for a long time), just press **Run workflow** again.
- Magazine stories, quiz, riddles etc. are in `index.html` (search for `window.ARTICLES`); Bangla versions are in `window.ARTICLES_BN`.
