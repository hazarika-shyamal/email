import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

# === CONFIG ===
csv_file = "phd_thesis_master.csv"      # your CSV file
pdf_file = "output.pdf"    # output PDF

# === READ CSV ===
df = pd.read_csv(csv_file)

# Keep only the relevant columns
columns_to_keep = ["Thesis Title", "Upload Date", "University"]
df = df[columns_to_keep]

# === CREATE PDF ===
doc = SimpleDocTemplate(pdf_file, pagesize=A4)
elements = []

styles = getSampleStyleSheet()
normal_style = styles["Normal"]

elements.append(Paragraph("Thesis List", styles['Heading1']))
elements.append(Spacer(1, 12))

# Convert DataFrame to list of lists, wrapping long text
data = []
# Header row
data.append([Paragraph(str(col), styles['Heading4']) for col in df.columns])

# Data rows
for _, row in df.iterrows():
    data.append([Paragraph(str(cell), normal_style) for cell in row])

# Create table with column widths
table = Table(data, colWidths=[250, 80, 120], repeatRows=1)  # adjust widths

table.setStyle(TableStyle([
    ("BACKGROUND", (0,0), (-1,0), colors.gray),
    ("TEXTCOLOR", (0,0), (-1,0), colors.whitesmoke),
    ("ALIGN", (0,0), (-1,-1), "LEFT"),
    ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
    ("FONTSIZE", (0,0), (-1,0), 12),
    ("BOTTOMPADDING", (0,0), (-1,0), 8),
    ("GRID", (0,0), (-1,-1), 0.5, colors.black),
]))

elements.append(table)
doc.build(elements)

print(f"PDF saved as {pdf_file}")
