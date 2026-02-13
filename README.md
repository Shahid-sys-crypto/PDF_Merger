# 📄 PDF Merger Tool

A simple Python command-line tool to merge multiple PDF files into one using the PyPDF2 library.

---

## 🚀 Features

- Merge multiple PDFs in a custom order
- Validates file existence before merging
- Simple and beginner-friendly
- Lightweight script

---

## 🛠️ Requirements

- Python 3.x
- PyPDF2 library

Install the required library:

```bash
pip install PyPDF2
📂 Project Structure
pdf_merger.py
README.md
▶️ How to Run
Place your PDF files in the same directory as pdf_merger.py.

Run the script:

python pdf_merger.py
Enter the PDF file names in the desired order (comma-separated):

file1.pdf, file2.pdf, file3.pdf
Enter the output file name:

merged.pdf
The merged file will be saved in the same folder.

🧠 How It Works
get_pdf_order()
Takes input of PDF names.

Splits them using commas.

Removes extra spaces.

validate_file(pdf_list)
Checks if each file exists.

Stops the program if any file is missing.

merge_pdfs(pdf_list, output_file)
Creates a PdfMerger object.

Appends each PDF file.

Writes the merged output file.

main()
Controls the complete program flow.

⚠️ Error Handling
If a file does not exist:

error: filename.pdf does not exist.
The merging process stops automatically.

📌 Example
Input:

a.pdf, b.pdf, c.pdf
Output:

merged pdf saved as merged.pdf
