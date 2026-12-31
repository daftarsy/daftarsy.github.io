"""يقص ويرتّب صفحات الملفات المجمّعة أو المخربطة: python cuts.py <مجلد الأصل> <مجلد الناتج> (بدها pypdfium2)"""
import sys
from pathlib import Path
import pypdfium2 as pdfium

Y22, X20, Q20 = '1cbqVOVBa9-Hgzl6bzMNX855j7C4j4IcC', '1DdHSLv3oWWwWgTOh4jKx9EB3xuSItD85', '1lVkb9LTLTkmsIHGnbowheoE5MMLg-GDm'
# اسم الملف -> (الأصل, الصفحات بالترتيب)
CUTS = {
 'math-2020x-scheme': (X20, '43-51'),
 'arabic-2021-scheme': ('1FRw5Ssfh4BBN28nHhO5-A9Tu1yuSC-6T', '7 5 1 3 6 4 2'),
 'science-2020': (Q20, '22 14'), 'science-2020-old': (Q20, '23 13'),
 'science-2026-scheme-phys': ('1iSsnFL9L6fIe6ns4wsBzy6dSoxSt0673', '1 4 3 2 5 6'),
 'science-2025-scheme-bio': ('1m2qwL-t4V7xR4oBidgoGyrH3BmZyq71x', '1 2 4'),
 'science-2025-scheme-phys': ('1J3TW3kGNlCYH0nOLVrmnjrOPKNRDnlJp', '3 1 2'),
 'social-2021': ('1ot8xHLIWiRxq1xhNHbYXhyedJ5VRAC4M', '2 3 1'), 'social-2020': (Q20, '2 3'), 'social-2020-old': (Q20, '4'),
 'social-2026-scheme': ('1epEfsxRs26p8W266EVWk0bgzJL_AM2-l', '8 2 7 6 5 4 3 1'),
 'social-2022-scheme': (Y22, '44-48 53-57 63-68'), 'social-2022-old-scheme': (Y22, '49-52'),
 'social-2020x-scheme': (X20, '31-34 10-14 70-74'), 'social-2020x-old-scheme': (X20, '15-18 6-9'),
 'english-2020': (Q20, '7 8'), 'english-2025-scheme': ('1_g194QsKOpL2StIPhVOoKhW8Pcd2wake', '2-7'),
 'english-2024-scheme': ('1wlirxesKkhQy6gKq9HIQWmjQX7ZOHKw0', '5 1-4'), 'english-2022-old-scheme': (Y22, '30-37'), 'english-2020x-scheme': (X20, '35-42'),
 'french-2025': ('1d15hYbOmDcPcWQ9DhUbeyZtDVb_wNf_C', '2 1'), 'french-2020': (Q20, '24 25'), 'french-2020-old': (Q20, '26 27'),
 'french-2025-scheme': ('1-86qMhE1hx-hLN7n2IfPA6qeCcxCS9yd', '2 1'), 'french-2024-scheme': ('1OSXMAOnCE5a7IxoX8c69QpYev9XxoAz_', '2 1'), 'french-2022-old-scheme': (Y22, '1-3'),
 'christian-2020': (Q20, '15'), 'christian-2022-scheme': (Y22, '7-9'), 'christian-2022-old-scheme': (Y22, '69-72'),
 'islamic-2021-scheme': ('1KCUFcq6V4XtVJdjpwazbRssIonSld-Mq', '2 3 1'), 'christian-2020x-scheme': (X20, '93-96'),
 'french-book': ('tg-ssc_tasea-4184', '2-93'), 'french-activity-book': ('tg-ssc_tasea-4185', '2-57'), 'biology-book': ('tg-ssc_tasea-4178', '2-233'),
 'physics-chemistry-book': ('tg-ssc_tasea-4177', '2-181'), 'history-book': ('tg-ssc_tasea-4180', '2-124'), 'geography-book': ('tg-ssc_tasea-4179', '2-177'), 'islamic-book': ('tg-ssc_tasea-4181', '2-141'), 'arabic-book': ('tg-ssc_tasea-4187', '2-201'),
 'russian-book': ('tg-ssc_tasea-4186', '2-97'), 'russian-2026': ('1uIu-Ec2-uYuGrnRbaLxdbwi05UGd4jtF', '2 1'), 'russian-2021': ('1FBcsYBc3PB_roPX5Lf0R1LI1G756rx1G', '2 1'),
 'russian-2022-scheme': (Y22, '91-93'), 'russian-2020x-scheme': (X20, '27-30'),
}

if __name__ == '__main__':
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(exist_ok=True)
    for name, (fid, spec) in CUTS.items():
        pages = [p - 1 for r in spec.split() for a, _, b in [r.partition('-')] for p in range(int(a), int(b or a) + 1)]
        new = pdfium.PdfDocument.new()
        new.import_pages(pdfium.PdfDocument(src / f'{fid}.pdf'), pages)
        assert len(new) == len(pages), name
        new.save(out / f'{name}.pdf')
        print(name, len(pages), (out / f'{name}.pdf').stat().st_size // 1000, 'KB')
