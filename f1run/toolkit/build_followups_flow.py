# Follow-up pack, SAME-THREAD version for a Mac with company Microsoft 365 email (Legacy Outlook no longer connects).
# Sends through a Power Automate flow that replies to each first email, so the follow-up lands in the same thread with the
# first email underneath. Contents: START HERE guide (build once, test, run per batch), copy-paste values (.txt),
# one Excel per batch (a "Copy this" cell with the batch's emails + the contact list), tracker, and the follow-up text
# for the manual fallback. Contacts = the people who got the first email (repo runs), once each, 4 per brand as in the merge.
# Run from the scratchpad: python3.13 -I fu/build_fu_flow.py
import json, glob, os, shutil, sys, zipfile, importlib.util
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor
sys.path.insert(0, "fu"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import flow_values as FV

RUNS = '/home/user/rg42/f1run/runs'; TK = '/home/user/rg42/f1run/toolkit'
spec = importlib.util.spec_from_file_location('v7a', f'{TK}/v7_assemble.py'); v7 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v7)
TITLE = 'FOLLOW-UPS - Same thread (Mac)'
OUT = 'fu/pkg2/' + TITLE
PACKS = [('Public Companies Wave 1', 'wave1_15nov'), ('F1 Private Sheet - Batch 1', 'private_batch1_16nov')]
TEXT = ['Hi [Name],', '', 'Just wanted to check in on my previous email. Keen to hear your thoughts and understand whether Formula 1 could be of interest as part of your wider marketing and commercial strategy.',
        '', "Happy to arrange a quick call if it's something you'd be open to exploring.", '', 'Best,', 'Rahul']
for k, v in FV.V.items(): assert FV.check(v) == 'ok', k

shutil.rmtree('fu/pkg2', ignore_errors=True); os.makedirs(OUT)

# ---------- batch files ----------
seen = set(); summary = []; total = 0
for pack, d in PACKS:
    pdir = f'{OUT}/{pack}'; os.makedirs(pdir)
    for f in sorted(glob.glob(f'{RUNS}/{d}/b[0-9][0-9]_contacts.json')):
        label = f"Batch {int(os.path.basename(f)[1:3]):02d}"
        ppl = []
        for row in json.load(open(f))['rows']:
            for p in [p for p in row['people'] if p.get('email')][:4]:
                k = p['email'].strip().lower()
                if k in seen: continue
                seen.add(k); ppl.append([v7.first_name(p.get('name')), p.get('name', ''), p.get('title', ''), p['email'].strip(), row['brand']])
        if not ppl: continue
        n = len(ppl); total += n
        wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Copy this'
        ws['A1'] = f'{pack} - {label}: {n} people. Click cell A3, press Cmd+C, then paste it into the "Emails" box when you run the flow.'
        ws['A1'].font = Font(bold=True)
        ws['A3'] = '; '.join(r[3] for r in ppl)
        ws['A3'].alignment = Alignment(wrap_text=True, vertical='top'); ws['A3'].fill = PatternFill('solid', fgColor='FFF2CC')
        ws.column_dimensions['A'].width = 150; ws.row_dimensions[3].height = 15 * (1 + len(ws['A3'].value) // 140)
        ws2 = wb.create_sheet('Contacts')
        ws2.append(['First_name', 'Full_name', 'Title', 'Email', 'Company'])
        for r in ppl: ws2.append(r)
        for c in ws2[1]: c.font = Font(bold=True)
        for col, w in zip('ABCDE', (14, 24, 40, 36, 28)): ws2.column_dimensions[col].width = w
        wb.save(f'{pdir}/{label} ({n} contacts).xlsx')
        summary.append((pack, label, n, len({r[4] for r in ppl})))

wb = openpyxl.Workbook(); ws = wb.active; ws.title = 'Follow-up batches'
ws.append(['Pack', 'Batch', 'Brands', 'Contacts', 'Date run', 'Notes'])
for s in summary: ws.append([s[0], s[1], s[3], s[2], '', ''])
ws.append(['Total', '', sum(s[3] for s in summary), total, '', ''])
for c in ws[1]: c.font = Font(bold=True)
for col, w in zip('ABCDEF', (28, 12, 9, 10, 14, 40)): ws.column_dimensions[col].width = w
wb.save(f'{OUT}/00 Follow-up tracker.xlsx')

# ---------- follow-up text for the manual way (same look as the first emails: Calibri 12, 1.5 spacing) ----------
doc = Document(f'{TK}/F1 Merge Master v7 - B2B.docx'); body = doc.element.body
for el in list(body):
    if el.tag != qn('w:sectPr'): body.remove(el)
for line in TEXT:
    p = doc.add_paragraph(); fm = p.paragraph_format; fm.line_spacing = 1.5; fm.space_before = Pt(0); fm.space_after = Pt(0)
    if line: p.add_run(line)
doc.save(f'{OUT}/Follow-up text (only for the manual way).docx')

# ---------- copy-paste values ----------
LABEL = {
    '1': 'Step A3  Clean list  > From', '2': 'Step A3  Clean list  > left box  (right box: true)',
    '3': 'Step A4  Apply to each  > Select an output from previous steps',
    '4': 'Step A5  Sent to them  > Search Query', '5': 'Step A6  F1 emails sent  > From',
    '6': 'Step A6  F1 emails sent  > left box  (right box: true)', '7': 'Step A7  Their emails  > Search Query',
    '8': 'Step A8  Real replies  > From', '9': 'Step A8  Real replies  > left box  (right box: false)',
    '10': 'Step A9  OK to send  > left box  (right box: true)', '11': 'Step A10  First name  > Inputs',
    '12': 'Step A11  Make reply  > URI', '13': 'Step A12  New body  > Inputs', '14': 'Step A13  Fill reply  > URI',
    '15': 'Step A13  Fill reply  > Body', '16': 'Step A14  Send reply  > URI',
    'B1': 'Plan B  Reply to email (V3)  > Message Id', 'B2': 'Plan B  Reply to email (V3)  > To', 'B3': 'Plan B  Reply to email (V3)  > Body',
}
with open(f'{OUT}/00 Copy-paste values for the flow.txt', 'w', newline='\n') as fh:
    fh.write('F1 Follow-up flow: values to paste. Each one goes into the "fx" (expression) box of the step named.\n'
             'Copy everything on the line under the label (it is one long line).\n\n')
    for k, v in FV.V.items():
        fh.write(f'[{k}] {LABEL[k]}\n{v}\n\n')

# ---------- START HERE guide ----------
doc = Document(); st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')


def P(t='', bold=False, size=None, after=6, color=None):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    if t:
        r = p.add_run(t); r.bold = bold
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = RGBColor.from_string(color)
    return p


def rich(parts, after=4, indent=0.0):
    """parts: list of (text, bold)."""
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(after)
    if indent: p.paragraph_format.left_indent = Pt(indent)
    for t, b in parts:
        r = p.add_run(t); r.bold = b
    return p


def box(key):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(8); p.paragraph_format.left_indent = Pt(18)
    pPr = p._p.get_or_add_pPr(); shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), 'EDEDED'); pPr.append(shd)
    r = p.add_run(f'[{key}]  '); r.bold = True; r.font.size = Pt(8)
    r = p.add_run(FV.V[key]); r.font.name = 'Menlo'; r.font.size = Pt(8)
    r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Menlo')


def step(n, parts, keys=()):
    rich([(f'{n}  ', True)] + parts, after=3)
    for k in keys: box(k)


P('Follow-ups in the same email thread (Mac, company email)', bold=True, size=16, after=4)
P('The follow-up is sent as a real Reply to your first email. The client sees it in the same thread and can scroll down to the first email. Your exact text, Calibri 12, same look as the first emails.', after=10)

P('Why not Word mail merge or Legacy Outlook?', bold=True, size=12, after=2)
P('Word mail merge always starts a new email, so it can never join the old thread. Legacy Outlook no longer connects to company Microsoft 365 email: Microsoft switched off the connection it used in October 2026. So we use Power Automate. It is Microsoft\'s own automation tool and comes with most company Microsoft 365 accounts. It runs in your browser, so there is nothing to install, and you do not upload any files. You only paste email addresses.', after=10)

P('Step 0. Check you have it (1 minute)', bold=True, size=13, after=3)
step('0.1', [('In Safari or Chrome go to ', False), ('make.powerautomate.com', True), (' and sign in with your work email.', False)])
step('0.2', [('If you see ', False), ('+ Create', True), (' on the left, carry on to Part A. If it says you have no access, or your company blocks it, go to Part E at the end (the manual way, still in the same thread).', False)])
P(after=4)

P('Part A. Build the flow once (about 20 minutes)', bold=True, size=13, after=3)
P('Two rules for every step:', bold=True, after=2)
rich([('1. Rename the step first. ', True), ('Click the step, click its title at the top of the side panel, and type the name exactly as written (for example Clean list). The later steps look for these names.', False)], indent=12)
rich([('2. Grey boxes go in as an expression. ', True), ('Click in the field, click the small fx icon (or type / and choose Insert expression), paste the grey text, then click Add. The same values are in "00 Copy-paste values for the flow.txt" if copying from here is awkward.', False)], indent=12, after=8)

step('A1', [('Click ', False), ('+ Create', True), (' > ', False), ('Instant cloud flow', True), ('. Name it ', False), ('F1 Follow-up', True), (', choose ', False), ('Manually trigger a flow', True), (', click ', False), ('Create', True), ('.', False)])
step('A2', [('Click the ', False), ('Manually trigger a flow', True), (' box. Click ', False), ('Add an input', True), (' > ', False), ('Text', True), (' and name it ', False), ('Emails', True), ('. Click ', False), ('Add an input', True), (' > ', False), ('Text', True), (' again and name it ', False), ('Test email or NO', True), ('.', False)])
step('A3', [('Click ', False), ('+', True), (' under the trigger > ', False), ('Add an action', True), (' > search ', False), ('Filter array', True), ('. Rename it ', False), ('Clean list', True), ('. From: paste [1]. In the filter row: left box [2], middle ', False), ('is equal to', True), (', right box: expression ', False), ('true', True), ('.', False)], ['1', '2'])
step('A4', [('Click ', False), ('+', True), (' > search ', False), ('Apply to each', True), (' (it may be called For each). In "Select an output from previous steps" paste [3]. Then open its ', False), ('Settings', True), (': turn ', False), ('Concurrency control', True), (' On and set ', False), ('Degree of parallelism', True), (' to ', False), ('1', True), (' (one email at a time).', False)], ['3'])
P('Steps A5 to A9 go INSIDE the Apply to each box (use the + inside it).', bold=True, color='C00000', after=4)
step('A5', [('Add ', False), ('Get emails (V3)', True), (' (Office 365 Outlook). If it asks you to sign in, use your work email. Rename it ', False), ('Sent to them', True), ('. Folder: ', False), ('Sent Items', True), ('. Open ', False), ('Advanced parameters', True), (' (or Show all): Search Query = [4], Top = ', False), ('25', True), ('.', False)], ['4'])
step('A6', [('Add ', False), ('Filter array', True), ('. Rename it ', False), ('F1 emails sent', True), ('. From: [5]. Left box [6], ', False), ('is equal to', True), (', right box: expression ', False), ('true', True), ('.', False)], ['5', '6'])
step('A7', [('Add ', False), ('Get emails (V3)', True), ('. Rename it ', False), ('Their emails', True), ('. Folder: ', False), ('Inbox', True), ('. Search Query = [7], Top = ', False), ('25', True), ('.', False)], ['7'])
step('A8', [('Add ', False), ('Filter array', True), ('. Rename it ', False), ('Real replies', True), ('. From: [8]. Left box [9], ', False), ('is equal to', True), (', right box: expression ', False), ('false', True), ('.', False)], ['8', '9'])
step('A9', [('Add ', False), ('Condition', True), ('. Rename it ', False), ('OK to send', True), ('. Left box [10], ', False), ('is equal to', True), (', right box: expression ', False), ('true', True), ('.', False)], ['10'])
P('Steps A10 to A15 go under TRUE of the OK to send condition. Leave FALSE empty.', bold=True, color='C00000', after=4)
step('A10', [('Add ', False), ('Compose', True), ('. Rename it ', False), ('First name', True), ('. Inputs: [11].', False)], ['11'])
step('A11', [('Add ', False), ('Send an HTTP request', True), (': pick the one with the Outlook icon (Office 365 Outlook). Rename it ', False), ('Make reply', True), ('. URI: [12]. Method: ', False), ('POST', True), ('. Body: type ', False), ('{}', True), ('.', False)], ['12'])
step('A12', [('Add ', False), ('Compose', True), ('. Rename it ', False), ('New body', True), ('. Inputs: [13].', False)], ['13'])
step('A13', [('Add ', False), ('Send an HTTP request', True), (' (Office 365 Outlook). Rename it ', False), ('Fill reply', True), ('. URI: [14]. Method: ', False), ('PATCH', True), ('. Body: [15].', False)], ['14', '15'])
step('A14', [('Add ', False), ('Send an HTTP request', True), (' (Office 365 Outlook). Rename it ', False), ('Send reply', True), ('. URI: [16]. Method: ', False), ('POST', True), ('. Body: leave empty.', False)], ['16'])
step('A15', [('Add ', False), ('Delay', True), ('. Count ', False), ('10', True), (', Unit ', False), ('Second', True), ('. Then click ', False), ('Save', True), (' (top right). If Save complains that a name is not found, check the step names in A3 to A13.', False)])
P(after=4)

P('Part B. Test once, sent only to you (3 minutes)', bold=True, size=13, after=3)
step('B1', [('Open ', False), ('Public Companies Wave 1 / Batch 01', True), (', tab ', False), ('Contacts', True), (', and copy ONE email address.', False)])
step('B2', [('In the flow click ', False), ('Test', True), (' > ', False), ('Manually', True), (' > ', False), ('Test', True), ('. Emails: paste that one address. Test email or NO: type ', False), ('your own work email', True), ('. Click ', False), ('Run flow', True), ('.', False)])
step('B3', [('After a minute you get "RE: Exploring Formula 1 Team Partnership Opportunity" in your own Inbox. Check: it says Hi and their first name, the text is exactly yours, and when you scroll down their first email is underneath. Nothing is sent to the client in a test.', False)])
step('B4', [('If nothing arrives: open the run (it shows on the flow page), click ', False), ('Apply to each', True), (' and look at ', False), ('F1 emails sent', True), ('. It should hold 1 email. If it holds 0, that person never got the first email from this mailbox.', False)])
P(after=4)

P('Part C. Send a batch (1 minute of your time per batch)', bold=True, size=13, after=3)
step('C1', [('Open the batch Excel file, tab ', False), ('Copy this', True), (', click cell ', False), ('A3', True), (', press ', False), ('Cmd+C', True), ('.', False)])
step('C2', [('Power Automate > ', False), ('My flows', True), (' > ', False), ('F1 Follow-up', True), (' > ', False), ('Run', True), ('. Emails: ', False), ('Cmd+V', True), ('. Test email or NO: ', False), ('NO', True), ('. Click ', False), ('Run flow', True), ('.', False)])
step('C3', [('It runs by itself, about 10 minutes for 40 people. You can close the browser. Put the date in ', False), ('00 Follow-up tracker.xlsx', True), ('.', False)])
step('C4', [('After your FIRST real batch only: open Outlook > Sent Items > open one follow-up. The To line shows only the client, and the first email is underneath. Then just keep going batch by batch.', False)])
P('What the flow does for each person, by itself:', bold=True, after=2)
for t in ['Finds the first email you sent them (subject: Exploring Formula 1 Team Partnership Opportunity).',
          'Skips them if they already replied (out-of-office replies do not count) or already got a follow-up. So running a batch twice is safe.',
          'Replies in that same thread to that one person, with your exact text and their first name. The first email stays underneath.']:
    P('•  ' + t, after=2).paragraph_format.left_indent = Pt(12)
P('Pace: about 10 batches a day (around 400 emails). Microsoft limits how much one account can send and automate per day, and a steady pace keeps you out of spam folders. All 86 batches take about 9 working days. Only run a batch 4 or more working days after its first email went out.', after=10)

P('Part D. If something goes wrong', bold=True, size=13, after=3)
for t in ['A step shows a red error: click it to read the message. A name error means a step was not renamed exactly. Fix it, Save, run the batch again. People already done are skipped.',
          '"Send reply" failed but "Fill reply" worked: the follow-up is sitting in your Outlook Drafts. Open it and click Send.',
          'You see "Hi there,": that first email did not start with "Hi Name,". It is still the right thread; edit the name next time if you like.',
          'Make reply / Fill reply / Send reply say Forbidden, 403 or blocked by policy: your company blocks that step. Use Plan B below.']:
    P('•  ' + t, after=3).paragraph_format.left_indent = Pt(12)
P('Plan B (only if the three "Send an HTTP request" steps are blocked)', bold=True, after=2)
step('', [('Delete ', False), ('Make reply', True), (', ', False), ('New body', True), (', ', False), ('Fill reply', True), (' and ', False), ('Send reply', True), ('. Under ', False), ('First name', True), (' add ', False), ('Reply to email (V3)', True), (' (Office 365 Outlook): Message Id [B1], To [B2], Subject: type ', False), ('RE: Exploring Formula 1 Team Partnership Opportunity', True), (', Body [B3], Importance ', False), ('Normal', True), (', Reply All ', False), ('No', True), ('. Keep the Delay. Save, and do the Part B test again.', False)], ['B1', 'B2', 'B3'])
P(after=4)

P('Part E. If you cannot use Power Automate (manual, still the same thread)', bold=True, size=13, after=3)
step('E1', [('Open ', False), ('Follow-up text (only for the manual way).docx', True), (', press ', False), ('Cmd+A', True), (', then ', False), ('Cmd+C', True), ('.', False)])
step('E2', [('In Outlook go to ', False), ('Sent Items', True), (' and search ', False), ('Exploring Formula 1 Team Partnership Opportunity', True), ('.', False)])
step('E3', [('Click a first email > ', False), ('Cmd+R', True), (' (Reply) > ', False), ('Cmd+V', True), (' > change [Name] to their first name > ', False), ('Cmd+Return', True), (' to send. About 15 seconds each.', False)])
doc.save(f'{OUT}/00 START HERE - Follow-ups in the same thread.docx')

zn = f'{TITLE}.zip'
if os.path.exists(zn): os.remove(zn)
with zipfile.ZipFile(zn, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, fs in os.walk('fu/pkg2'):
        for fn in sorted(fs):
            full = os.path.join(root, fn); z.write(full, os.path.relpath(full, 'fu/pkg2'))
print('batches', len(summary), 'people', total, 'max', max(s[2] for s in summary), 'zip', os.path.getsize(zn))
