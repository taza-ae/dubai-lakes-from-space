# How often can satellites see water at Al Qudra and Hatta?

Use 36 monthly JRC water maps. Keep pixels with water at least once and at least 27 valid months. Weight by area and count water classifications as a fraction of observed months.

### Main table · 216 rows

Field | Type | Definition
---|---|---
| `site` | string | Study window label |
| `month` | string | Calendar month YYYY-MM |
| `footprint_ha` | number | Area ever classified as water in 36 months, ha |
| `water_ha` | number | Area classified as water that month, ha |
| `unknown_ha` | number | Footprint area without observations that month, ha |
| `observed_pct` | number | Observed share of footprint, % |
| `water_pct` | number | Water share of footprint, % |
| `upper_pct` | number | Water plus unknown share of footprint, % |
| `water_of_seen_pct` | number | Water share of observed footprint, % |

A blank CSV field or JSON null denotes missing or inapplicable data. [All tables and columns](tables.json) · [Method and definitions](METHOD.md)
