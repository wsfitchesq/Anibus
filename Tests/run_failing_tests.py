#!/usr/bin/env python3
"""Run only the failing tests to focus TDD implementation."""

import unittest
import sys
import os

# Add the Scripts directory to the path so we can import parse_parties
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'Scripts'))

from test_parse_parties import TestParsePartyName, TestCompleteIntegration

if __name__ == '__main__':
    suite = unittest.TestSuite()

    # Add failing tests from TestParsePartyName
    failing_tests_parse = [
        'test_individual_with_suffix_jr',
        'test_individual_with_suffix_sr',
        'test_individual_with_suffix_iii',
        'test_trust_as_trustee',
        'test_limited_company_ltd',
        'test_corporation_corporation',
        'test_corporation_corp'
    ]

    for test_name in failing_tests_parse:
        suite.addTest(TestParsePartyName(test_name))

    # Add failing test from TestCompleteIntegration
    suite.addTest(TestCompleteIntegration('test_complex_case_integration'))

    # Run the failing tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print(f"\nFailing tests count: {len(result.failures)}")
    for test, traceback in result.failures:
        print(f"- {test}")