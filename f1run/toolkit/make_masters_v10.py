# v10 (1 Dec 2026): Arial 12; hook 'exploring opportunities within the «Category» category, and we identified «Company» as a particularly interesting fit for a few reasons:'; bullets Your target audience / Market alignment / Market reference / Shared values / Formula 1 audience; close 'Would you be open to a brief conversation to explore how Formula 1 could support «Company»'s wider marketing and commercial objectives?'; sign-off Best, Rahul, Major Motorsport Projects – Global Sales, SPORTFIVE.
# Builds the four F1 Merge Master v9 docx files (B2B, B2B no reference, B2C, B2C no reference).
# Format matches the user's sent emails (13 Oct 2026 screenshot): Calibri 11, 1.5 line spacing,
# a blank line between every paragraph and bullet, bold designation in the hook, bold bullet labels,
# SPORTFIVE in bold in the signature. Merge fields match the Merge List column headers.
# Run with python3.13 (python-docx is installed there).
import os
from docx import Document
from docx.shared import Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

SCRATCH = os.path.dirname(os.path.abspath(__file__))

TEXT = {
    'opener': 'Reaching out from SPORTFIVE - the authorized agency managing brands sponsorships for '
              'Formula 1 teams working closely with Mercedes, McLaren, Williams & Audi to name a few.',
    'hook_a': 'A few of our Formula 1 clients are exploring an ',
    'hook_b': ', and ',
    'hook_c': ' was identified as a potential fit ',   # Fit_reason is a "due to ..." clause ending in a full stop
    'sig': ['Best,', 'Rahul', 'Major Motorsport Projects – Global Sales', 'SPORTFIVE'],
}
BULLETS = [('Your target audience: ', 'Target_audience'),
           ('Market alignment: ', 'Market_alignment'),
           ('Market reference: ', 'Market_reference'),
           ('Shared values: ', 'Shared_values'),
           ('Formula 1 audience: ', 'F1_Audience')]


def fmt(p):
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    return p


def add_field(paragraph, name, bold=False):
    """Append a MERGEFIELD showing «name» in Word; MERGEFORMAT keeps the placeholder's bold."""
    anchor = paragraph.add_run()
    fld = OxmlElement('w:fldSimple')
    fld.set(qn('w:instr'), f' MERGEFIELD {name} \\* MERGEFORMAT ')
    r = OxmlElement('w:r')
    if bold:
        rpr = OxmlElement('w:rPr')
        rpr.append(OxmlElement('w:b'))
        r.append(rpr)
    t = OxmlElement('w:t')
    t.text = f'«{name}»'
    r.append(t)
    fld.append(r)
    anchor._r.addnext(fld)
    anchor._r.getparent().remove(anchor._r)


def blank(doc):
    fmt(doc.add_paragraph())


def build(variant, with_reference):
    doc = Document()
    for st in ('Normal', 'List Bullet'):          # v9: Arial 12 everywhere
        style = doc.styles[st]
        style.font.name = 'Arial'
        style.font.size = Pt(12)
        rf = style.element.get_or_add_rPr().get_or_add_rFonts()
        for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'):
            rf.set(qn(a), 'Arial')
    p = fmt(doc.add_paragraph('Hi '))
    add_field(p, 'First_name')
    p.add_run(',')
    blank(doc)
    fmt(doc.add_paragraph(TEXT['opener']))
    blank(doc)
    p = fmt(doc.add_paragraph('A few of our Formula 1 clients are exploring opportunities within the '))
    add_field(p, 'Category')
    p.add_run(' category, and we identified ')
    add_field(p, 'Company')
    p.add_run(' as a particularly interesting fit for a few reasons:')
    for label, field in BULLETS:
        if field == 'Market_reference' and not with_reference:
            continue
        if field == 'F1_Audience' and variant == 'B2B':
            continue
        if field == 'Pipeline' and variant == 'B2C':
            continue
        blank(doc)
        p = fmt(doc.add_paragraph(style='List Bullet'))
        p.add_run(label).bold = True
        add_field(p, field)
    blank(doc)
    p = fmt(doc.add_paragraph('Would you be open to a brief conversation to explore how Formula 1 could support '))
    add_field(p, 'Company_possessive')
    p.add_run(' wider marketing and commercial objectives?')
    blank(doc)
    for line in TEXT['sig'][:3]:
        fmt(doc.add_paragraph(line))
    p = fmt(doc.add_paragraph())
    p.add_run(TEXT['sig'][3]).bold = True
    name = f'F1 Merge Master v10 - {variant}{"" if with_reference else " no reference"}.docx'
    doc.save(os.path.join(SCRATCH, name))
    return name


if __name__ == '__main__':
    for v in ('B2B', 'B2C'):
        for ref in (True, False):
            print('built', build(v, ref))
