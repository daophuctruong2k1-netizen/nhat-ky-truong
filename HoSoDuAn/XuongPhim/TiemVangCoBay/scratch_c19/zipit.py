import zipfile, os
src = 'xl_raw'
out = 'kichban_new.xlsx'
zf = zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED)
for root, dirs, files in os.walk(src):
    for f in files:
        full = os.path.join(root, f)
        arc = os.path.relpath(full, src).replace(os.sep, '/')
        zf.write(full, arc)
zf.close()
print(zipfile.ZipFile(out).namelist())
