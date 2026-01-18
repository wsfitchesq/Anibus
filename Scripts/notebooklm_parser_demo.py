#!/usr/bin/env python3
"""Demo showing complete NotebookLM parser workflow"""

from pathlib import Path
from parse_parties import extract_parties_from_md, create_table_format

def parse_notebooklm_markdown(md_file_path):
    """Parse a NotebookLM .md file and show what was extracted"""
    
    print("="*60)
    print("NotebookLM Markdown Parser Demo")
    print("="*60)
    print(f"\nParsing file: {md_file_path.name}")
    
    # Read the markdown file
    with open(md_file_path, "r") as f:
        md_content = f.read()
    
    print(f"\nFile contents (first 200 chars):")
    print("-" * 30)
    print(md_content[:200] + "..." if len(md_content) > 200 else md_content)
    
    # Parse using our extract_parties_from_md function
    parties_data = extract_parties_from_md(md_content)
    
    print(f"\n\nExtracted Parties:")
    print("-" * 30)
    
    if parties_data["plaintiff"]:
        p = parties_data["plaintiff"]
        print(f"Plaintiff: {p["party_long"]}")
        print(f"  - Short: {p["party_short"]}")
        print(f"  - Type: {p["entity_type"]}")
    else:
        print("No plaintiff found")
    
    if parties_data["defendants"]:
        print(f"\nDefendants ({len(parties_data["defendants"])}):")
        for i, d in enumerate(parties_data["defendants"], 1):
            print(f"  D{i}: {d["party_long"]} ({d["entity_type"]}")
    
    return parties_data

def main():
    # Use sample extraction file
    sample_file = Path("d:/dandy/Extracted/extraction_sample.md")
    
    if sample_file.exists():
        parties = parse_notebooklm_markdown(sample_file)
        
        # Show CSV format
        print(f"\nCSV Output:")
        print("-" * 30)
        print("Type,Long Name,Short Name,First Name,Last Name,Entity Type,Is Entity")
        for row in create_table_format(parties):
            print(",".join(row))
    else:
        print("Sample file not found")

if __name__ == "__main__":
    main()

