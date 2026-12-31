# دفتر سوريا

https://daftarsy.github.io

- `python build.py` بيبني `index.html` من `template.html` ومن الجدول اللي بأول الملف.
- `python scans.py <الصور> ../9/scans` بيجمع صور أوراق الامتحان بملفات PDF.
- `python cuts.py ../9/drive ../9/cuts` بيقص ويرتّب صفحات الملفات المجمّعة (بدها `pip install pypdfium2`).
- `python upload.py` بيرفع الملفات الناقصة على إصدار `grade9`.
