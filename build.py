"""يبني index.html من الجدول تحت. ملف موجود بـ uploaded.txt رابطه من عنا، وغيره من مصدره."""
import html, sys
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE.parent / '9'
RELEASE = 'https://github.com/daftarsy/daftarsy.github.io/releases/download/grade9/'
UP = set((HERE / 'uploaded.txt').read_text().split()) if (HERE / 'uploaded.txt').exists() else set()
M, N, L = 'minhaji', 'ninth', 'https://www.3lom4all.com/results-syria/'
P = 'https://www.ninth.education/'

# (المادة, معرّف, كتب [(اسم, مصدر, رقم, اسم الملف)], سلالم [(سنة, ...)], مواقع تانية [(سنة, رابط)])
S = [
 ('الرياضيات', 'math',
  [('كتاب الجبر', M, '3779', 'algebra'), ('كتاب الهندسة', M, '3780', 'geometry'), ('دليل المعلم', M, '4251', 'math-teacher')],
  [('2026', N, '1BM4qy8ojjgg5VkOFgTzIJ2JS_LAuDK6j'), ('2025', N, '1PGb8a8Wg7iB257uyz-aiS745vZtRfj9O'), ('2024', N, '13zvVyDJY67lbp15hpxJN0EkIjiHJHCCL'),
   ('2023', N, '1k2xeUQL-rrQM-MbIXFr3oPq3_KF8qfUf'), ('2022', N, '1FTrXpND45RLlB4XW21jakU1RKiokTSqQ'), ('2020', N, '1rFmj1d4n9jcgXDpt6j25aGLpPlMmzoG3'),
   ('2019 كل المحافظات', N, '10gs-Fz9bV2JQqgRYy4bOQwpLAI8cgSb8'), ('2018 دمشق', M, '3908'), ('2018 حلب', M, '3904'), ('2018 حمص', M, '3906'),
   ('2018 حماة', M, '3905'), ('2018 إدلب', M, '3902'), ('2018 درعا', M, '3907'), ('2018 السويداء', M, '3903')],
  [('2026', L + 'riyadiyat-tasea-2026-with-solution/'), ('2025', P + '2025/06/2025_29.html'), ('2024', P + '2024/06/2024_12.html'), ('2023', P + '2023/06/2023_19.html'),
   ('2022', P + '2022/06/2022_5.html'), ('2021', P + '2021/06/2021_6.html'), ('دورات أقدم', P + '2021/06/blog-post.html')]),
 ('اللغة العربية', 'arabic',
  [('كتاب الطالب', M, '3847', 'arabic'), ('كتاب المدرّس', M, '4433', 'arabic-teacher')],
  [('2024', N, '1-CMqrND0hV0ww0wrYL60JiNQSUm28xps'), ('2022', N, '1JPH3VCtarnVCWKoWiSOIVa4sZfVAzfkD'), ('2020', N, '1tQJcRSYg5bpKzPUqYdeMwSe2URwTCEsO'),
   ('2020 الاستثنائية', N, '1SBcOHpk-ANxwo8DDbAVRgdriS1nw2ufW'), ('2020 نظام قديم', N, '1ntjwKC6jIIHkDtt19rP4M6kNXPUebWfz'),
   ('2020 قديم استثنائية', N, '1L9Dp7SehdMqFioCKswd_WzD6EwD4Xql6'), ('2018 دمشق', M, '3915'), ('2018 حلب', M, '3911'), ('2018 حمص', M, '3913'), ('2018 حماة', M, '3912'),
   ('2018 إدلب', M, '3909'), ('2018 درعا', M, '3914'), ('2018 السويداء', M, '3910'), ('2018 دير الزور', M, '3916')],
  [('2026', L + 'arabic-grade-9-syria-2026-exam-with-solution/'), ('2024', P + '2024/06/2024.html'), ('2023', P + '2023/06/2023_83.html'), ('2022', P + '2022/06/2022_13.html'),
   ('2020', P + '2021/06/2020.html')]),
 ('العلوم العامة', 'science',
  [('كتاب الفيزياء والكيمياء', M, '3778', 'physics-chemistry'), ('كتاب علم الأحياء والأرض', M, '3840', 'biology'), ('دليل مدرّس الأحياء', M, '4422', 'biology-teacher')],
  [('2026 أحياء', N, '14JlTTEsIho-QdvbxE6IIw5fuZXT_Rz57'), ('2024', N, '10e2xDciXNzCTRTME8DPjAZh_3pQunl8V'), ('2023', N, '1gsGygahBokFc1ZjHc4P9Syiq5iTFoz2y'),
   ('2022', N, '1E6CGpynEZRU1diX_SHNTPrSaziZzZGIt'), ('2021 أحياء', N, '12DCagtZ4o6hm4LtzRotljurZEint5WCV'), ('2021 فيزياء وكيمياء', N, '1CzCbLjEDDdVRjyoXRDHgp9vybOkMW_dL')],
  [('2026', L + '%D8%A3%D8%B3%D8%A6%D9%84%D8%A9-%D8%A7%D9%84%D8%AA%D8%A7%D8%B3%D8%B9-%D9%85%D8%A7%D8%AF%D8%A9-%D8%A7%D9%84%D8%B9%D9%84%D9%88%D9%85-%D8%A7%D9%84%D8%B9%D8%A7%D9%85%D8%A9-%D8%AF%D9%88%D8%B1%D8%A9-2026/'), ('2025', P + '2025/06/2025.html'), ('2024', P + '2024/06/2024_8.html'), ('2023', P + '2023/06/2023_11.html'),
   ('2022', P + '2022/06/2022.html')]),
 ('الاجتماعيات', 'social',
  [('كتاب التاريخ', M, '3781', 'history'), ('كتاب الجغرافية', M, '3835', 'geography')],
  [('2024', N, '1zxH7tf0DJlJYoe252htVRm0RYsF0jE4h'), ('2023', N, '1gEjQrEwY5ySNxwK_wytCtmfbSi34dBIn')],
  [('2026', L + 'social-studies-grade-9-2026-exam-with-solution/'), ('2025', P + '2025/06/2025_24.html'), ('2024', P + '2024/05/2024.html'), ('2023', P + '2023/06/2023.html'),
   ('2022', P + '2022/05/2022_29.html')]),
 ('اللغة الإنكليزية', 'english',
  [('كتاب الطالب', M, '3782', 'english'), ('كتاب الأنشطة', M, '3783', 'english-activity')],
  [('2022', N, '1FexKAiSxqxX56KBlJM0AiLC7YsUp3EQB'), ('2021', N, '1NBtHJJYEB0TIj-TfHtJ_eUCb0tQ8zwuy')],
  [('2026', L + 'english-exam-grade-9-2026-with-solution/'), ('2024', P + '2024/06/2024_66.html'), ('2023', P + '2023/06/2023_22.html'), ('2022', P + '2022/06/2022_7.html'),
   ('2021', P + '2021/06/2021_8.html')]),
 ('اللغة الفرنسية', 'french',
  [('كتاب الطالب', None, 'https://app.minhaji.net/lesson/17909', ''), ('كتاب الأنشطة', None, 'https://app.minhaji.net/lesson/17910', '')],
  [('2023', N, '1iOduc5lII-Ja1-maqwZZuvFEENtX_87U'), ('2022', N, '1K7HaxRnF0NTuidhVcG-W8nyZ-GvzPQCS')],
  [('2024', P + '2024/05/2024_29.html'), ('2023', P + '2023/06/2023_46.html'), ('2022', P + '2022/06/2022_41.html'), ('دورات أقدم', P + '2021/06/blog-post_13.html')]),
 ('التربية الإسلامية', 'islamic',
  [('كتاب الطالب', M, '3849', 'islamic')],
  [('2023', N, '1hN2R2VIORbRiXI7hfg3qhEoroV_3rNlI'), ('2022', N, '1IFfvhHrM6FDsIMOH1VRE7JaKI1N2-Gfx'), ('2019 كل المحافظات', N, '1aPZKNJXjXQqMrlOgzoUEDNVPG5ZxG7jl')],
  [('2024', P + '2024/06/2024_3.html'), ('2023', P + '2023/06/2023_13.html'), ('2022', P + '2022/06/2022_9.html'), ('دورات أقدم', P + '2021/06/blog-post_8.html')]),
 ('تكنولوجيا المعلومات', 'ict',
  [('كتاب الطالب', M, '3848', 'ict'), ('كتاب المدرّس', M, '4437', 'ict-teacher')], [], []),
]

FILES = {}  # اسم الملف عنا -> مكانه عالجهاز

def link(src, fid, name):
    path = SRC / src / f'{fid}.pdf'
    data = path.stat().st_size, path.open('rb').read(5)
    assert data[1] == b'%PDF-', path
    assert name not in FILES, name
    FILES[name] = path
    url = RELEASE + name if name in UP else f'https://app.minhaji.net/download/{fid}' if src == M else f'https://drive.google.com/file/d/{fid}/view'
    return url, f'{data[0] / 1e6:.1f}'

def a(url, text, cls=''):
    return f'<a href="{html.escape(url)}"{cls}>{text}</a>'

def subject(title, key, books, schemes, others):
    out = []
    for text, src, fid, name in books:
        url, mb = link(src, fid, f'{key}-book-{name}.pdf') if src else (fid, None)
        out.append(a(url, f'<b>{text}</b><span>{f"{mb} ميغا" if mb else "بموقع منهاجي ↗"}</span>'))
    h = f'<section id="{key}"><h2>{title}</h2><div class="books">{"".join(out)}</div>'
    if schemes:
        chips = [a(link(src, fid, f'{key}-scheme-{i:02}.pdf')[0], text) for i, (text, src, fid) in enumerate(schemes, 1)]
        h += f'<h3>سلالم التصحيح الرسمية</h3><p class="years">{"".join(chips)}</p>'
    if others:
        h += f'<h3>أسئلة الدورات مع حلها <small>بمواقع تانية</small></h3><p class="years out">{"".join(a(u, t + " ↗") for t, u in others)}</p>'
    return h + '</section>'

body = ''.join(subject(*s) for s in S)
n_books = sum(b[1] is not None for s in S for b in s[2])
n_schemes = sum(len(s[3]) for s in S)
page = (HERE / 'template.html').read_text(encoding='utf-8')
for k, v in {'BODY': body, 'NAV': ''.join(a('#' + s[1], s[0]) for s in S), 'BOOKS': n_books, 'SCHEMES': n_schemes}.items():
    assert '{{' + k + '}}' in page, k
    page = page.replace('{{' + k + '}}', str(v))
(HERE / 'index.html').write_text(page, encoding='utf-8', newline='\n')
print('books', n_books, 'schemes', n_schemes, 'files', len(FILES), 'MB', round(sum(p.stat().st_size for p in FILES.values()) / 1e6), 'hosted', len(UP & set(FILES)))
if 'files' in sys.argv:
    for name, path in FILES.items(): print(f'{name}\t{path}')
