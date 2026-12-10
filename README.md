# IPL Auction 2026 — Live Franchise Bidding Web App

Minimal, broadcast-grade IPL Auction web application ready for **GitHub** and **Vercel**.

## Highlights
- **IPL Logo Zoom-Out Entry Animation:** Smooth crest zoom-out intro upon loading the site.
- **2026 IPL Team Logos (All 10 Franchises):** Uses official 2026 logos across the dynamic highest-bidder stage background, team selection grids, lobby roster, franchise purse cards, and directory badges.
- **182-Player Pool & Smart Photo Loader:** Resolves `players/<playername>.png` automatically and includes a built-in **Load Photos** folder picker so you can also load a local folder of PNGs immediately in the browser.

## Deploy to Vercel via GitHub
1. Extract `ipl-auction-2026-vercel.zip`.
2. Add your 182 player PNG images into the `players/` folder (e.g. `players/rishabh_pant.png`), or run:
   ```bash
   pip install requests beautifulsoup4
   python scripts/fetch_ipl_players.py
   ```
3. Push the folder contents (`index.html`, `vercel.json`, `package.json`, `players/`, `README.md`) to GitHub and deploy on Vercel with **Framework Preset** set to **Other**.
