# Builds the follow-up pack for "Public Companies Wave 1" and "F1 Private Sheet - Batch 1" (1 Dec 2026).
# Same structure as the first-email packs: one folder per batch, and in it one numbered pair per mail merge group
# (Word template next to its Excel merge list). The Word template = the follow-up text, then the first email quoted
# underneath (rebuilt from the v7 masters and the same merge values), so the client sees the first email when they scroll.
# Contacts and email fields come from the files saved when those packs were built (repo f1run/runs/wave1_15nov and
# private_batch1_16nov), processed with the same v7_assemble rules. Run from the scratchpad: python3.13 -I fu/build_fu.py
import json, glob, os, re, shutil, zipfile, collections, copy, sys, importlib.util
import openpyxl
from openpyxl.styles import Font, Alignment
from docx import Document
from docx.shared import Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

RUNS = '/home/user/rg42/f1run/runs'
TK = '/home/user/rg42/f1run/toolkit'
spec = importlib.util.spec_from_file_location('v7a', f'{TK}/v7_assemble.py'); v7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v7)
SUBJECT = v7.SUBJECT
FU_SUBJECT = 'RE: ' + SUBJECT
TITLE = 'FOLLOW-UPS - Wave 1 and Private Batch 1'
OUT = 'fu/pkg/' + TITLE
PACKS = [('Public Companies Wave 1', 'wave1_15nov'), ('F1 Private Sheet - Batch 1', 'private_batch1_16nov')]
ORDER = ['B2B', 'B2B no reference', 'B2C', 'B2C no reference']
FOLLOW = ['Hi {F},', '', 'Just wanted to check in on my previous email. Keen to hear your thoughts and understand whether Formula 1 could be of interest as part of your wider marketing and commercial strategy.',
          '', "Happy to arrange a quick call if it's something you'd be open to exploring.", '', 'Best,', 'Rahul']
COLS = v7.COLS + ['Follow-up status', 'Date done']


def fmt(p, spacing=1.5):
    p.paragraph_format.line_spacing = spacing; p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0)
    return p


def arial_run(r, size=12, bold=False):
    r.font.name = 'Arial'; r.font.size = Pt(size); r.bold = bold
    rpr = r._r.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
    if rf is None: rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'): rf.set(qn(a), 'Arial')
    return r


def field(paragraph, name, size=12, bold=False):
    """MERGEFIELD showing «name», in Arial."""
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), f' MERGEFIELD {name} \\* MERGEFORMAT ')
    r = OxmlElement('w:r'); rpr = OxmlElement('w:rPr'); rf = OxmlElement('w:rFonts')
    for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'): rf.set(qn(a), 'Arial')
    rpr.append(rf)
    if bold: rpr.append(OxmlElement('w:b'))
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), str(size * 2)); rpr.append(sz)
    r.append(rpr); t = OxmlElement('w:t'); t.text = f'«{name}»'; r.append(t); fld.append(r)
    paragraph._p.append(fld)


def top_border(p):
    ppr = p._p.get_or_add_pPr(); bdr = OxmlElement('w:pBdr'); top = OxmlElement('w:top')
    for k, v in (('w:val', 'single'), ('w:sz', '6'), ('w:space', '1'), ('w:color', 'B5C4DF')): top.set(qn(k), v)
    bdr.append(top); ppr.append(bdr)


def word_template(group, path):
    """Follow-up text on top, then the first email (v7 master for this group) quoted underneath."""
    doc = Document(f'{TK}/F1 Merge Master v7 - {group}.docx')
    body = doc.element.body
    first = body[0]
    new = []
    for line in FOLLOW:
        p = fmt(doc.add_paragraph())
        if line.startswith('Hi '):
            arial_run(p.add_run('Hi ')); field(p, 'First_name'); arial_run(p.add_run(','))
        elif line:
            arial_run(p.add_run(line))
        new.append(p)
    new.append(fmt(doc.add_paragraph()))
    sep = fmt(doc.add_paragraph(), 1.0); top_border(sep); new.append(sep)
    for lab, val in (('From:', ' Rahul'), ('To:', None), ('Subject:', ' ' + SUBJECT)):
        p = fmt(doc.add_paragraph(), 1.0)
        arial_run(p.add_run(lab), 11, True)
        if val is None:
            arial_run(p.add_run(' '), 11); field(p, 'Full_name', 11)
        else:
            arial_run(p.add_run(val), 11)
        new.append(p)
    new.append(fmt(doc.add_paragraph(), 1.0))
    for p in new: first.addprevious(p._p)
    doc.save(path)


def merge_list(path, lst):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Merge List'
    ws.append(COLS)
    for r in lst: ws.append(r + ['', ''])
    for c in ws[1]: c.font = Font(bold=True)
    for col, w in zip('ABCDEFGHIJKLMNOP', (14, 24, 30, 16, 34, 28, 52, 34, 60, 70, 60, 60, 60, 60, 46, 18)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = 'A2'
    wb.save(path)


shutil.rmtree('fu/pkg', ignore_errors=True); os.makedirs(OUT)
tpl_dir = 'fu/tpl'; shutil.rmtree(tpl_dir, ignore_errors=True); os.makedirs(tpl_dir)
for g in ORDER: word_template(g, f'{tpl_dir}/{g}.docx')

seen = {}; dups = []; summary = []; total = 0
for pack, d in PACKS:
    pdir = f'{OUT}/{pack} - follow-ups'; os.makedirs(pdir)
    for f in sorted(glob.glob(f'{RUNS}/{d}/b[0-9][0-9]_contacts.json')):          # Yesterday batches (y*) = Wave 1 people, followed up there
        tag = os.path.basename(f).split('_')[0]; label = f'Batch {int(tag[1:]):02d}'
        rows = json.load(open(f.replace('_contacts.json', '_rows.json')))
        rows = rows['rows'] if isinstance(rows, dict) else rows
        rows = [r for r in rows if not r.get('skip')]
        contacts = {}
        for r in json.load(open(f)).get('rows', []): contacts.setdefault(v7.norm(r['brand']), []).extend(r.get('people') or [])
        groups = collections.defaultdict(list); brands = set()
        for row in rows:                                   # same steps as v7_assemble.main
            row = copy.deepcopy(row); row['_list_name'] = row['brand']; row['brand'] = row.get('email_name') or row['brand']
            for fl in v7.FIELDS: row[fl] = v7.scrub(row.get(fl, ''), row['brand'], fl)
            ppl = [p for p in contacts.get(v7.norm(row['_list_name']), []) if p.get('email')][:4]
            g = v7.group_of(row)
            for p in ppl:
                k = p['email'].strip().lower()
                if k in seen: dups.append((p['email'], seen[k], f'{pack} {label}')); continue
                seen[k] = f'{pack} {label}'; brands.add(row['brand'])
                groups[g].append([v7.first_name(p.get('name')), p.get('name', ''), p.get('title', ''), p.get('role', ''), p['email'].strip(), row['brand'], FU_SUBJECT,
                                  row['designation'], row['fit_reason'], row['target_audience'], row['market_overlap'], row['shared_values'],
                                  row['market_reference'], row['f1_audience'] if g.startswith('B2C') else ''])
        n = sum(len(v) for v in groups.values())
        if not n: continue
        total += n
        bdir = f'{pdir}/{label} ({n} contacts)'; os.makedirs(bdir)
        gs = [g for g in ORDER if groups.get(g)]
        for i, g in enumerate(gs, 1):
            pre = f'{label} - Follow-up {i} of {len(gs)} - {g}'
            merge_list(f'{bdir}/{pre} - Merge list ({len(groups[g])} contacts).xlsx', groups[g])
            shutil.copy(f'{tpl_dir}/{g}.docx', f'{bdir}/{pre} - Word template.docx')
        summary.append((pack, label, f'{pack} - follow-ups/{label} ({n} contacts)', len(brands), n, '; '.join(f'{i}. {g} ({len(groups[g])})' for i, g in enumerate(gs, 1))))

# tracker
wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Follow-up batches'
ws.append(['Pack', 'Batch', 'Folder', 'Brands', 'Contacts', 'Mail merges in this batch (Word template + merge list, contacts)', 'First email sent? (tick)', 'Follow-up done? (tick)'])
for s in summary: ws.append(list(s) + ['', ''])
ws.append(['Total', '', '', sum(s[3] for s in summary), sum(s[4] for s in summary), '', '', ''])
ws.append([]); ws.append(['Note: each person is listed once. The 4 Yesterday batches of the Private Batch 1 tracker are the same people as in Wave 1, and some people were in both packs; they are in the Wave 1 lists only.'])
for c in ws[1]: c.font = Font(bold=True)
for col, w in zip('ABCDEFGH', (28, 12, 62, 9, 10, 52, 22, 22)): ws.column_dimensions[col].width = w
ws.freeze_panes = 'A2'
wb.save(f'{OUT}/02 Follow-up tracker.xlsx')
shutil.copy('fu/F1FollowUp_crlf.bas', f'{OUT}/01 Outlook macro - F1 follow-up in same thread.bas')

# guide
doc = Document()
st = doc.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(12)
rf = st.element.get_or_add_rPr().get_or_add_rFonts()
for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'): rf.set(qn(a), 'Arial')
def para(text, bold=False):
    p = fmt(doc.add_paragraph(), 1.15); r = p.add_run(text); r.bold = bold; p.paragraph_format.space_after = Pt(6); return p
para('How to send the follow-ups', True)
para(f'Same set-up as your first emails: one folder per batch, and in it a numbered Word template next to its Excel merge list. {total:,} people in {len(summary)} batches, in the same batch order as before. The follow-up text is exactly the one you gave me, in Arial 12. Everything runs on your own computer: nothing is uploaded and nothing connects to me.')
para('Each person gets ONE follow-up. The 4 "Yesterday" batches in your Private Batch 1 tracker are the same people as in Wave 1, and some people were in both packs, so they are only in the Wave 1 lists.')
para('Which way keeps it in the same email thread?', True)
para('Way A (the Outlook macro) replies to the email you already sent. It lands in the same thread for you and the client, and your first email sits underneath when they scroll down. Use Way A if you can.')
para('Way B (Word mail merge, as before) also puts your first email underneath, so the client sees it when they scroll down. But a Word mail merge always sends a NEW email, so some inboxes (Gmail especially) will show it as a separate conversation, even with "RE:" in the subject.')
para('WAY A (recommended): Outlook macro, same thread', True)
para('Works in classic Outlook for Windows, the Outlook you use for the Word mail merge.')
para('One-time setup (about 5 minutes):', True)
para('1. In Outlook: File > Options > Trust Center > Trust Center Settings > Macro Settings > choose "Notifications for all macros" > OK. Close Outlook and open it again.')
para('2. In Outlook press Alt+F11. In the window that opens: File > Import File > choose "01 Outlook macro - F1 follow-up in same thread.bas" from this zip. Close that window.')
para('For each batch:', True)
para('1. Wait at least 4 working days after the first email to that batch. The macro skips anyone emailed more recently.')
para('2. Open ALL the Merge list Excel files in that batch folder (1 to 3 files). Keep them open.')
para('3. In Outlook press Alt+F8, choose F1_FollowUp_InThread and click Run. If Outlook asks about macros, click Enable Macros.')
para('4. A box asks: YES = send now, NO = save in Drafts so you can check first.')
para('5. For each person it replies to your first email, adds the follow-up text and keeps the subject "RE: Exploring Formula 1 Team Partnership Opportunity". Your first email stays underneath.')
para('6. It writes what it did in the "Follow-up status" column of each Excel list and saves the lists.')
para('First time: choose NO for Batch 01. Open two or three of the drafts in Drafts and check them. Then press Alt+F8, choose F1_SendFollowUpDrafts and click Run to send them all.')
para('The macro skips, and writes why: people who already replied, emails that bounced, people who already got a follow-up, people emailed less than 4 working days ago, and anyone with no first email in your Sent Items.')
para('WAY B: Word mail merge, exactly like your first emails', True)
para('Use this if your company blocks macros, or for people the macro marked "Not found".')
para('1. Open the Word template, for example "Batch 01 - Follow-up 1 of 2 - B2B - Word template.docx".')
para('2. Mailings > Select Recipients > Use an Existing List > choose the Merge list with the same number next to it.')
para('3. Mailings > Finish & Merge > Send Email Messages. To: Email. Subject line: RE: Exploring Formula 1 Team Partnership Opportunity. Mail format: HTML. Click OK.')
para('4. Do the same for the next pair in the folder (2 of 2, and so on).')
para('Company rule kept: no more than 40 people per batch.', True)
doc.save(f'{OUT}/00 START HERE - How to send the follow-ups.docx')

zn = f'{TITLE}.zip'
if os.path.exists(zn): os.remove(zn)
with zipfile.ZipFile(zn, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, fs in os.walk('fu/pkg'):
        for f in sorted(fs):
            full = os.path.join(root, f); z.write(full, os.path.relpath(full, 'fu/pkg'))
print('batches', len(summary), 'people', total, 'duplicates skipped', len(dups), '| qc notes', len(v7.qc_log))
print('max per batch', max(s[4] for s in summary), '| zip', zn, os.path.getsize(zn))
print(collections.Counter(s[0] for s in summary), sum(s[4] for s in summary if s[0].startswith('Public')), sum(s[4] for s in summary if s[0].startswith('F1')))
