import pandas as pd

SEASON_MAP = {
    12: "Winter", 1: "Winter", 2: "Winter",
    3: "Summer", 4: "Summer", 5: "Summer",
    6: "Monsoon", 7: "Monsoon", 8: "Monsoon", 9: "Monsoon",
    10: "Post-Monsoon", 11: "Post-Monsoon"
}

def clean_weather_data(input_path="data/weather_daily.csv",
                       output_path="data/cleaned_weather.csv"):
    """Load, clean and enrich the daily weather dataset."""
    df = pd.read_csv(input_path)

    # Standardize column names and remove exact duplicate rows.
    df.columns = df.columns.str.strip().str.lower()
    before = len(df)
    df = df.drop_duplicates().copy()
    duplicates_removed = before - len(df)

    # Convert date and numeric columns to suitable data types.
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Missing values: fill numeric values with the column median.
    missing_before = int(df.isna().sum().sum())
    for col in numeric_cols:
        if df[col].isna().any():
            df[col] = df[col].fillna(df[col].median())

    # Remove rows where essential identifiers are unavailable.
    df = df.dropna(subset=["date", "city"]).copy()
    df["city"] = df["city"].astype(str).str.strip()

    # Add fields useful for seasonal and monthly analysis.
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["month_name"] = df["date"].dt.strftime("%b")
    df["season"] = df["month"].map(SEASON_MAP)

    # Flag possible outliers using the IQR rule. Keep them because extreme
    # weather can be genuine and should not be silently deleted.
    outlier_counts = {}
    for col in ["temperature_2m_mean", "precipitation_sum",
                "relative_humidity_2m_mean"]:
        if col in df.columns:
            q1, q3 = df[col].quantile([0.25, 0.75])
            iqr = q3 - q1
            low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
            outlier_counts[col] = int(((df[col] < low) | (df[col] > high)).sum())

    df.to_csv(output_path, index=False)
    report = {
        "rows_after_cleaning": len(df),
        "duplicates_removed": duplicates_removed,
        "missing_values_before_cleaning": missing_before,
        "missing_values_after_cleaning": int(df.isna().sum().sum()),
        "possible_outliers_flagged": outlier_counts
    }
    return df, report

if __name__ == "__main__":
    data, report = clean_weather_data()
    print("Data cleaning completed.")
    print(report)
    print(data.head())
