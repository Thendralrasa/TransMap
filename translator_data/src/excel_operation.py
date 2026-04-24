from evaluation import load_pipeline, predict_codeword
from openpyxl import load_workbook, Workbook

def process_excel(
    input_path=r"D:\TransMap\translator_excelsheets\sample_input.xlsx",output_path=r"D:\TransMap\translator_excelsheets\sample_output.xlsx"):
    # Load the trained classifier
    classifier = load_pipeline()

    # Load the input Excel file
    wb = load_workbook(input_path)
    ws = wb.active

    # Create a new workbook for output
    output_wb = Workbook()
    output_ws = output_wb.active

    # Iterate through all cells in the sheet
    for row in ws.iter_rows():
        for cell in row:
            if cell.value:  # if the cell has text
                sentence = str(cell.value).lower()
                codeword = predict_codeword(sentence, classifier)
                # Write the codeword in the same cell position in output sheet
                output_ws[cell.coordinate] = codeword

    # Save the output Excel file
    output_wb.save(output_path)
    print(f"Predictions saved to {output_path}")

if __name__ == "__main__":
    process_excel(
        r"D:\TransMap\translator_excelsheets\sample_input.xlsx",
        r"D:\TransMap\translator_excelsheets\sample_output.xlsx"
        )
