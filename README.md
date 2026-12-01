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

## 🔥 Top news page (`#/top`)
- Shows the day's main news in two lists: **বাংলাদেশ** and **বিশ্ব**, each with a link to the original newspaper.
- A story reported by several papers is ranked first and marked "৩টি পত্রিকায়". Near-duplicates are merged.
- A "Read the papers online" box links to every newspaper's own site. A banner on the home page links here too.
- It uses the same hourly data as the News page, so there is nothing extra to set up.

## ☀️ Daily dashboard (top of the home page)
Greeting, today's date, **weather**, **prayer times with countdown to the next prayer**, **taka exchange rates** (USD, SAR, AED, MYR, GBP, EUR, INR) and your daily-visit streak. Choose your city (8 divisions) — it is remembered.
Free public services supply the data (open-meteo, aladhan, open.er-api). If one is unreachable the card says "not available" and nothing else breaks. Prayer times use the Karachi method; they can differ by a minute or two from your local mosque or the Islamic Foundation timetable. Exchange rates are market mid-rates, not bank rates.

## Reading tools
- **নতুন** badge on stories published since your last visit, and a count on the home banner.
- Stories you opened get a ✓ and fade, so you can see what you have not read.
- 🔖 **Save** a news story to read later (Saved page) · 📤 **Share** / 💬 **WhatsApp** on every story.
- 📋 **Share today's digest** on the Top news page sends the top 5 Bangladesh + 5 world stories with links to WhatsApp or any app.
- Search now looks inside the latest news too. Top news page has বাংলাদেশ / বিশ্ব tabs.
- Saved items, read marks and city are stored only on the reader's own device.

## Set up (one time, ~5 minutes)
1. Upload ALL of these files to your GitHub repo **keeping the folders**.
   - If your computer won't upload the hidden `.github` folder: on GitHub click **Add file → Create new file**, type the name `.github/workflows/update-news.yml` (typing `/` makes folders) and paste the contents of that file.
2. Repo → **Settings → Pages** → Branch `main`, folder `/ (root)` → Save.
3. Repo → **Settings → Actions → General → Workflow permissions** → choose **Read and write permissions** → Save.
4. Repo → **Actions** tab → click **Update news** → **Run workflow** (green button).
   Wait about a minute. Open the finished run and read the log: it shows which sources worked (`OK`) and which didn't (`FAIL`).
5. Reload your site. News appears on the home page and the **📰 News** page. From now on it refreshes itself every hour, and the page re-checks every 10 minutes while open.

## Sources & copyright
- Included: BBC Bangla, প্রথম আলো, **কালের কণ্ঠ, সমকাল, যুগান্তর**, Jago News, Bangla Tribune and more (see `scripts/feeds.json`).
- Each card shows **"সূত্র: <paper name> ↗"** and links to the publisher's own page. The News page ends with a **Sources & rights** box listing every publisher and a removal-request email.
- Only headline + excerpt (max 160 characters) + link are stored. **Publisher photos are NOT copied** (`STORE_IMAGES=False`).
- Set your real contact email in `js/config.js`-equivalent: search `editor@yourdomain.com` in `index.html` and replace it.
- Kaler Kantho / Samakal / Jugantor feed addresses are best guesses. If a direct feed fails, the script automatically falls back to Google News results for that site. Check the Actions log for `OK`/`FAIL`. If a publisher asks you to remove their content, delete their entry from `feeds.json`.

## Good to know
- Only the **headline, a short excerpt, source name, time and a link** are stored. Readers tap through to the publisher's own website for the full story.
- Some news sites block automated requests or change their feed address. Failed sources are skipped. To fix or add one, edit `scripts/feeds.json` (`"lang": "bn"` for Bangla, `"en"` for English). BBC feeds are the most stable.
- Bangla mode shows Bangla sources; English mode shows English sources.
- If the hourly run ever stops (GitHub pauses schedules on repos with no activity for a long time), just press **Run workflow** again.
- Magazine stories, quiz, riddles etc. are in `index.html` (search for `window.ARTICLES`); Bangla versions are in `window.ARTICLES_BN`.
