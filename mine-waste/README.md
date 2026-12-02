# Untested Mine Waste

The USGS has mapped 1,498 old mine waste piles in 23 states as possible sources of critical minerals. In the national geochemistry database behind that effort, 265 of them have a lab sample of the waste itself. This page tells that story in five animated figures:

1. **The heap.** One grain per pile. A lamp lights the 265 with a sample of the waste.
2. **The map.** Every pile, sized by footprint. The cursor works as a headlamp, and hovering shows each pile's details.
3. **The shaft.** Each pile placed by the distance to its nearest sample. Half are 326 m or more away, and 174 have nothing within 2 km.
4. **The carts.** The ten sites with the most people within 3 km. None has a sample of the waste in the USGS data.
5. **The core box.** How often each critical mineral ranks among a pile's five most enriched. Lithium shows up at 9 piles, all at former lithium mines.

Open `index.html` in a browser. It needs an internet connection for fonts, d3 and topojson.

## Data

- USGS National Mine Waste Inventory v2.0, October 2026 (doi:10.5066/P148EEUA).
- B. K. Danso, Mine Waste Screening Atlas v0.1.0 (doi:10.5281/zenodo.23986699, CC BY 4.0). It matches each pile to USGS geochemical samples from 1962 to 2023 (Granitto and others, doi:10.5066/P1FXE9GK). It has not been peer reviewed.
- 2020 Census block group population centers.

`data/piles_with_population.csv` is the Danso features table with three added columns: people within 1, 3 and 5 km of each pile's center.

## Limits

- "Waste sampled" means at least one sample whose source is recorded as mine dump, tailings, slag or mill material. Sampling by EPA, states or companies outside the USGS database is not counted. Several of the most-populated sites are Superfund sites with their own EPA cleanup data.
- Enrichment from nearby samples describes the ground around a pile, not what the pile holds.
- Population counts use block group centers, so they are approximate.

## Rebuild

Scripts in `build/` take file paths as arguments:

```
python population.py nmwi_screening_features.csv CenPop2020_Mean_BG.txt piles_with_population.csv
python build_page.py piles_with_population.csv template.html states-albers-10m.json index.html
```

`site_stats.py` prints the deduplicated population totals and the top sites. State outlines come from us-atlas 3.0.1 (`states-albers-10m.json`). Requires pandas and numpy.
