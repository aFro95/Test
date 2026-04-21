from excel_signal_extractor import ExcelSignalExtractor
from lab_generator import LabGenerator

if __name__ == "__main__":
    extractor = ExcelSignalExtractor("../data")
    tests = extractor.extract_all()

    generator = LabGenerator("../output")
    generator.generate_files(tests)
