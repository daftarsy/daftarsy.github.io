"""يبني index.html من الجدول تحت. كل الروابط لملفاتنا بإصدار grade9 على جيت هاب."""
import html, sys
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE.parent / '9'
RELEASE = 'https://github.com/daftarsy/daftarsy.github.io/releases/download/grade9/'
M, N, C = 'minhaji', 'ninth', 'scans'

# (المادة, معرّف, كتب [(اسم, مصدر, رقم, اسم الملف)], أسئلة الدورات [(سنة, ...)], سلالم, حلول المدرّسين)
S = [
 ('الرياضيات', 'math',
  [('كتاب الجبر', M, '3779', 'algebra'), ('كتاب الهندسة', M, '3780', 'geometry'), ('دليل المعلم', M, '4251', 'math-teacher')],
  [('2026', C, 'math-2026'), ('2025', C, 'math-2025'), ('2024', C, 'math-2024'),
   ('2023', C, 'math-2023'), ('2022', C, 'math-2022'), ('2021', C, 'math-2021'),
   ('2020', C, 'math-2020'), ('2019 كل المحافظات مع الحل', N, '1POfDP4QQqBDGUh2xoeL_KDmmjXM17s_f')],
  [('2026', N, '1BM4qy8ojjgg5VkOFgTzIJ2JS_LAuDK6j'), ('2025', N, '1PGb8a8Wg7iB257uyz-aiS745vZtRfj9O'), ('2024', N, '13zvVyDJY67lbp15hpxJN0EkIjiHJHCCL'),
   ('2023', N, '1k2xeUQL-rrQM-MbIXFr3oPq3_KF8qfUf'), ('2022', N, '1FTrXpND45RLlB4XW21jakU1RKiokTSqQ'), ('2020', N, '1rFmj1d4n9jcgXDpt6j25aGLpPlMmzoG3'),
   ('2019 كل المحافظات', N, '10gs-Fz9bV2JQqgRYy4bOQwpLAI8cgSb8'), ('2018 دمشق', M, '3908'), ('2018 حلب', M, '3904'), ('2018 حمص', M, '3906'),
   ('2018 حماة', M, '3905'), ('2018 إدلب', M, '3902'), ('2018 درعا', M, '3907'), ('2018 السويداء', M, '3903')],
  [('2025', N, '1UXSfg-bJZLw3DAkfrHGQC2FK9RcRexm2'), ('2024', C, 'math-2024-sol'), ('2023', N, '1jCV7VJnGMWhL2nlrHSncsV9Bbban037Y'),
   ('2022', N, '1EdyHlBoVPOr5jEVxK1RHVHbX1czShQ9E'), ('2022 حل تاني', N, '1ET4qcMpN7eSGfFBvsUrsE9OuY46aApFJ'), ('2021', N, '1-YQPOqS_9Ygli8OVPPa7tlf_wcDl-s_6'),
   ('2021 حل تاني', N, '1ZEZzjGg2fFqwqW2jkf8poBTsBxcLgUWH')]),
 ('اللغة العربية', 'arabic',
  [('كتاب الطالب', M, '3847', 'arabic'), ('كتاب المدرّس', M, '4433', 'arabic-teacher')],
  [('2026', C, 'arabic-2026'), ('2024', C, 'arabic-2024'), ('2023', C, 'arabic-2023'),
   ('2022', C, 'arabic-2022'), ('2020', C, 'arabic-2020'), ('2020 نظام قديم', C, 'arabic-2020-old')],
  [('2024', N, '1-CMqrND0hV0ww0wrYL60JiNQSUm28xps'), ('2022', N, '1JPH3VCtarnVCWKoWiSOIVa4sZfVAzfkD'), ('2020', N, '1tQJcRSYg5bpKzPUqYdeMwSe2URwTCEsO'),
   ('2020 الاستثنائية', N, '1SBcOHpk-ANxwo8DDbAVRgdriS1nw2ufW'), ('2020 نظام قديم', N, '1ntjwKC6jIIHkDtt19rP4M6kNXPUebWfz'),
   ('2020 قديم استثنائية', N, '1L9Dp7SehdMqFioCKswd_WzD6EwD4Xql6'), ('2018 دمشق', M, '3915'), ('2018 حلب', M, '3911'), ('2018 حمص', M, '3913'), ('2018 حماة', M, '3912'),
   ('2018 إدلب', M, '3909'), ('2018 درعا', M, '3914'), ('2018 السويداء', M, '3910'), ('2018 دير الزور', M, '3916')],
  [('2026', N, '1nwVq-kiKgCzOc3LA0qqNU9Qz426My6Bb'), ('2024', N, '1zY6TK3Db7aX5P9BBmydIVxEP96W0_SJe'), ('2023', N, '1kpiS0irMilWD6VF5GNOeHx3QL6fgC9I6'),
   ('2022', N, '1H8jMp_sZmxFdmsWq_U_xytURKHeHILKz')]),
 ('العلوم العامة', 'science',
  [('كتاب الفيزياء والكيمياء', M, '3778', 'physics-chemistry'), ('كتاب علم الأحياء والأرض', M, '3840', 'biology'), ('دليل مدرّس الأحياء', M, '4422', 'biology-teacher')],
  [('2026', C, 'science-2026'), ('2025', C, 'science-2025'), ('2024', C, 'science-2024'),
   ('2023', C, 'science-2023'), ('2022', C, 'science-2022')],
  [('2026 أحياء', N, '14JlTTEsIho-QdvbxE6IIw5fuZXT_Rz57'), ('2024', N, '10e2xDciXNzCTRTME8DPjAZh_3pQunl8V'), ('2023', N, '1gsGygahBokFc1ZjHc4P9Syiq5iTFoz2y'),
   ('2022', N, '1E6CGpynEZRU1diX_SHNTPrSaziZzZGIt'), ('2021 أحياء', N, '12DCagtZ4o6hm4LtzRotljurZEint5WCV'), ('2021 فيزياء وكيمياء', N, '1CzCbLjEDDdVRjyoXRDHgp9vybOkMW_dL')],
  [('2026 أحياء', C, 'science-2026-sol-bio'), ('2026 فيزياء وكيمياء', C, 'science-2026-sol-phys'), ('2025 أحياء', N, '1V5GfyZDUwfUCbkbraYUhO90BFgfpy8cZ'),
   ('2025 فيزياء وكيمياء', N, '1-rHCt9GWpaXNi9kziRkvDYRer-UdVnME'), ('2024', N, '10Og3igKvl9nMbzH_dNHv4EDQ84aUI4Kq'), ('2023 أحياء', C, 'science-2023-sol-bio'),
   ('2023 أحياء حل تاني', N, '1gQgridx8eT-4Drycgco70WSI2sa134ao'), ('2023 أحياء حل تالت', C, 'science-2023-sol-bio2'), ('2023 فيزياء وكيمياء', C, 'science-2023-sol-phys'),
   ('2023 فيزياء وكيمياء حل تاني', N, '1gQ56WT5QKeWo-feJ6Zl2CSLLI8VyeYdv'), ('2022 أحياء', C, 'science-2022-sol-bio'), ('2022 فيزياء وكيمياء', N, '1DgVEeuF2t3yhx912vvPXUsJhCb5DSvxs'),
   ('2022 فيزياء وكيمياء حل تاني', N, '1DgzGrK-Bhi1CwwHVESkisMiWzid_4uJ_')]),
 ('الاجتماعيات', 'social',
  [('كتاب التاريخ', M, '3781', 'history'), ('كتاب الجغرافية', M, '3835', 'geography')],
  [('2026', C, 'social-2026'), ('2025', C, 'social-2025'), ('2024', C, 'social-2024'),
   ('2023', C, 'social-2023'), ('2022', N, '1Ci3Q_0igFspmSc_cvmwCP3Rfsdg9FDO9')],
  [('2024', N, '1zxH7tf0DJlJYoe252htVRm0RYsF0jE4h'), ('2023', N, '1gEjQrEwY5ySNxwK_wytCtmfbSi34dBIn')],
  [('2026', N, '1FeBt0LlizfjULGsNuygFwnFr-R56BYpy'), ('2025 تاريخ', N, '1lF4WI9lu45FjcPbVBxc1w3YUnr-Xrnji'), ('2025 جغرافية', N, '1C-kdNThDon7qTDM6G8iwoc09zz0mTL5Y'),
   ('2024', N, '1xcuRdt51eQU0bJqWqdEgOS9MLNm4Ji9E'), ('2023 تاريخ', N, '1exbJ-QJBUb8623AWAgupXIyriWFGxGkj'), ('2023 جغرافية', N, '1ejIDXxcfWROaUQQ-qTi3Sc8X-oS7_T4l'),
   ('2023 وطنية', N, '1erIOu25FXhLcYB-aqOM-ouDCt9X6crev'), ('2022', N, '1Cjl1bqAc8zFuu-FhGtOk057sSzLcNQpy'), ('2022 حل تاني', N, '1CkuD2K41EPFJJMkAz5z8SMn-HYWACXqC')]),
 ('اللغة الإنكليزية', 'english',
  [('كتاب الطالب', M, '3782', 'english'), ('كتاب الأنشطة', M, '3783', 'english-activity')],
  [('2026', C, 'english-2026'), ('2024', C, 'english-2024'), ('2023', C, 'english-2023'),
   ('2022', C, 'english-2022'), ('2022 نظام قديم', C, 'english-2022-old'), ('2021', C, 'english-2021')],
  [('2022', N, '1FexKAiSxqxX56KBlJM0AiLC7YsUp3EQB'), ('2021', N, '1NBtHJJYEB0TIj-TfHtJ_eUCb0tQ8zwuy')],
  [('2026', C, 'english-2026-sol'), ('2024', N, '1-lrLFgXRTQ2Hfd735f6VHAP5uDHdY5s5'), ('2023', N, '1k8XG7N0JEublNXSn6JjRJeg9EKBF1wFU'),
   ('2022', C, 'english-2022-sol'), ('2021', C, 'english-2021-sol')]),
 ('اللغة الفرنسية', 'french',
  [('كتاب الطالب', M, '3845', 'french'), ('كتاب الأنشطة', M, '3846', 'french-activity')],
  [('2024', C, 'french-2024'), ('2023', C, 'french-2023'), ('2023 نظام قديم', C, 'french-2023-old'),
   ('2022', C, 'french-2022'), ('2022 نظام قديم', C, 'french-2022-old')],
  [('2023', N, '1iOduc5lII-Ja1-maqwZZuvFEENtX_87U'), ('2022', N, '1K7HaxRnF0NTuidhVcG-W8nyZ-GvzPQCS'),
   ('2020 الاستثنائية', C, 'french-2020x-scheme'), ('2020 قديم استثنائية', C, 'french-2020x-old-scheme')],
  [('2024', N, '1ybfOM3pDeNA-_ksgg0RfxtXtBrTYXT1a'), ('2023', N, '1hQf67YIL-dkdT-sYXNC5H17bmxNIpeY3')]),
 ('التربية الدينية', 'islamic',
  [('كتاب التربية الإسلامية', M, '3849', 'islamic')],
  [('2024', C, 'islamic-2024'), ('2023', C, 'islamic-2023'), ('2022', C, 'islamic-2022'),
   ('2022 مسيحية', C, 'christian-2022'), ('2020', C, 'islamic-2020'), ('2020 نظام قديم', C, 'islamic-2020-old'),
   ('2019 كل المحافظات', N, '1KEvF-y6eshD3bNuA0PnBmGxuQAGN5r_M')],
  [('2023', N, '1hN2R2VIORbRiXI7hfg3qhEoroV_3rNlI'), ('2022', N, '1IFfvhHrM6FDsIMOH1VRE7JaKI1N2-Gfx'), ('2020', C, 'islamic-2020-scheme'),
   ('2020 الاستثنائية', C, 'islamic-2020x-scheme'), ('2020 نظام قديم', C, 'islamic-2020-old-scheme'), ('2020 قديم استثنائية', C, 'islamic-2020x-old-scheme'), ('2019 كل المحافظات', N, '1aPZKNJXjXQqMrlOgzoUEDNVPG5ZxG7jl')],
  [('2024', C, 'islamic-2024-sol'), ('2023', N, '1grXwbIGCKw6OjTKBN8m5O1HmKVmxJ8qN'), ('2023 حل تاني', C, 'islamic-2023-sol2')]),
 ('تكنولوجيا المعلومات', 'ict',
  [('كتاب الطالب', M, '3848', 'ict'), ('كتاب المدرّس', M, '4437', 'ict-teacher')], [], [], []),
]

FILES = {}  # اسم الملف عنا -> مكانه عالجهاز

def link(src, fid, name):
    path = SRC / src / f'{fid}.pdf'
    assert path.open('rb').read(5) == b'%PDF-', path
    assert name not in FILES and path not in FILES.values(), (name, path)
    FILES[name] = path
    return RELEASE + name

def a(url, text):
    return f'<a href="{html.escape(url)}">{text}</a>'

def years(key, kind, title, rows):
    chips, seen = [], {}
    for text, src, fid in rows:
        y = text[:4]
        seen[y] = seen.get(y, 0) + 1
        chips.append(a(link(src, fid, f'{key}-{kind}-{y}-{seen[y]}.pdf'), text))
    return f'<h3>{title}</h3><p class="years {kind}">{"".join(chips)}</p>' if rows else ''

def subject(title, key, books, papers, schemes, solutions):
    out = []
    for text, src, fid, name in books:
        url = link(src, fid, f'{key}-book-{name}.pdf')
        out.append(a(url, f'<b>{text}</b><span>{(SRC / src / f"{fid}.pdf").stat().st_size / 1e6:.1f} ميغا</span>'))
    return (f'<section id="{key}"><h2>{title}</h2><div class="books">{"".join(out)}</div>'
            + years(key, 'exam', 'أسئلة الدورات', papers) + years(key, 'scheme', 'سلالم التصحيح الرسمية', schemes)
            + years(key, 'solution', 'حلول المدرّسين', solutions) + '</section>')

body = ''.join(subject(*s) for s in S)
count = dict(zip(('BOOKS', 'EXAMS', 'SCHEMES', 'SOLUTIONS'), (sum(len(s[i]) for s in S) for i in range(2, 6))))
page = (HERE / 'template.html').read_text(encoding='utf-8')
for k, v in {'BODY': body, 'NAV': ''.join(a('#' + s[1], s[0]) for s in S), **count}.items():
    assert '{{' + k + '}}' in page, k
    page = page.replace('{{' + k + '}}', str(v))
(HERE / 'index.html').write_text(page, encoding='utf-8', newline='\n')
assert page.count('href="http') == page.count(RELEASE) == len(FILES), 'في رابط برّاني'
print(count, 'files', len(FILES), 'MB', round(sum(p.stat().st_size for p in FILES.values()) / 1e6))
if 'files' in sys.argv:
    for name, path in FILES.items(): print(f'{name}\t{path}')
