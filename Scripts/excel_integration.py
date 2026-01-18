#!/usr/bin/env python3
"""Excel integration for case data processing"""

import pandas as pd
from pathlib import Path
from parse_parties import parse_party_name, create_table_format

def process_excel_case_files():
    excel_dir = Path("d:/dandy/data/Excel")
    output_dir = Path("d:/dandy/Output")
    output_dir.mkdir(exist_ok=True)

    for file in excel_dir.glob("Case Data *.xlsx"):
        print(f"Processing {file}")
        df = pd.read_excel(file, sheet_name="ALL")
        row = df.iloc[0]

        plaintiff = str(row.get("Plaintiff Pled", ""))
        defendant = str(row.get("Defendant Pled", ""))

        if plaintiff and plaintiff != "nan":
            parties = {
                "plaintiff": parse_party_name(plaintiff),
                "defendants": [],
                "case_number": str(row.get("Case Number", "")),
                "courthouse": str(row.get("Courthouse", ""))
            }

            if defendant and defendant != "nan":
                for d in defendant.split(";"):
                    if d.strip():
                        parties["defendants"].append(parse_party_name(d.strip()))

            # Write CSV
            csv_file = output_dir / f"{file.stem}_parsed.csv"
            with open(csv_file, "w") as f:
                f.write("Type,Long Name,Short Name,First Name,Last Name,Entity Type,Is Entity\n")
                for row in create_table_format(parties):
                    f.write(",".join(row) + "\n")

            print(f"Created {csv_file}")

if __name__ == "__main__":
    process_excel_case_files()
