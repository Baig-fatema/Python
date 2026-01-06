#merging the pdf file into single pdf using the pypdf
import pypdf
import os
# os.mkdir("pypdf")
files=os.listdir("pypdf")
print(files)
merger=pypdf.PdfWriter()
for i in files:
    merger.append(i)
merger.write("merged-pdf.pdf")
merger.close()    
