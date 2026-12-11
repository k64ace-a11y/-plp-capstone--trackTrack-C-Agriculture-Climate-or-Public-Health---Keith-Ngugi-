"""Reusable cleaning utilities for the Kenya agriculture-climate capstone."""
import pandas as pd

def clean_table(df, table_name):
    """Clean climate or crop-production data and return (clean_df, cleaning_log)."""
    out = df.copy()
    log = []
    before = len(out)
    out.columns = [c.strip().lower() for c in out.columns]
    if "county" in out:
        n = (out["county"].astype(str) != out["county"].astype(str).str.strip()).sum()
        out["county"] = out["county"].astype(str).str.strip().str.title()
        log.append({"table": table_name, "action": "Trimmed county whitespace/title-cased", "rows_affected": int(n)})
    if "crop" in out:
        n = (out["crop"].astype(str) != out["crop"].astype(str).str.strip()).sum()
        out["crop"] = out["crop"].astype(str).str.strip().str.title()
        out["crop"] = out["crop"].replace({"Irish Potatoes":"Irish Potatoes"})
        log.append({"table": table_name, "action": "Standardised crop labels", "rows_affected": int(n)})
    if "month" in out:
        out["month"] = pd.to_datetime(out["month"], errors="coerce")
        n = int(out["month"].isna().sum())
        log.append({"table": table_name, "action": "Parsed month as datetime", "rows_affected": n})
    numeric = [c for c in out.select_dtypes(include="number").columns]
    for col in numeric:
        if col in ["rainfall_mm", "mean_temp_c", "area_harvested_ha", "yield_t_ha", "production_tonnes"]:
            bad = int(out[col].isna().sum())
            if col in ["rainfall_mm", "mean_temp_c"]:
                out[col] = out.groupby("county")[col].transform(lambda s: s.fillna(s.median()))
            else:
                out[col] = out[col].fillna(out[col].median())
            log.append({"table": table_name, "action": f"Imputed missing {col} with county median or overall median", "rows_affected": bad})
    if "mean_temp_c" in out:
        invalid = (out["mean_temp_c"] < 0) | (out["mean_temp_c"] > 60)
        n = int(invalid.sum())
        out.loc[invalid, "mean_temp_c"] = out["mean_temp_c"].median()
        log.append({"table": table_name, "action": "Replaced implausible temperature outside 0–60°C", "rows_affected": n})
    for col in ["rainfall_mm","area_harvested_ha","yield_t_ha","production_tonnes"]:
        if col in out:
            invalid = out[col] < 0
            n = int(invalid.sum())
            out.loc[invalid, col] = out[col].median()
            if n: log.append({"table": table_name, "action": f"Replaced negative {col} with median", "rows_affected": n})
    dup = int(out.duplicated().sum())
    out = out.drop_duplicates()
    log.append({"table": table_name, "action": "Removed duplicate rows", "rows_affected": dup})
    log.append({"table": table_name, "action": "Row-count reconciliation", "rows_affected": before-len(out), "detail": f"{before} before; {len(out)} after"})
    return out, pd.DataFrame(log)
