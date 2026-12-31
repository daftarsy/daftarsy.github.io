"""يجمع صور الأوراق بملفات PDF: python scans.py <مجلد الصور> <مجلد الناتج>"""
import struct, sys
from pathlib import Path

# اسم الملف -> الصور بالترتيب (رقم المقال-رقم الصورة)
PAGES = {
 'math-2026': '37-00 37-01', 'math-2025': '00-01 00-00', 'math-2024': '03-01 03-00', 'math-2024-sol': '03-05 03-04 03-02 03-03',
 'math-2023': '12-00 12-01', 'math-2022': '25-01 25-00', 'math-2021': '33-00 33-01', 'math-2020': '34-00 34-01',
 'arabic-2026': '35-00 35-01', 'arabic-2024': '07-00 07-01', 'arabic-2023': '10-00 10-01', 'arabic-2022': '22-01 22-00',
 'arabic-2020': '29-00 29-01', 'arabic-2020-old': '29-02',
 'science-2026': '39-00 39-01', 'science-2026-sol-bio': '39-03 39-02', 'science-2026-sol-phys': '39-04', 'science-2025': '02-00 02-01',
 'science-2024': '04-01 04-00', 'science-2023': '18-00 18-01', 'science-2023-sol-phys': '17-01', 'science-2023-sol-bio': '17-02 17-03', 'science-2023-sol-bio2': '17-00 17-05',
 'science-2022': '26-01 26-00', 'science-2022-sol-bio': '26-02',
 'social-2026': '38-00 38-01', 'social-2025': '01-00 01-01', 'social-2024': '09-01 09-00 09-02', 'social-2023': '19-00 19-01 19-02',
 'english-2026': '36-00 36-01', 'english-2026-sol': '36-02', 'english-2024': '05-01 05-00', 'english-2023': '11-00 11-01',
 'english-2022': '24-00 24-01', 'english-2022-old': '24-02 24-03', 'english-2022-sol': '24-04', 'english-2021': '32-00 32-01', 'english-2021-sol': '32-02 32-03',
 'french-2024': '08-00 08-01', 'french-2023': '13-01 13-02', 'french-2023-old': '13-03 13-04', 'french-2022': '20-01 20-00', 'french-2022-old': '20-02 20-03',
 'french-2020x-scheme': '28-00 28-01 28-02', 'french-2020x-old-scheme': '28-03 28-04 28-05',
 'islamic-2024': '06-00', 'islamic-2024-sol': '06-01', 'islamic-2023': '15-00', 'islamic-2023-sol2': '15-02', 'islamic-2022': '23-00', 'christian-2022': '23-01',
 'islamic-2020': '31-00', 'islamic-2020-old': '31-01', 'islamic-2020-scheme': '31-02 31-03 31-04 31-05', 'islamic-2020-old-scheme': '31-06 31-07 31-08 31-09',
 'science-2021': 'r13-00 r13-01', 'english-2025': 'r52-01 r52-02', 'islamic-2026': 'r44-01', 'islamic-2025': 'r31-00', 'christian-2025': 'r25-ch',
 'islamic-2020x-scheme': '31-10 31-11 31-12 31-13', 'islamic-2020x-old-scheme': '31-14 31-15 31-16 31-17',
}

def size(b):
    """عرض وطول وعدد ألوان صورة JPEG."""
    assert b[:2] == b'\xff\xd8'
    i = 2
    while True:
        m, n = b[i + 1], struct.unpack('>H', b[i + 2:i + 4])[0]
        if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
            h, w = struct.unpack('>HH', b[i + 5:i + 9])
            return w, h, b[i + 9]
        i += 2 + n

def pdf(images):
    objs = [b'<</Type/Catalog/Pages 2 0 R>>', None]
    kids = []
    for b in images:
        w, h, n = size(b)
        H = round(595 * h / w)
        k = len(objs) + 1
        kids.append(b'%d 0 R' % k)
        draw = b'q 595 0 0 %d 0 0 cm /I Do Q' % H
        cs = {1: b'DeviceGray', 3: b'DeviceRGB'}[n]
        objs += [b'<</Type/Page/Parent 2 0 R/MediaBox[0 0 595 %d]/Resources<</XObject<</I %d 0 R>>>>/Contents %d 0 R>>' % (H, k + 1, k + 2),
                 b'<</Type/XObject/Subtype/Image/Width %d/Height %d/ColorSpace/%s/BitsPerComponent 8/Filter/DCTDecode/Length %d>>stream\n' % (w, h, cs, len(b)) + b + b'\nendstream',
                 b'<</Length %d>>stream\n' % len(draw) + draw + b'\nendstream']
    objs[1] = b'<</Type/Pages/Count %d/Kids[%s]>>' % (len(kids), b' '.join(kids))
    out, at = b'%PDF-1.4\n', []
    for i, o in enumerate(objs, 1):
        at.append(len(out))
        out += b'%d 0 obj' % i + o + b'endobj\n'
    x = len(out)
    out += b'xref\n0 %d\n0000000000 65535 f \n' % (len(objs) + 1) + b''.join(b'%010d 00000 n \n' % p for p in at)
    return out + b'trailer<</Size %d/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF\n' % (len(objs) + 1, x)

if __name__ == '__main__':
    src, dst = map(Path, sys.argv[1:])
    dst.mkdir(exist_ok=True)
    used = [p for v in PAGES.values() for p in v.split()]
    assert len(used) == len(set(used)), 'صورة مكررة'
    for name, pages in PAGES.items():
        (dst / f'{name}.pdf').write_bytes(pdf([(src / f'{p}.jpg').read_bytes() for p in pages.split()]))
    print(len(PAGES), 'files', len(used), 'pages')
