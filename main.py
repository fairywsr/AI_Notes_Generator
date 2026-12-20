from documentReader import read_pdf, read_txt
from aiGenerator import generate_summary
import json
from aiGenerator import generate_summary, generate_mcqs


# # PDF file read
# pdf_text = read_pdf("documents/sample.pdf")

# print("PDF CONTENT:")
# print(pdf_text)


# # TXT file read
# txt_text = read_txt("documents/sample.txt")

# print("\nTXT CONTENT:")
# print(txt_text)


# Read TXT document
txt_text = read_txt("documents/sample.txt")


# Generate AI Summary
summary = generate_summary(txt_text)


# Display Summary
print("\n===== AI GENERATED SUMMARY =====\n")

print(summary)

# generate mcqs 
mcqs = generate_mcqs(txt_text)

# display mcqs
print("\n===== GENERATED MCQS =====\n")
print(json.dumps(mcqs, indent=4))

