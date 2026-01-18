#!/usr/bin/env python3
"""
Multiple Defendants Extraction Script
Demonstrates parsing of cases with multiple defendants
"""

import re
import pandas as pd
from typing import List, Dict

class MultiDefendantExtractor:
    """
    Handles extraction of cases with multiple defendants
    """
    
    def __init__(self):
        self.corporate_keywords = ['INC', 'LLC', 'CORP', 'CORPORATION', 'LTD', 'LP', 'LLP']
    
    def extract_defendant_info(self, defendant_string: str, address_string: str) -> List[Dict]:
        """Parse multiple defendants from a single string"""
        # Clean and split defendants
        defendants_raw = [d.strip() for d in defendant_string.split(';')]
        
        # Handle addresses - may be single or multiple
        addresses_raw = [a.strip() for a in address_string.split(';')] if ';' in address_string else [address_string.strip()]
        
        defendants = []
        primary_address = addresses_raw[0] if addresses_raw else ""
        
        for i, defendant_raw in enumerate(defendants_raw):
            defendant = self._parse_single_defendant(defendant_raw)
            
            # Assign address
            if i < len(addresses_raw):
                defendant['address'] = addresses_raw[i]
            else:
                defendant['address'] = primary_address
                
            defendant['is_primary'] = (i == 0)
            defendants.append(defendant)
            
        return defendants
    
    def _parse_single_defendant(self, defendant: str) -> Dict:
        """Parse a single defendant entry"""
        result = {
            'name': defendant,
            'type': 'Individual',
            'title': '',
            'aliases': []
        }
        
        # Extract AKA/aliases
        if 'AKA' in defendant.upper():
            parts = re.split(r'\s+AKA\s+', defendant, flags=re.IGNORECASE)
            result['name'] = parts[0].strip()
            result['aliases'] = [p.strip() for p in parts[1:]]
        
        # Extract role/title in parentheses
        if '(' in defendant and ')' in defendant:
            name_part = defendant.split('(')[0].strip()
            title_part = defendant.split('(')[1].split(')')[0].strip()
            
            result['name'] = name_part
            result['title'] = title_part
        
        # Determine if corporate entity
        if any(keyword in result['name'].upper() for keyword in self.corporate_keywords):
            result['type'] = 'Corporation'
            result['title'] = ''
            
        return result

# Example usage
if __name__ == "__main__":
    extractor = MultiDefendantExtractor()
    
    # Test cases
    test_cases = [
        ("STEVEN QUINN AKA STEPHEN QUINN", "3836 OVERLAND AVE., LOS ANGELES"),
        ("MARIA GONZALEZ; CARLOS GONZALEZ (husband & wife)", "1456 VENICE BLVD., LOS ANGELES"),
        ("TECH STARTUP INC; JOHN SMITH (CEO); JANE DOE (CFO)", "789 BROADWAY, LOS ANGELES; 321 MAIN ST, PASADENA")
    ]
    
    for defendants, addresses in test_cases:
        print(f"\nDefendants: {defendants}")
        print(f"Addresses: {addresses}")
        print("Parsed:")
        
        result = extractor.extract_defendant_info(defendants, addresses)
        for i, d in enumerate(result):
            print(f"  {i+1}. {d['name']} ({d['type']}) - {d['address']}")
            if d['title']:
                print(f"     Title: {d['title']}")
            if d['aliases']:
                print(f"     Aliases: {d['aliases']}")
