# Reading three years of Landsat water classifications

## Source and credit

Source: EC JRC/Google. Taza used the [Global Surface Water Explorer](https://global-surface-water.appspot.com/download) v1.5 monthly history, January 2022 to December 2024, tile 50E 30N. Cite Jean-François Pekel, Andrew Cottam, Noel Gorelick and Alan S. Belward, [High-resolution mapping of global surface water and its long-term changes](https://doi.org/10.1038/nature20584), Nature 540, 418–422 (2016). Imagery courtesy of USGS Landsat. The JRC releases these data under the Copernicus Programme with attribution. Taza’s CC BY 4.0 licence covers its original analysis and graphics.

All 36 source URLs and file SHA-256 digests appear in [inputs/tiles.csv](inputs/tiles.csv). We use only Collection 2 months to keep the source consistent. The v1.5 release notes document alignment differences across Landsat collections and revisions to older products. No monthly recurrence, aggregate seasonality or historical v1.4 layer enters these estimates.

## Choosing the windows

[inputs/windows.csv](inputs/windows.csv) gives west, south, east and north in WGS84 degrees. The names identify six selected landscapes, from desert lakes and a mountain reservoir to water in dense urban settings. The rectangles include nearby features and may cut others off. They have different areas. They are examples, selected after viewing the region, and do not describe all water in Dubai.

The GeoTIFFs are 40,000 by 40,000 cells with a spacing of 0.00025°. Window edges fall on pixel boundaries. Columns run east and rows south. [inputs/pixels.bin.gz](inputs/pixels.bin.gz) is a compressed sequence of unsigned bytes. For each month in chronological order, read the windows in CSV order. Each block is row-major, north-west cell first, width and height equal to degree spans times 4,000. Code 0 means no data, 1 observed without a water classification, 2 observed as water.

Area is measured on the WGS84 ellipsoid by integrating between each pixel row’s bounding parallels over 0.00025° of longitude. The semimajor axis is 6,378,137 m and squared eccentricity is 0.0066943799901413165. Divide by 10,000 for hectares. A pixel here covers about 0.07 ha. The map insets use a local approximation with the horizontal step scaled by the cosine of latitude. They are north-up crops with separate scale bars.

## Two denominators

**Monthly extent.** For each window take the union of all pixels classified as water at least once over 36 months. This fixed footprint includes occasional detections and can miss water never identified. [data.csv](data.csv) and [records.json](records.json) have 216 rows, one per study window and calendar month.

| Column | Definition |
|---|---|
| site, month | Window label, calendar month YYYY-MM |
| footprint_ha | Fixed area with any water detection in the period |
| water_ha, unknown_ha | Footprint area classified as water and area with no observation, respectively |
| observed_pct | Observed share of the footprint, including observed non-water |
| water_pct | Water area divided by the full footprint, times 100 |
| upper_pct | Water plus unknown divided by the full footprint, times 100 |
| water_of_seen_pct | Water divided by the observed part of the footprint, times 100 |

The interval between `water_pct` and `upper_pct` tests assigning all unknowns within the footprint to non-water or to water. It cannot bound classification errors or undetected water outside it.

**Repeated detections.** [persistence.csv](persistence.csv) has 96 rows. Each of six windows has four periods (three individual calendar years and all 36 months) and four minimum coverage levels. A pixel qualifies if detected as water at least once in that period and observed for at least the fraction in `coverage_min_pct`. A 75% minimum requires 27 months in 36 or nine in 12. A 90% minimum requires 33 or 11 respectively.

For each qualifying pixel divide water months by observed months. Sum the areas of pixels reaching at least 50%, 75%, 90% or 100%, giving `water_50_ha` through `water_100_ha`. Divide each by the qualifying area (`qualifying_ha`) for the matching `share_*_pct`. Never add those nested categories. Each period resets the eligible area. Missing months do not count as non-water here. The primary test is at least 90% water on 75% minimum coverage, chosen as a descriptive definition. All percentages use unrounded areas.

## Reproduction and limits

Run `python3 build.py --check` from the repository root, Python 3.9 or later, standard library only. Omit the flag to rebuild the tables and graphics. [notebook.py](notebook.py) checks the result by counting pixels without latitude weights. To audit the crop, run `python3 extract.py /path/to/cache` in a separate copy with rasterio and NumPy installed. This downloads missing tiles and rewrites the three inputs. Compare tile hashes before comparing decompressed bytes. Gzip encoders may differ.

A pixel can include banks and open water together. Shadows, limited clear views, reflective or turbid water and vegetation can affect classification. An observed month does not mean every day was observed. A missed detection cannot establish a dry lake. Volume, water quality, accessibility, management practices and exact shorelines are outside the data.
