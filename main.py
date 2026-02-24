from pypdf import PdfWriter
from pathlib import Path

files = []

merger = PdfWriter()

directory = Path.cwd()# set directory path

for file in directory.iterdir(): 
    if file.is_file() and Path(file).suffix.lower() == '.pdf':
        files.append(file)

for pdf in files:
    merger.append(pdf)

merger.write("merger.pdf")
merger.close()
print(files)