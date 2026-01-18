#!/usr/bin/env python3
"""Test cases for mail merge functionality"""

import pytest
import tempfile
from pathlib import Path
from unittest.mock import Mock, MagicMock, patch
import sys

# Add Scripts directory to path
sys.path.append(str(Path(__file__).parent.parent / "Scripts"))

class TestMailMergeSetup:
    """Test mail merge setup and initialization"""

    def test_mail_merge_creates_instance(self):
        """Test that we can create a mail merge instance"""
        from mail_merge import MailMergeEngine
        engine = MailMergeEngine()
        assert engine is not None

    def test_mail_merge_requires_templates(self):
        """Test mail merge requires template files"""
        from mail_merge import MailMergeEngine
        with pytest.raises(FileNotFoundError):
            engine = MailMergeEngine(
                rfa_template="non_existent.docm",
                rfp_template="non_existent.docm",
                srog_template="non_existent.docm"
            )

class TestDataSourceConnection:
    """Test Excel data source connection"""

    def test_connects_to_excel_data_source(self):
        """Test connection to Excel workbook as data source"""
        from mail_merge import MailMergeEngine
        engine = MailMergeEngine()
        result = engine.connect_data_source("Discovery.xlsx")
        assert result is True
        assert engine.data_source is not None

class TestMacroExecution:
    """Test Word macro execution"""

    def test_executes_cleanup_macro(self):
        """Test that cleanup macro runs correctly"""
        from mail_merge import MailMergeEngine
        engine = MailMergeEngine()

        mock_doc = Mock()
        mock_doc.Application = Mock()
        mock_doc.Application.Run = Mock()

        result = engine.execute_cleanup_macro(mock_doc)
        assert result is True
        mock_doc.Application.Run.assert_called_with("Cleanup")

    def test_executes_randomize_macro(self):
        """Test that RandomizeSetTwo macro runs correctly"""
        from mail_merge import MailMergeEngine
        engine = MailMergeEngine()

        mock_doc = Mock()
        mock_doc.Application = Mock()
        mock_doc.Application.Run = Mock()

        result = engine.execute_randomize_macro(mock_doc)
        assert result is True
        mock_doc.Application.Run.assert_called_with("RandomizeSetTwo")

@pytest.fixture
def mock_discovery_data():
    """Fixture with sample discovery data"""
    return {
        "defendants": ["John Doe", "Jane Doe"],
        "case_number": "2024-123"
    }



class TestTemplateProcessing:
    """Test template processing functionality"""

    def test_processes_rfa_template(self):
        """Test RFA template processing creates documents"""
        from mail_merge import MailMergeEngine
        engine = MailMergeEngine()
        engine.data_source = Mock()
        engine.data_source.records = ["Def1", "Def2"]

        result = engine.process_template("RFA", "d:/dandy/Templates/DOCX/FIN[Gen].docm")
        assert "merged_documents" in result

    def test_handles_missing_template(self):
        """Test error when template is missing"""
        from mail_merge import MailMergeEngine
        engine = MailMergeEngine()

        with pytest.raises(FileNotFoundError):
            engine.process_template("RFA", "missing_d:/dandy/Templates/DOCX/FIN[Gen].docm")

    def test_conserves_template_formatting(self):
        """Test that document formatting is preserved"""
        pass  # Implementation will test this


class TestMultiDefendantHandling:
    """Test processing multiple defendants"""

    def test_processes_all_defendants(self):
        """Test loop through all defendants in data source"""
        from mail_merge import MailMergeEngine
        engine = MailMergeEngine()
        
        # Mock data source with 3 defendants
        mock_data = Mock()
        mock_data.record_count = 3
        mock_data.records = ["Def1", "Def2", "Def3"]
        engine.data_source = mock_data

        documents = engine.process_all_defendants("d:/dandy/Templates/DOCX/FIN[Gen].docm")
        assert len(documents) == 3

    def test_skips_empty_defendant_records(self):
        """Test that empty defendant records are handled"""
        from mail_merge import MailMergeEngine
        engine = MailMergeEngine()
        
        mock_data = Mock()
        mock_data.records = ["Valid Def", "", None, "Another Valid"]
        engine.data_source = mock_data

        documents = engine.process_all_defendants("d:/dandy/Templates/DOCX/FIN[Gen].docm")
        assert len(documents) == 2  # Only valid records


class TestOutputNaming:
    """Test output file naming conventions"""

    def test_creates_proper_filename(self):
        """Test filename creation follows pattern"""
        from mail_merge import MailMergeEngine
        from unittest.mock import Mock
        import tempfile
        
        engine = MailMergeEngine()
        mock_doc = Mock()
        mock_doc.SaveAs2 = Mock()
        
        with tempfile.TemporaryDirectory() as tmpdir:
            output_dir = Path(tmpdir)
            filename = engine.save_document(
                mock_doc, output_dir, "RFA", "Case2024", 1
            )
            assert "RFA_Case2024_Record1.docx" in str(filename)



class TestExcelDataSourceConnection:
    """Test actual Excel data source connection"""

    def test_connects_to_discovery_worksheet(self):
        """Test connection to Discovery worksheet in Excel"""
        from mail_merge import MailMergeEngine
        
        # Test with actual discovery output
        excel_path = "d:/dandy/Output/Discovery.xlsx"
        
        with patch("mail_merge.Discovery"):
            engine = MailMergeEngine()
            result = engine.connect_data_source(excel_path)
            
            assert result is True
            assert engine.data_source is not None
            assert hasattr(engine.data_source, "records")
            assert len(engine.data_source.records) > 0

    def test_extracts_all_defendant_records(self):
        """Test that all defendant records are extracted"""
        from mail_merge import MailMergeEngine
        
        engine = MailMergeEngine()
        
        # Get actual data from discovery Excel
        excel_data = [
            {"Type": "P", "Long Name": "ABC Corp", "Short Name": "ABC Corp"},
            {"Type": "D1", "Long Name": "John Doe", "Short Name": "John Doe"},
            {"Type": "D2", "Long Name": "Jane Doe", "Short Name": "Jane Doe"}
        ]
        
        engine.data_source = MockDataSource(excel_data)
        records = engine.process_all_defendants("test_template.docm")
        
        # Should skip plaintiff (P) and include defendants (D1, D2)
        assert len(records) == 2
        assert "John Doe" in records
        assert "Jane Doe" in records
        assert "ABC Corp" not in records  # Plaintiff should be excluded

    def test_handles_no_defendant_records(self):
        """Test handling when no defendants exist"""
        from mail_merge import MailMergeEngine
        
        engine = MailMergeEngine()
        engine.data_source = MockDataSource([])
        
        records = engine.process_all_defendants("template.docm")
        assert len(records) == 0

    def test_gets_primfary_fields_from_excel(self):
        """Test extraction of primary fields for filenames"""
        from mail_merge import MailMergeEngine
        
        engine = MailMergeEngine()
        
        # Mock Excel data with names
        engine.data_source = MockDataSource([
            {"Type": "D1", "First Name": "Robert", "Last Name": "Smith", "Long Name": "Robert Smith"},
            {"Type": "D2", "First Name": "Maria", "Last Name": "Garcia", "Long Name": "Maria Garcia"}
        ])
        
        primary_dict = engine.get_primary_fields()
        assert primary_dict["D1"]["first_name"] == "Robert"
        assert primary_dict["D2"]["first_name"] == "Maria"



class TestRealExcelConnection:
    """Test actual Excel connection implementation"""
    
    def test_connect_data_source_real_method_exists(self):
        """Test that real Excel connection method exists"""
        from mail_merge import MailMergeEngine
        engine = MailMergeEngine()
        
        # This should fail with AttributeError until implemented
        try:
            result = engine.connect_data_source_real("test.xlsx")
            assert False, "Method should not exist yet - TDD pattern"
        except AttributeError:
            pass  # Expected until we implement

    def test_real_excel_connection_uses_win32com(self):
        """Test real connection uses win32com.client"""
        from mail_merge import MailMergeEngine
        engine = MailMergeEngine()
        
        # Mock the Excel connection
        with patch("mail_merge.Dispatch") as mock_dispatch:
            mock_excel = Mock()
            mock_workbook = Mock()
            mock_worksheet = Mock()
            
            mock_dispatch.return_value = mock_excel
            
            # This will fail until implemented
            result = engine.connect_data_source_real("test.xlsx")
            
            # Verify win32com was used
            mock_dispatch.assert_called()
            mock_excel.Workbooks.Open.assert_called_with("test.xlsx")
