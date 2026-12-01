# Follow-up pack (Mac, Word mail merge) for "Public Companies Wave 1" and "F1 Private Sheet - Batch 1" (1 Dec 2026).
# One folder per batch with ONE Word template next to ONE Excel merge list (the follow-up text is the same for every brand).
# Template = exactly the user's follow-up text, in the same format as the first emails those brands got (v7 master: Calibri 12,
# 1.5 line spacing, a blank line between paragraphs). Contacts = the people who got the first email (repo runs), once each.
# Run from the scratchpad: python3.13 -I fu/build_fu_mac.py
import json, glob, os, shutil, zipfile, importlib.util
import openpyxl
from openpyxl.styles import Font
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt

RUNS = '/home/user/rg42/f1run/runs'; TK = '/home/user/rg42/f1run/toolkit'
spec = importlib.util.spec_from_file_location('v7a', f'{TK}/v7_assemble.py'); v7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v7)
SUBJ = 'RE: Exploring Formula 1 Team Partnership Opportunity'
TITLE = 'FOLLOW-UPS - Wave 1 and Private Batch 1'
OUT = 'fu/pkg/' + TITLE
PACKS = [('Public Companies Wave 1', 'wave1_15nov'), ('F1 Private Sheet - Batch 1', 'private_batch1_16nov')]
TEXT = ['Hi {F},', '', 'Just wanted to check in on my previous email. Keen to hear your thoughts and understand whether Formula 1 could be of interest as part of your wider marketing and commercial strategy.',
        '', "Happy to arrange a quick call if it's something you'd be open to exploring.", '', 'Best,', 'Rahul']


def template(path):
    doc = Document(f'{TK}/F1 Merge Master v7 - B2B.docx')           # same styles as the first email (Calibri 12, 1.5 spacing)
    body = doc.element.body
    for el in list(body):
        if el.tag != qn('w:sectPr'): body.remove(el)
    for line in TEXT:
        p = doc.add_paragraph(); f = p.paragraph_format; f.line_spacing = 1.5; f.space_before = Pt(0); f.space_after = Pt(0)
        if line.startswith('Hi '):
            p.add_run('Hi ')
            fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), ' MERGEFIELD First_name \\* MERGEFORMAT ')
            r = OxmlElement('w:r'); t = OxmlElement('w:t'); t.text = '«First_name»'; r.append(t); fld.append(r); p._p.append(fld)
            p.add_run(',')
        elif line:
            p.add_run(line)
    doc.save(path)


shutil.rmtree('fu/pkg', ignore_errors=True); os.makedirs(OUT)
template('fu/followup_template.docx')
seen = set(); summary = []; total = 0
for pack, d in PACKS:
    pdir = f'{OUT}/{pack}'; os.makedirs(pdir)
    for f in sorted(glob.glob(f'{RUNS}/{d}/b[0-9][0-9]_contacts.json')):     # Yesterday batches = Wave 1 people, done there
        label = f"Batch {int(os.path.basename(f)[1:3]):02d}"
        ppl = []
        for row in json.load(open(f))['rows']:
            for p in [p for p in row['people'] if p.get('email')][:4]:        # same 4-per-brand rule as the first merge lists
                k = p['email'].strip().lower()
                if k in seen: continue
                seen.add(k); ppl.append([v7.first_name(p.get('name')), p.get('name', ''), p.get('title', ''), p['email'].strip(), row['brand'], SUBJ])
        if not ppl: continue
        n = len(ppl); total += n
        bdir = f'{pdir}/{label} ({n} contacts)'; os.makedirs(bdir)
        wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Merge List'
        ws.append(['First_name', 'Full_name', 'Title', 'Email', 'Company', 'Subject'])
        for r in ppl: ws.append(r)
        for c in ws[1]: c.font = Font(bold=True)
        for col, w in zip('ABCDEF', (14, 24, 40, 36, 28, 52)): ws.column_dimensions[col].width = w
        wb.save(f'{bdir}/{label} - Follow-up merge list ({n} contacts).xlsx')
        shutil.copy('fu/followup_template.docx', f'{bdir}/{label} - Follow-up Word template.docx')
        summary.append((pack, label, n, len({r[4] for r in ppl})))

wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Follow-up batches'
ws.append(['Pack', 'Batch', 'Brands', 'Contacts', 'Follow-up sent? (tick)'])
for s in summary: ws.append([s[0], s[1], s[3], s[2], ''])
ws.append(['Total', '', sum(s[3] for s in summary), total, ''])
for c in ws[1]: c.font = Font(bold=True)
for col, w in zip('ABCDE', (28, 12, 9, 10, 22)): ws.column_dimensions[col].width = w
wb.save(f'{OUT}/00 Follow-up tracker.xlsx')

doc = Document(); st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(12)
for i, t in enumerate(['How to send the follow-ups (Mac, Word mail merge)',
          'Same as your first emails. Each batch folder has 1 Word template and 1 Excel list.',
          '1. Open the batch\'s Follow-up Word template.',
          '2. Mailings > Select Recipients > Use an Existing List > choose the Follow-up merge list in the same folder.',
          '3. Mailings > Finish & Merge > Merge to Email.',
          '4. To: Email.   Subject: RE: Exploring Formula 1 Team Partnership Opportunity.   Send as: HTML.   Click Mail Merge to Outbox.',
          '5. Tick the batch in "00 Follow-up tracker.xlsx". Next batch.',
          'Send each batch about 4 working days after its first email. Skip anyone who already replied (delete their row from the list first).']):
    p = doc.add_paragraph(); r = p.add_run(t); r.bold = (i == 0); p.paragraph_format.space_after = Pt(8)
doc.save(f'{OUT}/00 START HERE.docx')

zn = f'{TITLE}.zip'
if os.path.exists(zn): os.remove(zn)
with zipfile.ZipFile(zn, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, fs in os.walk('fu/pkg'):
        for fn in sorted(fs):
            full = os.path.join(root, fn); z.write(full, os.path.relpath(full, 'fu/pkg'))
print('batches', len(summary), 'people', total, 'max', max(s[2] for s in summary), 'zip', os.path.getsize(zn))
