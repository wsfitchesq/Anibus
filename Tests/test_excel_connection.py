#!/usr/bin/env python3
"""Test cases for Excel data source connection in mail merge"""

import pytest
import tempfile
import pandas as pd
from pathlib import Path
from unittest.mock import Mock, patch, MagicMock
import sys

# Add Scripts directory to path
sys.path.append(str(Path(__file__).parent.parent / "Scripts"))

class MockDiscoveryDataSource:
    """Mock data source to simulate Excel Discovery worksheet"""
    def __init__(self, data):
        self.records = data
        self.record_count = len(data)

    def get_defendant_records(self):
        """Get only defendant records (Type starts with D)"""
        return [record for record in self.records
               if record.get("Type", "").startswith("D")]

class TestExcelDataSourceConnection:
    """Test Excel data source functions"""

    def test_excel_connection_reads_discovery_worksheet(self):
        """Test that we can read the Discovery worksheet from Excel"""
        from mail_merge import MailMergeEngine

        # Create test Excel file
        from tempfile import TemporaryDirectory, NamedTemporaryFile
        with TemporaryDirectory() as tmpdir:
            excel_path = Path(tmpdir) / "test_discovery.xlsx"

            # Create test data DataFrame
            test_data = pd.DataFrame({
                "Type": ["P", "D1", "D2"],
                "Long Name": ["ABC LLC", "John Smith", "Jane Doe"],
                "First Name": ["", "John", "Jane"],
                "Last Name": ["", "Smith", "Doe"],
                "Entity Type": ["LLC", "Individual", "Individual"]
            })

            test_data.to_excel(excel_path, sheet_name="Discovery", index=False)

            # Connect to data source
            engine = MailMergeEngine()
            result = engine.connect_data_source(excel_path)

            assert result is True
            assert engine.data_source is not None

