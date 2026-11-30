# The Daily Dhaka — Magazine, Games & Tools Portal

A complete newspaper/magazine-style website. Pure HTML/CSS/JS, no build step, free on GitHub Pages.

**What's inside**
- Front page with lead story, side stories, "Most read", quote of the day, live date (English + বাংলা), news ticker
- 7 sections (Technology, Business, Sports, Health, Lifestyle, Travel, Opinion), reader pages with drop-cap, reading progress bar, font size, save-for-later, copy/WhatsApp share, print
- Search (press `/`), saved stories, dark mode
- 16 games: Snake, Flappy Bird, Whack-a-Mole, 2048, Minesweeper, Memory Match, Connect Four & Tic-Tac-Toe (vs AI), Rock-Paper-Scissors, Hangman, Word Scramble, Typing Test, Quick Quiz, Math Sprint, Reaction Test, Simon Says — plus Game of the Day and filters
- 12 tools: BMI, age, unit converter, percentage, password generator, word counter, loan EMI, bill splitter, stopwatch/timer, dice/coin/name picker, Bangla digits, colour converter
- Daily word (with Bangla meaning), did-you-know, riddle, trending topics, live weather, emoji reactions
- Profile page: level/XP, badges and hall of fame (stored on the device)
- Installable on the phone home screen and works offline (PWA)

**Make it yours**
- Name, email, links, section names: `js/config.js`
- Stories, quiz questions, quotes, typing sentences: `js/data.js` and `js/data2.js` (the stories are SAMPLE text — replace them)
- Weather city: `weather` in `js/config.js`
- Colours/fonts: top of `css/style.css`
- Logo: replace `favicon.svg` and `assets/logo.svg`

**Publish on GitHub Pages**
1. New repo → upload everything in this folder (keep folders and `.nojekyll`).
2. Settings → Pages → Branch `main` / root → Save.
3. Live at `https://<username>.github.io/<repo>/`

Note: all pages use `#/…` links so it works on GitHub Pages without any server setup.
