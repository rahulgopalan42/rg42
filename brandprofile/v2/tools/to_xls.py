"""Usage: python3 to_xls.py <workbook.xlsx> <out.xls>      (system python3: needs the LibreOffice 'uno' module and soffice)
Saves a delivered workbook in the older Excel file type (.xls, Excel 97-2003). An .xlsx is a zip archive of XML parts, and on
the user's side the download has more than once been unpacked into a folder of those parts; an .xls is a single binary file
that nothing unpacks. Same tabs, cells, colours, widths, filters; the frozen header row and first column are kept by loading the
workbook into a view first (a plain 'soffice --convert-to xls' drops them). Check the result with tools/cmp_xls.py (venv python, xlrd)."""
import os, re, subprocess, sys, tempfile, time, zipfile
import uno
from com.sun.star.beans import PropertyValue

def pv(n, v):
    p = PropertyValue(); p.Name = n; p.Value = v; return p

def panes(xlsx):
    """(columns, rows) frozen on each tab, in tab order, read from the workbook's own XML."""
    z = zipfile.ZipFile(xlsx); out = []
    names = sorted((n for n in z.namelist() if re.match(r'xl/worksheets/sheet\d+\.xml$', n)), key=lambda n: int(re.search(r'(\d+)\.xml', n).group(1)))
    for n in names:
        head = z.open(n).read(4000).decode('utf-8', 'replace'); m = re.search(r'<pane [^>]*state="frozen"[^>]*>', head)
        x = re.search(r'xSplit="(\d+)"', m.group(0)) if m else None; y = re.search(r'ySplit="(\d+)"', m.group(0)) if m else None
        out.append((int(x.group(1)) if x else 0, int(y.group(1)) if y else 0))
    return out

def main(src, dst, port=2002):
    src, dst = os.path.abspath(src), os.path.abspath(dst); fr = panes(src)
    prof = tempfile.mkdtemp(prefix='lo_')
    proc = subprocess.Popen(['soffice', '--headless', '--norestore', '--nologo', f'-env:UserInstallation=file://{prof}', f'--accept=socket,host=127.0.0.1,port={port};urp;'],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        local = uno.getComponentContext(); res = local.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver', local); ctx = None
        for _ in range(60):
            try: ctx = res.resolve(f'uno:socket,host=127.0.0.1,port={port};urp;StarOffice.ComponentContext'); break
            except Exception: time.sleep(1)
        if ctx is None: raise SystemExit('could not reach LibreOffice')
        desk = ctx.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop', ctx)
        doc = desk.loadComponentFromURL(uno.systemPathToFileUrl(src), '_blank', 0, ())    # not Hidden: a hidden view loses the frozen panes on save
        ctl = doc.getCurrentController(); sheets = doc.getSheets()
        if sheets.getCount() != len(fr): raise SystemExit(f'tab count differs: {sheets.getCount()} loaded, {len(fr)} in the file')
        for i, (cols, rows) in enumerate(fr):
            ctl.setActiveSheet(sheets.getByIndex(i))
            if (cols or rows) and not ctl.hasFrozenPanes(): ctl.freezeAtPosition(cols, rows)    # the loaded view normally has them already; freezing twice switches them off
        ctl.setActiveSheet(sheets.getByIndex(0))
        doc.storeToURL(uno.systemPathToFileUrl(dst), (pv('FilterName', 'MS Excel 97'), pv('Overwrite', True)))
        doc.close(True)
        try: desk.terminate()
        except Exception: pass
    finally:
        try: proc.wait(timeout=20)
        except Exception: proc.kill()
    print('written', dst, os.path.getsize(dst), 'bytes | tabs', len(fr), '| tabs with frozen panes', sum(1 for c, r in fr if c or r))

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
