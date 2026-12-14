# Tonttikeisari

A property-trading board game for the browser, with cities from eight countries. Roll the dice, buy cities, harbors and utilities, collect rent, build houses and hotels, trade and bid in auctions.

**Play:** https://erikkalludra09-cmd.github.io/tonttikeisari/

The whole game is one file: `index.html`. You can also open it straight in a browser. No install or server needed.

## Features

- 2–6 players on one device, with optional bots at three levels (easy, normal, hard)
- 40-space board with 22 cities in eight countries (Brazil, Spain, Finland, Italy, Germany, France, Japan, USA), each shown with its flag, plus 4 harbors, 2 utilities and Fortune and Surprise cards
- 3D dice that tumble and land on the rolled faces
- A country-themed meme animation whenever a city is bought (for example "MAMMA MIA!" with falling pizzas for Italy)
- Auctions when a property is passed on
- Trading properties and cash; bots judge offers and make their own
- Houses and hotels with even building, mortgages, Jail and bankruptcy
- Optional rules: starting cash, round limit, Cabin Break pot and double salary for landing exactly on Start
- Net worth chart by round and a results table at the end
- Saves automatically in the browser's localStorage at the start of every turn
- Works on phones; dark northern-lights theme

## Tests

The tests run the game in Chromium with Playwright.

```bash
pip install playwright && playwright install chromium
python3 tests/bots.py    # 12 bot games played to the end; checks the game state stays consistent
python3 tests/human.py   # two scripted human players plus bots, clicking the page's buttons
python3 tests/shots.py   # screenshots (desktop and mobile)
```
