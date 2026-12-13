"""Typeset the three-column table from claims.csv after running the checker."""
import csv
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor

here = Path(__file__).resolve().parent
with (here.parent/'values'/'claims.csv').open() as f:
    rows = list(csv.DictReader(f))
assert [int(r['n']) for r in rows] == list(range(1,31))
width = 466
c = Canvas(str(here/'values.pdf'),pagesize=(width,156),invariant=True)
c.setTitle("Sharp constants for n = 1 to 30")
ink, sea = '#122d3f', '#00685e'
for group in range(3):
    left = 159*group
    c.setLineWidth(.6)
    c.setStrokeColor(HexColor(ink))
    for height in (155,137,1):
        c.line(left,height,left+148,height)
    c.setFillColor(HexColor(ink))
    c.setFont("Times-Italic",11.4)
    for offset, title in ((15,'n'),(44,'k'),(107,'U')):
        c.drawRightString(left+offset,142.5,title)
    c.setFont("Times-Italic",8)
    c.drawString(left+107.6,140,'n')
    for j in range(10):
        row = rows[10*group+j]
        row['upper'] = '0.'+str(int(row['rounded_C'][2:7])+1)
        y = 124.8-13.15*j
        for offset, key in [(15,'n'),(44,'k'),(125,'upper')]:
            c.setFillColor(HexColor(sea if key=='n' else ink))
            c.setFont("Times-Bold" if key=='n' else "Times-Roman",11.15)
            c.drawRightString(left+offset,y,row[key])
c.showPage()
c.save()
