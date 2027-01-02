<p align="center"><a href="https://taza.ae/research/studies/dubai-lakes-from-space/?utm_source=github&utm_medium=referral&utm_campaign=dubai-lakes-from-space&utm_content=cover"><img src="cover.jpg" alt="At Hatta, 77.83% of the qualifying area showed water in at least nine out of ten observed months. In the Al Qudra window the share was 24.54%." width="100%"></a></p>

# How often can satellites see water at Al Qudra and Hatta?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669660.svg)](https://doi.org/10.5281/zenodo.25669660) &nbsp; **January 2022 – December 2024** · [Read the study on Taza](https://taza.ae/research/studies/dubai-lakes-from-space/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-lakes-from-space/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-lakes-from-space) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**The Al Qudra study area had more mapped water than Hatta over three years. Hatta had almost twice as much that kept showing up.** In the Al Qudra window, satellites picked up water at least once across 53.325 hectares. Only 13.09 hectares showed water in at least nine out of ten observed months. In the smaller Hatta footprint, 23.10 hectares passed that test.

The distinction matters whenever a map colours an entire lake blue. One map might show every place where water appeared over three years. Another might keep only the places that regularly looked like open water. At Al Qudra, the choice changes the mapped area by about **40 hectares**.

Taza examined **36 monthly Landsat maps** from January 2022 through December 2024 in six fixed windows around Dubai. The [European Commission’s Joint Research Centre and Google](https://global-surface-water.appspot.com/download) classify the satellite pixels. We counted how often the same ground was observed and how often the observations showed water.

[All 216 monthly results](data.csv) · [Compare detection thresholds](persistence.csv) · [Study coordinates](inputs/windows.csv) · [Method and sources](METHOD.md)

## How much of the same ground stays blue?

Imagine a pixel with usable observations in all 36 months. It needs a water classification in at least 33 to reach our 90% mark. A pixel observed in 30 months needs 27 water detections. We required observations in at least 27 months to qualify for the comparison.

![Of 53.325 hectares at Al Qudra, 13.09 met the 90% test. At Hatta 23.10 hectares met it out of about 29.7.](chart.svg)

The 90% cutoff is one way to describe repeated detections. It gives us **24.54% at Al Qudra** and **77.83% at Hatta**. The area at the heart of each calculation consists of the places that registered as water at least once. A patch of desert that never did so has no weight in either percentage.

The result is easiest to understand on a map. At Hatta a large connected patch meets the 90% test. At Al Qudra the detections spread across a much wider area, with several small bodies of water and narrow edges. A single pixel can contain a mix of shoreline and water. The more of that mixture the satellite sees, the harder it becomes to read a change in classification as a physical change on the ground.

![North-up maps of repeated satellite water detections at Al Qudra and Hatta. The two panels have separate scale bars.](maps.svg)

Taza chose the study rectangles independently of official boundaries. A detection inside one can belong to a neighbouring feature. The Hatta panel has a finer display scale. Each source pixel represents roughly 0.07 hectares in both places.

## What does a single month miss?

In February 2022, Al Qudra had 46.47 hectares classified as water, nearly twice Hatta’s 24.57 hectares. By June, the Al Qudra number was down to **5.74 hectares**. Hatta still had 23.03. Every pixel in the two three-year footprints had an observation in both of those months.

| Monthly area classified as water | Al Qudra, ha | Hatta, ha | Larger reading |
|---|---:|---:|---|
| February 2022 | 46.47 | 24.57 | Al Qudra |
| June 2022 | 5.74 | 23.03 | Hatta |
| December 2022 | 45.56 | 25.07 | Al Qudra |
| July 2023 | 7.28 | 26.05 | Hatta |
| December 2023 | 45.70 | 27.17 | Al Qudra |
| February 2024 | 50.25 | 28.36 | Al Qudra |
| June 2024 | 18.76 | 27.94 | Hatta |
| October 2024 | 43.88 | 20.86 | Al Qudra |

The lowest Al Qudra reading came in June in two of the three years and in July in the other. Hatta’s lowest reading of the entire series came in **October 2024**, when 20.86 hectares showed water. By December that figure was back to 29.06 hectares.

The monthly chart uses the same denominator throughout each line. All 36 Al Qudra readings are divided by the 53.325 hectares of its three-year footprint. Hatta’s readings use 29.685 hectares. That fixed base shows how much of the footprint appeared as water each month, even when a month had gaps.

![Water detections in the Al Qudra window dip in all three summers. Hatta reaches its minimum in October 2024.](months.svg)

## Could missing observations explain the drop?

In January 2023 the Al Qudra footprint had **16.31 hectares without a reading**. The map classified 32.82 hectares as water. That gives three useful numbers for a single month.

| How January 2023 is counted | Al Qudra share |
|---|---:|
| Water divided by the full footprint | 61.55% |
| Water divided by the part with a reading | 88.66% |
| Water plus every unknown pixel divided by the full footprint | 92.13% |

A reader using the first number alone might conclude that January looked much drier than December 2022, when the detected share was 85.43%. The missing part of January was large enough to change the order.

**The same explanation cannot account for June 2022.** Every pixel in this footprint had a classification that month. The gap between February and June reflects a change in how the satellite classified the observed pixels. A valid classification can still be mistaken. Shallow or turbid water, vegetation and banks in the same pixel can affect the result. Verifying a change in depth would require measurements on the ground.

## Which definition changes the comparison?

Lower the bar from nine out of ten observed months to one in two. Al Qudra now has **39.05 hectares** above the line, ahead of Hatta’s 26.33. At three quarters the two are nearly level. At nine tenths the order reverses.

| Water in at least this share of observed months | Al Qudra, ha | Hatta, ha | Al Qudra share | Hatta share |
|---|---:|---:|---:|---:|
| 50% | 39.049 | 26.325 | 73.23% | 88.68% |
| 75% | 25.403 | 24.224 | 47.64% | 81.60% |
| 90% | 13.086 | 23.104 | 24.54% | 77.83% |
| 100% | 1.540 | 19.043 | 2.89% | 64.15% |

The percentages in the last two columns compare each area with its own qualifying footprint. Hatta leads on that measure in every row. The first two numerical columns measure hectares, where the larger Al Qudra footprint can put it ahead. The thresholds overlap, so adding the rows would count the same places several times.

Another check requires a reading every single month. That leaves a smaller area eligible for comparison. Of the remaining 34.57 hectares at Al Qudra, **32.79%** reach the 90% water threshold. At Hatta, **84.58%** of 27.235 hectares do. Requiring perfect coverage drops much more of the Al Qudra area.

## A creek, urban lakes and a desert comparison

We repeated the calculation on four more rectangles. The Creek window includes an extensive stretch of open water. The urban windows include narrow features and nearby structures. Shadow and mixed pixels make individual detections harder to interpret there.

| Study window | Qualifying footprint, ha | Water ≥90% of observed months, ha | Share |
|---|---:|---:|---:|
| Creek | 572.410 | 447.080 | 78.10% |
| Hatta | 29.685 | 23.104 | 77.83% |
| Downtown | 28.122 | 7.606 | 27.05% |
| Al Qudra | 53.325 | 13.086 | 24.54% |
| Jumeirah Islands | 16.487 | 2.375 | 14.41% |
| Meydan | 36.715 | 0.000 | 0.00% |

The zero at Meydan illustrates the limits of the last column. At the 75% water threshold **4.19 hectares** qualify there, and at the 50% threshold **11.52 hectares** do. A zero under one strict definition cannot tell us whether a visitor would see water on a particular day.

## Does the result hold one year at a time?

With a new footprint for each calendar year and at least nine months of observations, Hatta’s share passing the 90% water test was **94.97% in 2022, 93.37% in 2023 and 69.74% in 2024**. Al Qudra’s corresponding shares were **22.27%, 36.14% and 36.30%**. Hatta led in every year. The distance between the two narrowed considerably in 2024.

For editors comparing two satellite images, the first question is whether the images represent the same part of the year. The next is how much of the water footprint had usable observations. The [monthly table](data.csv) gives both, alongside the hectares classified as water. These data cannot settle questions about volume, management, water quality, access or the cause of a seasonal change.

## بالعربية

<p dir="rtl" lang="ar">رصدت الأقمار الصناعية المياه مرة واحدة على الأقل على مساحة ٥٣٫٣٢٥ هكتاراً في نطاق الدراسة بالقدرة، مقابل نحو ٢٩٫٧ هكتاراً في حتّا بين يناير ٢٠٢٢ وديسمبر ٢٠٢٤. وعند اشتراط ظهور المياه في ٩٠٪ على الأقل من أشهر الرصد المتاحة، تقدّمت حتّا بمساحة ٢٣٫١٠ هكتاراً مقابل ١٣٫٠٩ هكتاراً في القدرة.</p>

<p dir="rtl" lang="ar">بلغت نسبة المساحة التي استوفت هذا الشرط ٧٧٫٨٣٪ في حتّا و٢٤٫٥٤٪ في القدرة. اعتمدت المقارنة على ٣٦ خريطة شهرية واشترطت توافر قراءات في ٢٧ شهراً على الأقل. حدود الدراسة مستطيلات جغرافية مختارة، وقد تؤثر الظلال والنباتات وضيق المسطحات المائية في الرصد. لا تكفي هذه الخرائط لقياس عمق المياه أو إثبات جفاف البحيرات.</p>

## What is in this release

Where did satellites detect water in a given month? [Open the tool](https://taza-ae-dubai-data-desk.static.hf.space/dubai-lakes-from-space/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-lakes-from-space/dubai-lakes-from-space.zip) includes an offline copy in `explore.html`.

**Main table · 216 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [persistence.csv](persistence.csv) · 96 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Chart](chart.svg) · [Maps](maps.svg) · [Months](months.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="How often can satellites see water at Al Qudra and Hatta?" src="https://taza.ae/research/desk/dubai-lakes-from-space/embed.html" width="100%" height="720" loading="lazy" referrerpolicy="no-referrer" style="border:0"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-lakes-from-space/">Taza Research (taza.ae)</a> · How often can satellites see water at Al Qudra and Hatta?<br>Data from EC JRC/Google · Landsat.</p>
```

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-lakes-from-space/), “How often can satellites see water at Al Qudra and Hatta?” v1.0.0. Data from EC JRC/Google · Landsat. https://doi.org/10.5281/zenodo.25669660

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [How much warmer is the sea off Dubai in autumn at similar air temperatures?](https://github.com/taza-ae/dubai-sea-and-air-temperature)
- [Which Dubai airport is hotter at dawn and in the afternoon?](https://github.com/taza-ae/dubai-two-airports-weather)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
