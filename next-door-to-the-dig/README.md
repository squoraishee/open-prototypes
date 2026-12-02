# Next Door to the Dig

On Nov. 11, 2026, a three-story building from 1930 at 1321 Flatbush Ave. in Brooklyn fell into the excavation next door, killing eight people. This page uses New York City permit, tax lot and complaint records to show how many old buildings stand beside an active dig today:

- 1,555 lots have an active excavation (Earth Work) permit.
- 4,559 buildings share a lot line with one of them. 2,373 of those were built before 1940.
- 2,175 of the pre-1940 buildings have homes in them, with 9,877 apartments.
- Since 2016, 15,267 complaints said construction next door was undermining a building or leaving it unprotected. 54% were closed with no violation found.

Five animated figures: a cross-section of the collapse, the city record for the lot at 2625 Bedford Ave., a map of every dig and the old homes beside it, a brick-stack chart of the neighbors by decade built, and complaint outcomes. Open `index.html` in a browser. It needs an internet connection for fonts and d3.

## Data

All from NYC Open Data, downloaded Nov. 18, 2026:

- DOB NOW: Build Approved Permits (`rbx6-tga4`). A site is a tax lot with an Earth Work permit whose status is "Permit Issued" and that had not expired.
- DOB NOW: Build Job Application Filings (`w9ak-ipjd`), for the 2625 Bedford Ave. timeline.
- Digital Tax Map lot outlines (`i38t-6if2`). Lots count as neighbors when their outlines touch within 1.5 meters.
- PLUTO (`64uk-42ks`) for year built, floors and apartments.
- DOB Complaints Received (`eabe-havv`), categories 03 and 14, with the department's published code lists (rev. 09/21).
- Borough Boundaries (`gthc-hcne`).

`data/active_dig_sites.csv` lists the sites. `data/buildings_next_to_digs.csv` lists each site and neighbor pair with the neighbor's PLUTO fields.

## Limits

- A permit allows digging. It does not mean a crew is digging that day.
- PLUTO estimates the year built for many older buildings, so decades are approximate.
- A complaint's outcome is its latest disposition code.
- The collapse site is not among the 1,555, because its permits were put on hold after Nov. 11.

## Rebuild

Scripts in `build/` take file paths as arguments. `active_sites.py` filters the permit export, `fetch_lots.py` downloads lot outlines for the sites' blocks, `adjacency.py` finds neighbors, `prep_data.py` builds the page data and `build_page.py` fills `template.html`. Requires pandas, numpy and shapely.
