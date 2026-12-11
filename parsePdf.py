import pdfplumber

with pdfplumber.open("pdf/ul-1026605245380-20251027155815.pdf") as pdf:
    for page in pdf.pages:
        tables = page.extract_tables()
        for table in tables:
            for row in table:
                print(row)