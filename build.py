"""يبني index.html من الجدول تحت. كل الروابط لملفاتنا بإصدار grade9 على جيت هاب."""
import html, sys
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE.parent / '9'
RELEASE = 'https://github.com/daftarsy/daftarsy.github.io/releases/download/grade9/'
M, N, C, D, K, O = 'minhaji', 'ninth', 'scans', 'drive', 'cuts', 'ours'  # ours: حلولنا، من exam_papers.py بمجلد syria-grade9-site/src

G19 = [('damascus', 'دمشق'), ('rif', 'ريف دمشق'), ('aleppo', 'حلب'), ('homs', 'حمص'), ('hama', 'حماة'), ('latakia', 'اللاذقية'), ('tartus', 'طرطوس'),
       ('daraa', 'درعا'), ('quneitra', 'القنيطرة'), ('hasakah', 'الحسكة'), ('raqqa', 'الرقة'), ('sweida', 'السويداء'), ('deir', 'دير الزور'), ('idlib', 'إدلب')]
SESSION = {'old': 'نظام قديم', 'x': 'الاستثنائية', 'x-old': 'قديم استثنائية'}
def ours(subject, kind, *years):
    """أسطر ملفاتنا: 2022-old هي 2022 نظام قديم، و2019 بتصير سطر لكل محافظة."""
    o = []
    for y in years:
        if y == '2019': o += [(f'2019 {g}', O, f'{subject}-2019-{k}-{kind}') for k, g in G19]
        else: o.append((f'{y[:4]} {SESSION[y[4:].strip("-")]}' if y[4:] else y, O, f'{subject}-{y}-{kind}'))
    return o
FR = '2026 2025 2024 2023 2023-old 2022 2022-old 2021 2020 2020-old 2019'.split()
ISL = '2026 2025 2024 2023 2022 2021 2020 2020x 2020-old 2019'.split()
LANG = '2026 2025 2024 2023 2022 2022-old 2021 2020 2019'.split()
CHR = lambda kind, *years: [r for r in ours('christian', kind, *(() if kind == 'scheme' else ('2026', '2025')), *years) if not any(g in r[2] for g in ('deir', 'idlib', *(() if kind == 'scheme' else ('raqqa',))))]  # 2019: إدلب ودير الزور ما عنا إلهن شي، والرقة بس سلّم
AR = lambda kind: [r for r in ours('arabic', kind, '2026', '2025', '2024', '2023', '2022', '2021', '2020', '2020x', '2020-old', '2019') if 'quneitra' not in r[2]]  # ورقة القنيطرة 2019 ناقصة
# (المادة, معرّف, كتب [(اسم, مصدر, رقم, اسم الملف)], أسئلة الدورات [(سنة, ...)], سلالم, حلول: مصدر O حلولنا والباقي للمدرّسين)
S = [
 ('الرياضيات', 'math',
  [('كتاب الجبر', M, '3779', 'algebra'), ('كتاب الهندسة', M, '3780', 'geometry'), ('دليل المعلم', M, '4251', 'math-teacher')],
  [('2026', O, 'math-2026-exam'), ('2025', O, 'math-2025-exam'), ('2024', O, 'math-2024-exam'),
   ('2023', O, 'math-2023-exam'), ('2022', O, 'math-2022-exam'), ('2021', O, 'math-2021-exam'), ('2021 الاستثنائية', O, 'math-2021x-exam'),
   ('2020', O, 'math-2020-exam'), ('2020 الاستثنائية', O, 'math-2020x-exam'), *((f'2019 {g}', O, f'math-2019-{k}-exam') for k, g in G19), *((f'2018 {g}', O, f'math-2018-{k}-exam') for k, g in G19 if k not in ('raqqa', 'deir'))],
  [('2026', O, 'math-2026-scheme'), ('2025', O, 'math-2025-scheme'), ('2024', O, 'math-2024-scheme'),
   ('2023', O, 'math-2023-scheme'), ('2022', O, 'math-2022-scheme'), ('2021', O, 'math-2021-scheme'), ('2020', O, 'math-2020-scheme'), ('2020 الاستثنائية', O, 'math-2020x-scheme'),
   *((f'2019 {g}', O, f'math-2019-{k}-scheme') for k, g in G19), ('2019 طرطوس المكفوفون', O, 'math-2019-blind-scheme'), ('2018 دمشق', O, 'math-2018-damascus-scheme'), ('2018 حلب', O, 'math-2018-aleppo-scheme'), ('2018 حمص', O, 'math-2018-homs-scheme'),
   ('2018 حماة', O, 'math-2018-hama-scheme'), ('2018 إدلب', O, 'math-2018-idlib-scheme'), ('2018 درعا', O, 'math-2018-daraa-scheme'), ('2018 السويداء', O, 'math-2018-sweida-scheme')],
  [*((str(y), O, f'math-{y}-solution') for y in range(2026, 2020, -1)), ('2021 الاستثنائية', O, 'math-2021x-solution'), ('2020', O, 'math-2020-solution'), ('2020 الاستثنائية', O, 'math-2020x-solution'), *((f'2019 {g}', O, f'math-2019-{k}-solution') for k, g in G19), *((f'2018 {g}', O, f'math-2018-{k}-solution') for k, g in G19 if k not in ('raqqa', 'deir'))]),
 ('اللغة العربية', 'arabic',
  [('كتاب الطالب', K, 'arabic-book', 'arabic'), ('كتاب المدرّس', M, '4433', 'arabic-teacher')],
  AR('exam'), [('2026', O, 'arabic-2026-scheme'), ('2025 (أول صفحة)', O, 'arabic-2025-scheme'), *ours('arabic', 'scheme', '2024', '2023', '2022', '2021', '2020', '2020x', '2020-old', '2020x-old', '2019'), *((f'2018 {g}', O, f'arabic-2018-{k}-scheme') for k, g in G19 if k in 'damascus aleppo homs hama idlib daraa sweida deir'.split())], AR('solution')),
 ('العلوم العامة', 'science',
  [('كتاب الفيزياء والكيمياء', K, 'physics-chemistry-book', 'physics-chemistry'), ('كتاب علم الأحياء والأرض', K, 'biology-book', 'biology'), ('دليل مدرّس الأحياء', M, '4422', 'biology-teacher')],
  [('2026', O, 'science-2026-exam'), ('2025', O, 'science-2025-exam'), ('2024', O, 'science-2024-exam'), ('2023', O, 'science-2023-exam'), ('2022', O, 'science-2022-exam'), ('2021', O, 'science-2021-exam'),
   ('2020', O, 'science-2020-exam'), ('2020 الاستثنائية (أحياء)', O, 'science-2020x-exam'), ('2020 نظام قديم', O, 'science-2020-old-exam'), ('2020 قديم استثنائية (أحياء)', O, 'science-2020x-old-exam'), *((f'2019 {g}', O, f'science-2019-{k}-exam') for k, g in G19)],
  [('2026', O, 'science-2026-scheme'), ('2025', O, 'science-2025-scheme'), ('2024', O, 'science-2024-scheme'), ('2023', O, 'science-2023-scheme'), ('2022', O, 'science-2022-scheme'), ('2021', O, 'science-2021-scheme'),
   ('2020', O, 'science-2020-scheme'), ('2020 الاستثنائية', O, 'science-2020x-scheme'), ('2020 نظام قديم', O, 'science-2020-old-scheme'), ('2020 قديم استثنائية', O, 'science-2020x-old-scheme'),
   *((f'2019 {g}', O, f'science-2019-{k}-scheme') for k, g in G19)],
  [('2026', O, 'science-2026-solution'), ('2025', O, 'science-2025-solution'), ('2024', O, 'science-2024-solution'), ('2023', O, 'science-2023-solution'), ('2022', O, 'science-2022-solution'), ('2021', O, 'science-2021-solution'),
   ('2020', O, 'science-2020-solution'), ('2020 الاستثنائية (أحياء)', O, 'science-2020x-solution'), ('2020 نظام قديم', O, 'science-2020-old-solution'), ('2020 قديم استثنائية (أحياء)', O, 'science-2020x-old-solution'), *((f'2019 {g}', O, f'science-2019-{k}-solution') for k, g in G19)]),
 ('الاجتماعيات', 'social',
  [('كتاب التاريخ', K, 'history-book', 'history'), ('كتاب الجغرافية', K, 'geography-book', 'geography')],
  [*((str(y), O, f'social-{y}-exam') for y in range(2026, 2019, -1)), ('2020 الاستثنائية', O, 'social-2020x-exam'), ('2020 نظام قديم', O, 'social-2020-old-exam'), *((f'2019 {g}', O, f'social-2019-{k}-exam') for k, g in G19)],
  [*((str(y), O, f'social-{y}-scheme') for y in range(2026, 2019, -1)), ('2020 الاستثنائية', O, 'social-2020x-scheme'), ('2020 نظام قديم', O, 'social-2020-old-scheme'), ('2020 قديم استثنائية', O, 'social-2020x-old-scheme'),
   *((f'2019 {g}', O, f'social-2019-{k}-scheme') for k, g in G19)],
  [*((str(y), O, f'social-{y}-solution') for y in range(2026, 2019, -1)), ('2020 الاستثنائية', O, 'social-2020x-solution'), ('2020 نظام قديم', O, 'social-2020-old-solution'), *((f'2019 {g}', O, f'social-2019-{k}-solution') for k, g in G19)]),
 ('اللغة الإنكليزية', 'english',
  [('كتاب الطالب', M, '3782', 'english'), ('كتاب الأنشطة', M, '3783', 'english-activity')],
  ours('english', 'exam', *LANG, '2020x'), ours('english', 'scheme', *LANG[1:], '2020x'), ours('english', 'solution', *LANG, '2020x')),
 ('اللغة الفرنسية', 'french',
  [('كتاب الطالب', K, 'french-book', 'french'), ('كتاب الأنشطة', K, 'french-activity-book', 'french-activity')],
  ours('french', 'exam', *FR), [('2026 (أول صفحة)', O, 'french-2026-scheme'), *ours('french', 'scheme', *(y for y in FR[1:] if y != '2023-old'), '2020x', '2020x-old')], ours('french', 'solution', *FR)),
 ('التربية الإسلامية', 'islamic',
  [('كتاب التربية الإسلامية', K, 'islamic-book', 'islamic')],
  ours('islamic', 'exam', *ISL), [r for r in ours('islamic', 'scheme', '2025', '2023', '2022', '2021', '2020', '2020x', '2020-old', '2020x-old', '2019') if 'raqqa' not in r[2]], ours('islamic', 'solution', *ISL)),  # سلّم الرقة 2019 ناقص
 ('التربية المسيحية', 'christian', [],
  CHR('exam', '2022', '2021', '2020', '2019'), CHR('scheme', '2022', '2022-old', '2020', '2020x', '2019'), CHR('solution', '2022', '2021', '2020', '2019')),
 ('اللغة الروسية', 'russian', [('كتاب الطالب', K, 'russian-book', 'russian-book')],
  ours('russian', 'exam', '2026', '2025', '2021'), ours('russian', 'scheme', '2022', '2020', '2020x'), ours('russian', 'solution', '2026', '2025', '2021')),
 ('تكنولوجيا المعلومات', 'ict',
  [('كتاب الطالب', M, '3848', 'ict'), ('كتاب المدرّس', M, '4437', 'ict-teacher')], [], [], []),
]

ISLAMIC = ('القرآن الكريم', 'الحديث الشريف', 'العقيدة', 'العبادات', 'الأخلاق', 'السيرة والقدوة')
# حل أسئلة آخر كل وحدة: (الكتاب, بداية اسم الملف, عدد الوحدات أو أسماؤها)، ومن units_*.py. الإسلامية مع أسئلة كل الدروس، والعربي إله نماذج القصائد تحت، والمسيحية ما إلها كتاب عنا
U = {'math': [('الجبر', 'alg', 6), ('الهندسة', 'geo', 4)], 'science': [('الفيزياء والكيمياء', 'phy', 6), ('علم الأحياء', 'bio', 4)], 'social': [('التاريخ', 'his', 5), ('الجغرافية', 'geg', 5)],
     'english': [('', 'eng', ('Review 1 (كتاب الطالب)', 'Progress Test 1 (كتاب الأنشطة)', 'Review 2 (كتاب الطالب)', 'Progress Test 2 (كتاب الأنشطة)'))], 'french': [('كتاب الأنشطة', 'fra', 6)], 'russian': [('', 'rus', ('أسئلة المراجعة',))], 'ict': [('', 'ict', 6)],
     'islamic': [('', 'isl', ISLAMIC)]}
# أسئلة تدريب من عنا حسب المواضيع الأكثر تكراراً: من drill_*.py
T = {'math': [('الرياضيات', 'maths')], 'science': [('الفيزياء والكيمياء', 'physics'), ('علم الأحياء', 'biology')], 'social': [('التاريخ', 'history'), ('الجغرافية', 'geography')],
     **{k: [('ورقة التدريب', k)] for k in 'arabic english french islamic christian russian'.split()}}

# نماذج امتحانية من عنا لكل قصيدة من كتاب العربي: من drill_arabic.py. يلي ما إجت بالدورات إلها نموذجين
MODELS = [(f'{name} {i}' if n > 1 else name, f'{stem}-{i}') for name, stem, n in (
    ('ملحمة ميسلون', 'maysaloun', 2), ('التوءمان', 'tawaman', 2), ('سأقاوم', 'saqawim', 2), ('المعلّم', 'muallim', 2), ('شيم عربيّة', 'shiyam', 2), ('الشاعر الصبّ', 'sabb', 2), ('يا قلب', 'qalb', 2), ('الفاتنة', 'fatina', 2),
    ('رفيقة الدرب', 'darb', 2), ('مناجاة طائر', 'tair', 2), ('مدينة الغد', 'ghad', 2), ('الناعورة', 'naoura', 1), ('روائع الآثار', 'athar', 1), ('روعة البيان', 'bayan', 1), ('اليوم الأغرّ', 'aghar', 1),
    ('الأمّ', 'umm', 1), ('وذي رحم', 'rahim', 1), ('تحيّة إلى الشباب', 'shabab', 1)) for i in range(1, n + 1)]

FILES = {}  # اسم الملف عنا -> مكانه عالجهاز

def link(src, fid, name):
    path = SRC / src / f'{fid}.pdf'
    assert path.open('rb').read(5) == b'%PDF-', path
    assert name not in FILES and path not in FILES.values(), (name, path)
    FILES[name] = path
    return RELEASE + name

def a(url, text):
    return f'<a href="{html.escape(url)}">{text}</a>'

def both(fid, pdf, text):
    # أوراقنا إلها صفحة قراءة بمجلد r من syria-grade9-site/src/web.py
    return f'<span class="two">{a(f"r/{fid}.html", text)}<a href="{html.escape(pdf)}" aria-label="تحميل {text} PDF">PDF</a></span>'

LESSONS = dict(math=(('الجبر', 'algebra', 6), ('الهندسة', 'geometry', 4)), science=(('الفيزياء والكيمياء', 'physics', 6), ('علم الأحياء', 'biology', 4)), social=(('التاريخ', 'history', 5), ('الجغرافية', 'geography', 5)))
def extra(key):
    row = lambda kind, title, rows: f'<h3>{title}</h3><p class="years {kind}">' + ''.join(both(fid, link(O, fid, f'{key}-{kind}-{fid}.pdf'), text) for text, fid in rows) + '</p>'
    o = ''.join(row('lesson', f'شرح {book} وحدة وحدة <small>(شرح، وحل الكتاب، وأسئلة الدورات، وآخر صفحة ملخّص)</small>', [(f'الوحدة {i}', f'{stem}-unit{i}') for i in range(1, n + 1)]) for book, stem, n in LESSONS.get(key, ()))
    if key == 'math': o = row('review', 'المراجعة الشاملة للجبر <small>(كل أسئلة الكتاب والدورات، وآخر صفحة ملخّص)</small>', [('الوحدة 1: الأسئلة', 'algebra-unit1-review'), ('الوحدة 1: مع الأجوبة وسلالم التصحيح', 'algebra-unit1-review-solution')]) + o
    for book, pre, n in U.get(key, []):
        names = [f'الوحدة {i}' for i in range(1, n + 1)] if isinstance(n, int) else n
        o += row('unit', 'حل أسئلة كل الدروس' if key == 'islamic' else 'حل أسئلة آخر الوحدات' + (f': {book}' if book else ''), [(t, f'{pre}-u{i}') for i, t in enumerate(names, 1)])
    if key == 'islamic': o += row('bank', 'بنك أسئلة مع الحل <small>(من خارج أسئلة الكتاب)</small>', [(t, f'isl-bank{i}') for i, t in enumerate(ISLAMIC, 1)])
    if key == 'arabic':
        o += row('model', 'نماذج امتحانيّة للقصائد: الأسئلة <small>(من عنا على نمط آخر الدورات، مش أوراق وزارة)</small>', [(t, f'arabic-model-{s}-exam') for t, s in MODELS])
        o += row('model', 'نماذج امتحانيّة للقصائد: الحل', [(t, f'arabic-model-{s}-solution') for t, s in MODELS])
    return o + (row('drill', 'أسئلة تدريب مع أجوبتها <small>(من عنا، حسب المواضيع الأكثر تكراراً بالدورات)</small>', [(t, f'{k}-drill') for t, k in T[key]]) if key in T else '')

def years(key, kind, title, rows):
    chips, seen = [], {}
    for text, src, fid in rows:
        y = text[:4]
        seen[y] = seen.get(y, 0) + 1
        pdf = link(src, fid, f'{key}-{kind}-{y}-{seen[y]}.pdf')
        chips.append(both(fid, pdf, text) if src == O else a(pdf, text))
    return f'<h3>{title}</h3><p class="years {kind}">{"".join(chips)}</p>' if rows else ''

def subject(title, key, books, papers, schemes, solutions):
    out = []
    for text, src, fid, name in books:
        url = link(src, fid, f'{key}-book-{name}.pdf')
        out.append(a(url, f'<b>{text}</b><span>{(SRC / src / f"{fid}.pdf").stat().st_size / 1e6:.1f} ميغا</span>'))
    # ورقة واحدة بوجهين لكل مادة إلها امتحان: من zubda.py
    zubda = '' if key == 'ict' else f'<h3>الزبدة <small>(كل المادة بورقة وحدة، خدها معك قبل الامتحان)</small></h3><p class="years zubda">{both(f"{key}-zubda", link(O, f"{key}-zubda", f"{key}-zubda.pdf"), f"زبدة {title}")}</p>'
    return (f'<section id="{key}"><h2>{title}</h2>' + (f'<div class="books">{"".join(out)}</div>' if out else '') + zubda
            + years(key, 'exam', 'أسئلة الدورات', papers) + years(key, 'scheme', 'سلالم التصحيح الرسمية', schemes)
            + years(key, 'answer', 'حلولنا', [r for r in solutions if r[1] == O])
            + years(key, 'solution', 'حلول المدرّسين', [r for r in solutions if r[1] != O]) + extra(key) + '</section>')

body = ''.join(subject(*s) for s in S)
count = dict(zip(('BOOKS', 'EXAMS', 'SCHEMES', 'SOLUTIONS'), (sum(len(s[i]) for s in S) for i in range(2, 6))), UNITS=sum(n if isinstance(n, int) else len(n) for b in U.values() for *_, n in b), DRILLS=sum(map(len, T.values())), MODELS=len(MODELS))
page = (HERE / 'template.html').read_text(encoding='utf-8')
for k, v in {'BODY': body, 'NAV': ''.join(a('#' + s[1], s[0]) for s in S), **count}.items():
    assert '{{' + k + '}}' in page, k
    page = page.replace('{{' + k + '}}', str(v))
(HERE / 'index.html').write_text(page, encoding='utf-8', newline='\n')
assert page.count('href="http') == page.count(RELEASE) == len(FILES), 'في رابط برّاني'
print(count, 'files', len(FILES), 'MB', round(sum(p.stat().st_size for p in FILES.values()) / 1e6))
if 'files' in sys.argv:
    for name, path in FILES.items(): print(f'{name}\t{path}')
