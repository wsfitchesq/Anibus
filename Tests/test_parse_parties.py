#!/usr/bin/env python3
"""
Test suite for party name parsing functionality using TDD approach.
All tests should initially fail, then be made to pass through implementation.
"""

import unittest
import sys
import os

# Add the Scripts directory to the path so we can import parse_parties
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'Scripts'))

from parse_parties import parse_party_name, extract_parties_from_md, create_table_format


class TestParsePartyName(unittest.TestCase):
    """Test the parse_party_name function with various input types."""

    def test_individual_simple(self):
        """Test parsing simple individual name."""
        result = parse_party_name("John Smith")
        expected = {
            'party_long': 'John Smith',
            'party_short': 'John Smith',
            'first_name': 'John',
            'last_name': 'Smith',
            'is_entity': False,
            'entity_type': 'Individual'
        }
        self.assertEqual(result, expected)

    def test_individual_with_middle_name(self):
        """Test parsing individual with middle name."""
        result = parse_party_name("John Michael Smith")
        expected = {
            'party_long': 'John Michael Smith',
            'party_short': 'John Smith',
            'first_name': 'John',
            'last_name': 'Smith',
            'is_entity': False,
            'entity_type': 'Individual'
        }
        self.assertEqual(result, expected)

    def test_individual_with_suffix_jr(self):
        """Test parsing individual with Jr. suffix."""
        result = parse_party_name("John Smith Jr.")
        expected = {
            'party_long': 'John Smith Jr.',
            'party_short': 'John Smith Jr.',
            'first_name': 'John',
            'last_name': 'Smith Jr.',
            'is_entity': False,
            'entity_type': 'Individual'
        }
        self.assertEqual(result, expected)

    def test_individual_with_suffix_sr(self):
        """Test parsing individual with Sr. suffix."""
        result = parse_party_name("John Smith Sr.")
        expected = {
            'party_long': 'John Smith Sr.',
            'party_short': 'John Smith Sr.',
            'first_name': 'John',
            'last_name': 'Smith Sr.',
            'is_entity': False,
            'entity_type': 'Individual'
        }
        self.assertEqual(result, expected)

    def test_individual_with_suffix_iii(self):
        """Test parsing individual with III suffix."""
        result = parse_party_name("John Smith III")
        expected = {
            'party_long': 'John Smith III',
            'party_short': 'John Smith III',
            'first_name': 'John',
            'last_name': 'Smith III',
            'is_entity': False,
            'entity_type': 'Individual'
        }
        self.assertEqual(result, expected)

    def test_llc_simple(self):
        """Test parsing simple LLC."""
        result = parse_party_name("ABC Properties LLC")
        expected = {
            'party_long': 'ABC Properties LLC',
            'party_short': 'ABC Properties LLC',
            'first_name': '',
            'last_name': '',
            'is_entity': True,
            'entity_type': 'LLC'
        }
        self.assertEqual(result, expected)

    def test_llc_with_periods(self):
        """Test parsing LLC with periods (L.L.C.)."""
        result = parse_party_name("ABC Properties L.L.C.")
        expected = {
            'party_long': 'ABC Properties L.L.C.',
            'party_short': 'ABC Properties L.L.C.',
            'first_name': '',
            'last_name': '',
            'is_entity': True,
            'entity_type': 'LLC'
        }
        self.assertEqual(result, expected)

    def test_corporation_inc(self):
        """Test parsing corporation with Inc."""
        result = parse_party_name("Acme Construction Inc")
        expected = {
            'party_long': 'Acme Construction Inc',
            'party_short': 'Acme Construction Inc',
            'first_name': '',
            'last_name': '',
            'is_entity': True,
            'entity_type': 'Corporation'
        }
        self.assertEqual(result, expected)

    def test_corporation_corporation(self):
        """Test parsing corporation with full word."""
        result = parse_party_name("Acme Construction Corporation")
        expected = {
            'party_long': 'Acme Construction Corporation',
            'party_short': 'Acme Construction Corporation',
            'first_name': '',
            'last_name': '',
            'is_entity': True,
            'entity_type': 'Corporation'
        }
        self.assertEqual(result, expected)

    def test_corporation_corp(self):
        """Test parsing corporation with Corp."""
        result = parse_party_name("Acme Construction Corp")
        expected = {
            'party_long': 'Acme Construction Corp',
            'party_short': 'Acme Construction Corp',
            'first_name': '',
            'last_name': '',
            'is_entity': True,
            'entity_type': 'Corporation'
        }
        self.assertEqual(result, expected)

    def test_trust_simple(self):
        """Test parsing simple trust."""
        result = parse_party_name("Robert Smith Family Trust")
        expected = {
            'party_long': 'Robert Smith Family Trust',
            'party_short': 'Robert Smith Family Trust',
            'first_name': '',
            'last_name': '',
            'is_entity': True,
            'entity_type': 'Trust'
        }
        self.assertEqual(result, expected)

    def test_trust_as_trustee(self):
        """Test parsing trust with 'as Trustee' - the key failing case."""
        result = parse_party_name("Robert Smith as Trustee of the Robert Smith Family Trust")
        expected = {
            'party_long': 'Robert Smith as Trustee of the Robert Smith Family Trust',
            'party_short': 'Robert Smith as Trus',  # Note the 20-char limit
            'first_name': '',
            'last_name': '',
            'is_entity': True,
            'entity_type': 'Trust'
        }
        self.assertEqual(result, expected)

    def test_limited_partnership(self):
        """Test parsing limited partnership."""
        result = parse_party_name("Property Investors LP")
        expected = {
            'party_long': 'Property Investors LP',
            'party_short': 'Property Investors LP',
            'first_name': '',
            'last_name': '',
            'is_entity': True,
            'entity_type': 'LP'
        }
        self.assertEqual(result, expected)

    def test_limited_company_ltd(self):
        """Test parsing limited company."""
        result = parse_party_name("British Company Ltd")
        expected = {
            'party_long': 'British Company Ltd',
            'party_short': 'British Company Ltd',
            'first_name': '',
            'last_name': '',
            'is_entity': True,
            'entity_type': 'Ltd'
        }
        self.assertEqual(result, expected)

    def test_company_co(self):
        """Test parsing company with Co."""
        result = parse_party_name("Smith & Sons Co")
        expected = {
            'party_long': 'Smith & Sons Co',
            'party_short': 'Smith & Sons Co',
            'first_name': '',
            'last_name': '',
            'is_entity': True,
            'entity_type': 'Other'
        }
        self.assertEqual(result, expected)

    def test_hyphenated_last_name(self):
        """Test parsing individual with hyphenated last name."""
        result = parse_party_name("Mary Jane Smith-Johnson")
        expected = {
            'party_long': 'Mary Jane Smith-Johnson',
            'party_short': 'Mary Smith-Johnson',
            'first_name': 'Mary',
            'last_name': 'Smith-Johnson',
            'is_entity': False,
            'entity_type': 'Individual'
        }
        self.assertEqual(result, expected)

    def test_with_title_mr(self):
        """Test parsing individual with Mr. title."""
        result = parse_party_name("Mr. John Smith")
        expected = {
            'party_long': 'Mr. John Smith',
            'party_short': 'John Smith',
            'first_name': 'John',
            'last_name': 'Smith',
            'is_entity': False,
            'entity_type': 'Individual'
        }
        self.assertEqual(result, expected)

    def test_with_title_mrs(self):
        """Test parsing individual with Mrs. title."""
        result = parse_party_name("Mrs. Jane Smith")
        expected = {
            'party_long': 'Mrs. Jane Smith',
            'party_short': 'Jane Smith',
            'first_name': 'Jane',
            'last_name': 'Smith',
            'is_entity': False,
            'entity_type': 'Individual'
        }
        self.assertEqual(result, expected)

    def test_with_title_dr(self):
        """Test parsing individual with Dr. title."""
        result = parse_party_name("Dr. Jane Smith")
        expected = {
            'party_long': 'Dr. Jane Smith',
            'party_short': 'Jane Smith',
            'first_name': 'Jane',
            'last_name': 'Smith',
            'is_entity': False,
            'entity_type': 'Individual'
        }
        self.assertEqual(result, expected)

    def test_single_name(self):
        """Test parsing single name (edge case)."""
        result = parse_party_name("Madonna")
        expected = {
            'party_long': 'Madonna',
            'party_short': 'Madonna',
            'first_name': 'Madonna',
            'last_name': '',
            'is_entity': False,
            'entity_type': 'Individual'
        }
        self.assertEqual(result, expected)

    def test_whitespace_handling(self):
        """Test handling of leading/trailing whitespace."""
        result = parse_party_name("  John Smith  ")
        expected = {
            'party_long': 'John Smith',
            'party_short': 'John Smith',
            'first_name': 'John',
            'last_name': 'Smith',
            'is_entity': False,
            'entity_type': 'Individual'
        }
        self.assertEqual(result, expected)


class TestExtractPartiesFromMD(unittest.TestCase):
    """Test the extract_parties_from_md function."""

    def test_single_plaintiff_single_defendant(self):
        """Test extraction with single plaintiff and defendant."""
        md_content = '''### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "John Smith"

### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "Jane Doe"'''

        result = extract_parties_from_md(md_content)

        self.assertIsNotNone(result['plaintiff'])
        self.assertEqual(len(result['defendants']), 1)
        self.assertEqual(result['plaintiff']['party_long'], 'John Smith')
        self.assertEqual(result['defendants'][0]['party_long'], 'Jane Doe')

    def test_multiple_defendants_semicolon(self):
        """Test extraction with multiple defendants separated by semicolon."""
        md_content = '''### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "Robert Smith"

### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "John Doe; Jane Doe; ABC LLC"'''

        result = extract_parties_from_md(md_content)

        self.assertIsNotNone(result['plaintiff'])
        self.assertEqual(len(result['defendants']), 3)
        self.assertEqual(result['defendants'][0]['party_long'], 'John Doe')
        self.assertEqual(result['defendants'][1]['party_long'], 'Jane Doe')
        self.assertEqual(result['defendants'][2]['party_long'], 'ABC LLC')
        self.assertTrue(result['defendants'][2]['is_entity'])

    def test_trust_plaintiff_multiple_defendants(self):
        """Test extraction with trust as plaintiff."""
        md_content = '''### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "Robert Smith as Trustee of the Robert Smith Family Trust"

### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "John Doe; Jane Doe"'''

        result = extract_parties_from_md(md_content)

        self.assertIsNotNone(result['plaintiff'])
        self.assertTrue(result['plaintiff']['is_entity'])
        self.assertEqual(result['plaintiff']['entity_type'], 'Trust')
        self.assertEqual(result['plaintiff']['party_long'],
                        'Robert Smith as Trustee of the Robert Smith Family Trust')
        self.assertEqual(len(result['defendants']), 2)

    def test_only_defendants_no_plaintiff(self):
        """Test extraction with only defendants, no plaintiff."""
        md_content = '''### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "John Doe; Jane Doe"'''

        result = extract_parties_from_md(md_content)

        self.assertIsNone(result['plaintiff'])
        self.assertEqual(len(result['defendants']), 2)

    def test_only_plaintiff_no_defendants(self):
        """Test extraction with only plaintiff, no defendants."""
        md_content = '''### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "John Smith"'''

        result = extract_parties_from_md(md_content)

        self.assertIsNotNone(result['plaintiff'])
        self.assertEqual(len(result['defendants']), 0)

    def test_empty_fields(self):
        """Test extraction with empty fields."""
        md_content = '''### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** ""

### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** ""'''

        result = extract_parties_from_md(md_content)

        self.assertIsNone(result['plaintiff'])
        self.assertEqual(len(result['defendants']), 0)


class TestCreateTableFormat(unittest.TestCase):
    """Test the create_table_format function for CSV output."""

    def test_simple_parties_table_format(self):
        """Test table format with simple parties."""
        parties_data = {
            'plaintiff': {
                'party_long': 'John Smith',
                'party_short': 'John Smith',
                'first_name': 'John',
                'last_name': 'Smith',
                'is_entity': False,
                'entity_type': 'Individual'
            },
            'defendants': [
                {
                    'party_long': 'Jane Doe',
                    'party_short': 'Jane Doe',
                    'first_name': 'Jane',
                    'last_name': 'Doe',
                    'is_entity': False,
                    'entity_type': 'Individual'
                }
            ]
        }

        result = create_table_format(parties_data)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0][0], 'P')  # Plaintiff type
        self.assertEqual(result[1][0], 'D1')  # Defendant 1 type

        # Check CSV headers format
        # Type,Long Name,Short Name,First Name,Last Name,Entity Type,Is Entity
        self.assertEqual(result[0][1], 'John Smith')  # Long name
        self.assertEqual(result[0][2], 'John Smith')  # Short name
        self.assertEqual(result[0][3], 'John')        # First name
        self.assertEqual(result[0][4], 'Smith')       # Last name
        self.assertEqual(result[0][5], 'Individual')  # Entity type
        self.assertEqual(result[0][6], 'N')           # Is Entity (N for No)

    def test_entity_parties_table_format(self):
        """Test table format with entity parties."""
        parties_data = {
            'plaintiff': {
                'party_long': 'Robert Smith as Trustee of the Robert Smith Family Trust',
                'party_short': 'Robert Smith as Trus',
                'first_name': '',
                'last_name': '',
                'is_entity': True,
                'entity_type': 'Trust'
            },
            'defendants': [
                {
                    'party_long': 'ABC Properties LLC',
                    'party_short': 'ABC Properties LLC',
                    'first_name': '',
                    'last_name': '',
                    'is_entity': True,
                    'entity_type': 'LLC'
                }
            ]
        }

        result = create_table_format(parties_data)

        self.assertEqual(len(result), 2)

        # Check plaintiff row
        self.assertEqual(result[0][0], 'P')
        self.assertEqual(result[0][1], 'Robert Smith as Trustee of the Robert Smith Family Trust')
        self.assertEqual(result[0][2], 'Robert Smith as Trus')  # 20-char limit
        self.assertEqual(result[0][3], '')
        self.assertEqual(result[0][4], '')
        self.assertEqual(result[0][5], 'Trust')
        self.assertEqual(result[0][6], 'Y')

        # Check defendant row
        self.assertEqual(result[1][0], 'D1')
        self.assertEqual(result[1][1], 'ABC Properties LLC')
        self.assertEqual(result[1][2], 'ABC Properties LLC')
        self.assertEqual(result[1][3], '')
        self.assertEqual(result[1][4], '')
        self.assertEqual(result[1][5], 'LLC')
        self.assertEqual(result[1][6], 'Y')

    def test_multiple_defendants_table_format(self):
        """Test table format with multiple defendants."""
        parties_data = {
            'plaintiff': {
                'party_long': 'John Smith',
                'party_short': 'John Smith',
                'first_name': 'John',
                'last_name': 'Smith',
                'is_entity': False,
                'entity_type': 'Individual'
            },
            'defendants': [
                {
                    'party_long': 'Jane Doe',
                    'party_short': 'Jane Doe',
                    'first_name': 'Jane',
                    'last_name': 'Doe',
                    'is_entity': False,
                    'entity_type': 'Individual'
                },
                {
                    'party_long': 'ABC LLC',
                    'party_short': 'ABC LLC',
                    'first_name': '',
                    'last_name': '',
                    'is_entity': True,
                    'entity_type': 'LLC'
                },
                {
                    'party_long': 'Robert Smith Family Trust',
                    'party_short': 'Robert Smith Family',
                    'first_name': '',
                    'last_name': '',
                    'is_entity': True,
                    'entity_type': 'Trust'
                }
            ]
        }

        result = create_table_format(parties_data)

        self.assertEqual(len(result), 4)  # 1 plaintiff + 3 defendants

        # Check defendant numbering
        self.assertEqual(result[1][0], 'D1')
        self.assertEqual(result[2][0], 'D2')
        self.assertEqual(result[3][0], 'D3')

        # Check different entity types
        self.assertEqual(result[1][6], 'N')  # Individual
        self.assertEqual(result[2][6], 'Y')  # LLC
        self.assertEqual(result[3][6], 'Y')  # Trust

    def test_no_plaintiff_table_format(self):
        """Test table format with no plaintiff."""
        parties_data = {
            'plaintiff': None,
            'defendants': [
                {
                    'party_long': 'Jane Doe',
                    'party_short': 'Jane Doe',
                    'first_name': 'Jane',
                    'last_name': 'Doe',
                    'is_entity': False,
                    'entity_type': 'Individual'
                }
            ]
        }

        result = create_table_format(parties_data)

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0][0], 'D1')

    def test_no_parties_table_format(self):
        """Test table format with no parties at all."""
        parties_data = {
            'plaintiff': None,
            'defendants': []
        }

        result = create_table_format(parties_data)

        self.assertEqual(len(result), 0)


class TestCompleteIntegration(unittest.TestCase):
    """Integration tests for the complete workflow."""

    def test_complex_case_integration(self):
        """Test complete workflow with complex case from reference."""
        md_content = '''### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "Robert Smith as Trustee of the Robert Smith Family Trust"

### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "John Smith Jr.; Jane Doe; ABC LLC"'''

        # Extract parties
        parties = extract_parties_from_md(md_content)

        # Create table format
        table_rows = create_table_format(parties)

        # Verify plaintiff
        self.assertEqual(parties['plaintiff']['entity_type'], 'Trust')

        # Verify defendants
        self.assertEqual(len(parties['defendants']), 3)
        self.assertEqual(parties['defendants'][0]['party_long'], 'John Smith Jr.')
        self.assertEqual(parties['defendants'][0]['last_name'], 'Smith Jr.')
        self.assertTrue(parties['defendants'][2]['is_entity'])
        self.assertEqual(parties['defendants'][2]['entity_type'], 'LLC')

        # Verify CSV format
        self.assertEqual(len(table_rows), 4)  # 1 plaintiff + 3 defendants
        self.assertEqual(table_rows[0][0], 'P')
        self.assertEqual(table_rows[1][0], 'D1')
        self.assertEqual(table_rows[2][0], 'D2')
        self.assertEqual(table_rows[3][0], 'D3')

    def test_csv_headers_match_excel(self):
        """Verify CSV output format matches Excel requirements."""
        md_content = '''### FIELD: PLAINTIFF (name each)
- **Cell:** ALL!Plaintiff_Pled
- **Value:** "John Smith"

### FIELD: against Defendant (name each)
- **Cell:** ALL!Defendant_Pled
- **Value:** "Jane Doe"'''

        parties = extract_parties_from_md(md_content)
        table_rows = create_table_format(parties)

        # Expected headers: Type,Long Name,Short Name,First Name,Last Name,Entity Type,Is Entity
        # Check first row (plaintiff)
        self.assertEqual(table_rows[0][0], 'P')           # Type
        self.assertEqual(table_rows[0][1], 'John Smith')  # Long Name
        self.assertEqual(table_rows[0][2], 'John Smith')  # Short Name
        self.assertEqual(table_rows[0][3], 'John')        # First Name
        self.assertEqual(table_rows[0][4], 'Smith')       # Last Name
        self.assertEqual(table_rows[0][5], 'Individual')  # Entity Type
        self.assertEqual(table_rows[0][6], 'N')           # Is Entity


if __name__ == '__main__':
    # Run with verbose output
    unittest.main(verbosity=2)