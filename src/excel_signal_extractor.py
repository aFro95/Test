import pandas as pd
import re
import os

class ExcelSignalExtractor:

    # Regex universal, case-insensitive, păstrează forma originală
    SIGNAL_REGEX = r"\b((?:[Vv]bx|[Vv]nx|[Vv]xx|[Vv]xt|[Cc]bx|[Cc]xx|[Cc]nx)_[A-Za-z0-9_]+)\b"

    def __init__(self, folder_path: str):
        self.folder_path = folder_path

    def extract_all(self):
        excel_files = [
            f for f in os.listdir(self.folder_path)
            if f.lower().endswith((".xlsx", ".xls", ".xlsm"))
        ]

        if not excel_files:
            raise FileNotFoundError("Nu există fișiere Excel în folderul /data")

        all_tests = []

        for file in excel_files:
            full_path = os.path.join(self.folder_path, file)
            print(f"Procesăm: {file}")

            # 1. Detectăm automat sheet-ul cu cele mai multe semnale
            xls = pd.ExcelFile(full_path)
            best_sheet = None
            best_count = 0

            for sheet in xls.sheet_names:
                try:
                    df_tmp = pd.read_excel(full_path, sheet_name=sheet, header=None)
                except:
                    continue

                text = df_tmp.astype(str).to_string()
                count = len(re.findall(self.SIGNAL_REGEX, text))

                if count > best_count:
                    best_count = count
                    best_sheet = sheet

            if best_sheet is None:
                print(f"⚠ Nu am găsit semnale în {file}, îl ignorăm.")
                continue

            print(f"Sheet selectat automat: {best_sheet}")

            # 2. Citim sheet-ul selectat
            df = pd.read_excel(full_path, sheet_name=best_sheet, header=None)

            # 3. Parcurgem fiecare rând → un test per rând
            for idx in range(df.shape[0]):
                row = df.iloc[idx]

                # ID-ul testului = prima coloană
                test_id = str(row.iloc[0]).strip()

                # ignorăm rândurile fără ID
                if not test_id or test_id.lower() == "nan":
                    continue

                # 4. Extragem semnalele din TOT rândul (fix pentru NaN)
                row_text = " ".join([str(x) for x in row.tolist() if str(x).lower() != "nan"])

                signals = sorted(set(re.findall(self.SIGNAL_REGEX, row_text)))

                all_tests.append({
                    "id": test_id,
                    "signals": signals,
                    "sheet": best_sheet
                })

        return all_tests
