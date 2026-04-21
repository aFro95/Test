import os

class LabGenerator:

    def __init__(self, output_folder: str):
        self.output_folder = output_folder
        os.makedirs(output_folder, exist_ok=True)

    def generate_files(self, tests):
        for test in tests:
            file_id = test["id"]
            path = os.path.join(self.output_folder, f"{file_id}.lab")

            with open(path, "w", encoding="utf-8") as f:
                f.write(f"# Test ID: {file_id}\n")
                f.write(f"# Extracted from sheet: {test['sheet']}\n\n")

                f.write("## SIGNALS\n")
                for sig in test["signals"]:
                    f.write(sig + "\n")

        print("Fișiere .lab generate cu succes.")
