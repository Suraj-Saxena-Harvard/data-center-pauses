# Data center pauses are about to expire

A scroll-driven data story about local data center restrictions in the United States.
Hundreds of towns paused, limited or banned new data centers in 2025 and 2026. Most of those
pauses last about a year, so the first wave is running out.

**Live version:** https://suraj-saxena-harvard.github.io/data-center-pauses/

## The story
1. Most local actions are temporary pauses (moratoria), not bans.
2. 176 of the 294 pauses still in effect are scheduled to end by June 30, 2027.
3. Towns usually act after a data center is proposed nearby: 60% of restrictions since mid-2024, against 48% for random towns.
4. Pauses are no longer only in data center towns.
5. A sortable table for every state.

## Charts in the submission
- Line chart (Datawrapper): https://datawrapper.dwcdn.net/eky1r/2/
- Treemap (Flourish): https://public.flourish.studio/visualisation/31269103
- Both are also redrawn natively in the page with D3 so they match its style.

## Data sources
- Local restrictions: The Data Center Policy Database (Bridges, Gould, Coelho Herrera, Scoresone and Hauger, 2026), https://doi.org/10.17613/PVSTG-4A775. Latest record Nov 17, 2026.
- Operating and proposed data centers: FracTracker Alliance (2026), https://www.fractracker.org/data-centers/. Latest record Oct 27, 2026. Its list of running sites is incomplete (none in Florida, Kansas, Utah; one in Michigan).
- Town locations: GeoNames (CC BY 4.0). Map boundaries: U.S. Census via us-atlas.
- Data last refreshed December 2, 2026.

## Credits

Created by Suraj Saxena, Harvard University, December 2026.

Built with Claude (Anthropic) as a data visualization assistant. Claude helped with the story structure, the D3 charts, the plain-language copy and the county comparison calculations. The data choices, the headline and the final review are mine.

Charts also built in Datawrapper and Flourish for the submission. The page uses D3 and topojson-client, and the Roboto font from Google Fonts.

## What I added
The county comparisons (typical U.S. county is about 68 miles from a running data center; 14% are within 25 miles; proposal baselines of about 29% to 32%) are my own calculations. See `scripts/` and the methods note at the bottom of the page.

## Files
- `index.html` is the whole page (HTML, CSS and JavaScript, using D3 and topojson from a CDN).
- `story.json`, `counties.json`, `states.json` hold the data the page loads.
- `data/` has the CSVs used to build the Datawrapper and Flourish charts.
- `scripts/` reproduces the county comparisons.

## Run it locally
The page loads its data with `fetch`, so open it through a local server, not by double-clicking:

    python3 -m http.server 8000
    # then open http://localhost:8000

## Limits
These are associations, not proof of cause. The data records when pauses start and end, not what happens after.
