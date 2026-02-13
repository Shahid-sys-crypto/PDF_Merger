import os
from PyPDF2 import PdfMerger

def get_pdf_order():
    pdf_list=input("enter the pdf file names in the desired order (coma-seperated):").split(",")
    return [pdf.strip() for pdf in pdf_list]

def validate_file(pdf_list):
    for pdf in pdf_list:
        if not os.path.exists(pdf):
            print(f"error: {pdf} does not exist.")
            return False
    return True

def merge_pdfs(pdf_list,output_file):
    merger=PdfMerger()
    for pdf in pdf_list:
        merger.append(pdf)
    merger.write(output_file)
    merger.close()
    print(f"merged pdf saved as {output_file}")

def main():
    print("welcome to the pdf merger tool!")
    pdf_list=get_pdf_order()
    if validate_file(pdf_list):
        output_file=input("enter the output file name (e.g., merged..pdf):")
        merge_pdfs(pdf_list,output_file)

if __name__=="__main__":
    main()
