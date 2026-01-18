import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent))

from parse_parties import extract_parties_from_md

def parse_md_file(md_file):
    """Parse NotebookLM markdown file"""
    with open(md_file, "r") as f:
        content = f.read()
    
    parties = extract_parties_from_md(content)
    
    if parties["plaintiff"]:
        print(f"Plaintiff: {parties["plaintiff"]["party_long"]}")
        print(f"  Type: {parties["plaintiff"]["entity_type"]}")
    else:
        print("No plaintiff found")
    
    if parties["defendants"]:
        print(f"Defendants: {len(parties["defendants"])}")
        for i, d in enumerate(parties["defendants"]):
            print(f"  D{i+1}: {d["party_long"]} ({d["entity_type"]}")
    
    return parties

if __name__ == "__main__":
    if len(sys.argv) > 1:
        parse_md_file(sys.argv[1])
    else:
        # Demo mode
        print("Usage: python parse_md_file.py <markup_file.md>")
        print("\nDemo with extraction_sample.md:")
        parse_md_file("d:/dandy/Extracted/extraction_sample.md")

