#!/usr/bin/env python3
"""Automated Case Processing Workflow"""

import argparse
import pandas as pd
from pathlib import Path
from parse_parties import parse_party_name, create_table_format
from datetime import datetime
import json

def process_case_excel(excel_path):
    df = pd.read_excel(excel_path, sheet_name="ALL")
    if df.empty:
        return None

    row = df.iloc[0]
    plaintiff = str(row.get("Plaintiff Pled", ""))
    defendant = str(row.get("Defendant Pled", ""))

    parties = {
        "plaintiff": parse_party_name(plaintiff) if plaintiff and plaintiff != "nan" else None,
        "defendants": [],
        "case_number": str(row.get("Case Number", "")),
        "courthouse": str(row.get("Courthouse", ""))
    }

    if defendant and defendant != "nan":
        for d in defendant.split(";"):
            if d.strip():
                parties["defendants"].append(parse_party_name(d.strip()))

    return parties

def main():
    # Process all Excel files
    excel_dir = Path("d:/dandy/data/Excel")
    output_dir = Path("d:/dandy/Output")
    output_dir.mkdir(exist_ok=True)

    results = []

    for excel_file in excel_dir.glob("Case Data*.xlsx"):
        print(f"Processing: {excel_file.name}")
        parties = process_case_excel(excel_file)

        if parties:
            # Write CSV
            csv_name = excel_file.stem + "_auto.csv"
            csv_path = output_dir / csv_name

            with open(csv_path, "w") as f:
                f.write("Type,Long Name,Short Name,First Name,Last Name,Entity Type,Is Entity\n")
                for row in create_table_format(parties):
                    f.write(",".join(row) + "\n")

            results.append({
                "file": excel_file.name,
                "csv": csv_name,
                "plaintiff": parties["plaintiff"]["party_long"] if parties["plaintiff"] else None,
                "defendants": len(parties["defendants"])
            })

    # Write summary
    with open(output_dir / "summary.json", "w") as f:
        json.dump({
            "timestamp": datetime.now().isoformat(),
            "total_files": len(results),
            "files": results
        }, f, indent=2)

    print(f"\nProcessed {len(results)} files. Summary in summary.json")

if __name__ == "__main__":
    main()
