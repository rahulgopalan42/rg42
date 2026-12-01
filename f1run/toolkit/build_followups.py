# Builds the follow-up pack for "Public Companies Wave 1" and "F1 Private Sheet - Batch 1" (1 Dec 2026).
# Contacts come from the per-batch files saved when those packs were built (repo f1run/runs/wave1_15nov and private_batch1_16nov).
# Run from the scratchpad: python3.13 -I fu/build_fu.py
import json, glob, os, re, shutil, zipfile, collections
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
from docx import Document
from docx.shared import Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

RUNS = '/home/user/rg42/f1run/runs'
SUBJECT = 'Exploring Formula 1 Team Partnership Opportunity'
FU_SUBJECT = 'RE: ' + SUBJECT
TITLE = 'FOLLOW-UPS - Wave 1 and Private Batch 1'
OUT = 'fu/pkg/' + TITLE
PACKS = [('Public Companies Wave 1', 'wave1_15nov'), ('F1 Private Sheet - Batch 1', 'private_batch1_16nov')]
BODY = ['Hi {first},', '', 'Just wanted to check in on my previous email. Keen to hear your thoughts and understand whether Formula 1 could be of interest as part of your wider marketing and commercial strategy.',
        '', "Happy to arrange a quick call if it's something you'd be open to exploring.", '', 'Best,', 'Rahul']
COLS = ['First_name', 'Full_name', 'Title', 'Email', 'Company', 'Subject', 'Follow-up status', 'Date done']


def first_name(full):                       # same rule as the first emails' merge lists
    full = (full or '').strip()
    return full.split()[0] if full else 'there'


def arial(doc):
    st = doc.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(12)
    rf = st.element.get_or_add_rPr().get_or_add_rFonts()
    for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'): rf.set(qn(a), 'Arial')


def fmt(p, spacing=1.5):
    p.paragraph_format.line_spacing = spacing; p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0)
    return p


def add_field(paragraph, name):
    anchor = paragraph.add_run()
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), f' MERGEFIELD {name} \\* MERGEFORMAT ')
    r = OxmlElement('w:r'); t = OxmlElement('w:t'); t.text = f'«{name}»'; r.append(t); fld.append(r)
    anchor._r.addnext(fld); anchor._r.getparent().remove(anchor._r)


def word_template(path):
    doc = Document(); arial(doc)
    for line in BODY:
        if line.startswith('Hi '):
            p = fmt(doc.add_paragraph('Hi ')); add_field(p, 'First_name'); p.add_run(',')
        else:
            fmt(doc.add_paragraph(line))
    doc.save(path)


def merge_list(path, people):
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Follow-up list'
    ws.append(COLS)
    for p in people: ws.append([p['first'], p['name'], p['title'], p['email'], p['company'], FU_SUBJECT, '', ''])
    for c in ws[1]: c.font = Font(bold=True)
    for col, w in zip('ABCDEFGH', (14, 24, 40, 36, 28, 52, 46, 18)): ws.column_dimensions[col].width = w
    ws.freeze_panes = 'A2'
    wb.save(path)


shutil.rmtree('fu/pkg', ignore_errors=True); os.makedirs(OUT)
seen = {}; dups = []; summary = []; total = 0
for pack, d in PACKS:
    pdir = f'{OUT}/{pack} - follow-ups'; os.makedirs(pdir)
    files = sorted(glob.glob(f'{RUNS}/{d}/b*_contacts.json')) + sorted(glob.glob(f'{RUNS}/{d}/y*_contacts.json'))
    for f in files:
        tag = os.path.basename(f).split('_')[0]
        label = f"Batch {int(tag[1:]):02d}" if tag[0] == 'b' else f"Yesterday Batch {int(tag[1:]):02d}"
        people = []
        for row in json.load(open(f))['rows']:
            for p in row['people']:
                em = (p.get('email') or '').strip()
                if not em: continue
                k = em.lower()
                if k in seen: dups.append((em, seen[k], f'{pack} {label}')); continue
                seen[k] = f'{pack} {label}'
                people.append({'first': first_name(p.get('name')), 'name': p.get('name') or '', 'title': p.get('title') or '', 'email': em, 'company': row['brand']})
        if not people: continue
        n = len(people); total += n
        bdir = f'{pdir}/{label} ({n} contacts)'; os.makedirs(bdir)
        merge_list(f'{bdir}/{label} - Follow-up list ({n} contacts).xlsx', people)
        word_template(f'{bdir}/{label} - Follow-up Word template.docx')
        summary.append((pack, label, f'{pack} - follow-ups/{label} ({n} contacts)', len({p['company'] for p in people}), n))

# tracker
wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Follow-up batches'
ws.append(['Pack', 'Batch', 'Folder', 'Brands', 'Contacts', 'First email sent? (tick)', 'Follow-up done? (tick)'])
for s in summary: ws.append(list(s) + ['', ''])
ws.append(['Total', '', '', sum(s[3] for s in summary), sum(s[4] for s in summary), '', ''])
ws.append([]); ws.append(['Note: each person is listed once. The 4 Yesterday batches of the Private Batch 1 tracker are the same 131 people as in Wave 1, and 12 more were in both packs; they are in the Wave 1 lists only.'])
for c in ws[1]: c.font = Font(bold=True)
for col, w in zip('ABCDEFG', (28, 20, 62, 9, 10, 22, 22)): ws.column_dimensions[col].width = w
ws.freeze_panes = 'A2'
wb.save(f'{OUT}/02 Follow-up tracker.xlsx')

shutil.copy('fu/F1FollowUp_crlf.bas', f'{OUT}/01 Outlook macro - F1 follow-up in same thread.bas')

# guide
doc = Document(); arial(doc)
def para(text, bold=False):
    p = fmt(doc.add_paragraph(), 1.15); r = p.add_run(text); r.bold = bold; p.paragraph_format.space_after = Pt(6); return p
para('How to send the follow-ups', True)
para(f'Every batch folder has the follow-up list (Excel) and the Word template, the same way as your first emails. The follow-up text is exactly the one you gave me. {total:,} people in {len(summary)} batches, in the same batch order as before.')
para('Each person gets ONE follow-up. The 4 "Yesterday" batches in your Private Batch 1 tracker are the same 131 people as in Wave 1, and 12 more people were in both packs, so they appear once, in the Wave 1 lists. That is why the Private Batch 1 lists hold fewer people than its tracker.')
para('IMPORTANT: which way keeps it in the same email thread', True)
para('A Word mail merge always sends a NEW email. It cannot reply to your first email, so Gmail and many company inboxes will show it as a separate email, even with "RE:" in the subject.')
para('The only way to keep the follow-up in the SAME thread is to reply to the email you already sent. Way A below does that for you, from the same Excel list, one batch at a time. Use Way A if you can.')
para('WAY A (recommended): same thread, using the Outlook macro', True)
para('This works in classic Outlook for Windows (the Outlook you use for the Word mail merge).')
para('One-time setup (about 5 minutes):', True)
para('1. In Outlook: File > Options > Trust Center > Trust Center Settings > Macro Settings > choose "Notifications for all macros" > OK. Close Outlook and open it again.')
para('2. In Outlook press Alt+F11. In the window that opens: File > Import File > choose "01 Outlook macro - F1 follow-up in same thread.bas" from this zip. Close that window.')
para('For each batch:', True)
para('1. Wait at least 4 working days after the first email to that batch. The macro skips anyone emailed more recently.')
para('2. Open that batch\'s Excel list, for example "Batch 01 - Follow-up list (39 contacts).xlsx". Keep it open.')
para('3. In Outlook press Alt+F8, choose F1_FollowUp_InThread and click Run. If Outlook asks about macros, click Enable Macros.')
para('4. A box asks: YES = send now, NO = save in Drafts so you can check first.')
para('5. It replies to your first email for each person, adds the follow-up text (Arial 12) and keeps the subject "RE: Exploring Formula 1 Team Partnership Opportunity". Your first email stays quoted underneath.')
para('6. It writes what it did in the "Follow-up status" column of the Excel list and saves the list.')
para('First time: choose NO for Batch 01. Open two or three of the drafts in Drafts and check them. Then press Alt+F8, choose F1_SendFollowUpDrafts and click Run to send them all.')
para('The macro skips, and writes why: people who already replied, emails that bounced, people who already got a follow-up, people emailed less than 4 working days ago, and anyone with no first email in your Sent Items.')
para('WAY B (backup): Word mail merge, like your first emails', True)
para('Use this only if your company blocks macros, or for people the macro marked "Not found". The follow-up may show as a new email for some people.')
para('1. Open the batch\'s "Follow-up Word template.docx".')
para('2. Mailings > Select Recipients > Use an Existing List > choose the same batch\'s "Follow-up list" Excel file.')
para('3. Mailings > Finish & Merge > Send Email Messages. To: Email. Subject line: RE: Exploring Formula 1 Team Partnership Opportunity. Mail format: HTML. Click OK.')
para('Company rule kept: no more than 40 people per batch.', True)
doc.save(f'{OUT}/00 START HERE - How to send the follow-ups.docx')

zn = f'{TITLE}.zip'
if os.path.exists(zn): os.remove(zn)
with zipfile.ZipFile(zn, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, fs in os.walk('fu/pkg'):
        for f in sorted(fs):
            full = os.path.join(root, f); z.write(full, os.path.relpath(full, 'fu/pkg'))
print('batches', len(summary), 'people', total, 'duplicates skipped', len(dups), dups[:5])
print('max per batch', max(s[4] for s in summary), '| zip', zn, os.path.getsize(zn))
print(collections.Counter(s[0] for s in summary))
