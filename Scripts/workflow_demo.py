#!/usr/bin/env python3
"""
Complete workflow from NotebookLM markdown to Excel-ready CSV
"""

from parse_parties import extract_parties_from_md, create_table_format
from pathlib import Path

def complete_workflow(md_file):
    """Process markdown file and create CSV output"""
    output_dir = Path("d:/dandy/Output")
    output_dir.mkdir(exist_ok=True)

    # Read markdown file
    with open(md_file, "r") as f:
        content = f.read()

    # Extract parties
    parties = extract_parties_from_md(content)

    # Create CSV output
    csv_name = md_file.stem.replace("_extraction", "") + "_workflow.csv"
    csv_path = output_dir / csv_name

    # Write headers and data
    with open(csv_path, "w") as f:
        f.write("Type,Long Name,Short Name,First Name,Last Name,Entity Type,Is Entity\n")
        for row in create_table_format(parties):
            f.write(",".join(row) + "\n")

    print(f"Created {csv_path}")

if __name__ == "__main__":
    # Process sample markdown
    md_file = Path("d:/dandy/Extracted/extraction_sample.md")
    complete_workflow(md_file)

