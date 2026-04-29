import argparse
from pathlib import Path
import pandas as pd

def clean_column_names(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )
    return df

def clean_text_fields(df):
    text_columns = df.select_dtypes(include="object").columns
    for col in text_columns:
        df[col] = df[col].astype(str).str.strip()
        df[col] = df[col].replace({"": pd.NA, "nan": pd.NA})
    return df

def clean_numeric_fields(df):
    for col in df.columns:
        if "amount" in col or "value" in col or "cost" in col:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df

def clean_csv(input_path, output_path):
    df = pd.read_csv(input_path)

    df = clean_column_names(df)
    df = clean_text_fields(df)
    df = clean_numeric_fields(df)
    df = df.drop_duplicates()

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)

    print(f"Cleaned file saved to {output_path}")
    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Clean a CSV file")
    parser.add_argument("--input", required=True, help="Path to raw CSV")
    parser.add_argument("--output", required=True, help="Path for cleaned CSV")
    args = parser.parse_args()

    clean_csv(args.input, args.output)
