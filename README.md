# Data documentation

## Source and licence
All records in this project are **synthetic, generated locally** by the reproducible data-generation script `../src/generate_data.py` (seed 42). No external dataset was downloaded. The generator is original project code; reuse is permitted under the repository MIT licence. Synthetic data may be redistributed without personal-data restrictions. Date accessed/generated: 11 December 2026.

## Tables and grain
- `climate_raw.csv` / `climate_clean.csv`: one row per county per calendar month (47 counties × 132 months = 6,204 rows). Fields: county, month, rainfall_mm, mean_temp_c, drought_flag.
- `crop_production_raw.csv` / `crop_production_clean.csv`: one row per county, month and crop (6,204 × 3 crops = 18,612 rows). Fields: county, month, crop, area_harvested_ha, yield_t_ha, production_tonnes.
- Relationship: county + month; climate is the parent monthly weather record, crop table contains crop-level outcomes.

## Ethics and privacy statement
No personal or sensitive fields are present. The dataset contains only synthetic county-month aggregates and crop categories; it contains no names, phone numbers, account identifiers, precise household coordinates, health records or individual-level observations. No personal identifiers were collected, removed or pseudonymised because none were generated. Published charts and tables are aggregated by county, crop or month and cannot identify an individual. The project must not be represented as official Kenyan agricultural statistics or used for operational decisions without validation against authoritative data.

## Reproduce
Run `python src/generate_data.py` from the repository root. The script regenerates both raw CSV files with the fixed random seed.
