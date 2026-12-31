"""يبني index.html من الجدول تحت. كل الروابط لملفاتنا بإصدار grade9 على جيت هاب."""
import html, sys
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE.parent / '9'
RELEASE = 'https://github.com/daftarsy/daftarsy.github.io/releases/download/grade9/'
M, N, C, D, K, O = 'minhaji', 'ninth', 'scans', 'drive', 'cuts', 'ours'  # ours: حلولنا، من exam_papers.py بمجلد syria-grade9-site/src

G19 = [('damascus', 'دمشق'), ('rif', 'ريف دمشق'), ('aleppo', 'حلب'), ('homs', 'حمص'), ('hama', 'حماة'), ('latakia', 'اللاذقية'), ('tartus', 'طرطوس'),
       ('daraa', 'درعا'), ('quneitra', 'القنيطرة'), ('hasakah', 'الحسكة'), ('raqqa', 'الرقة'), ('sweida', 'السويداء'), ('deir', 'دير الزور'), ('idlib', 'إدلب')]
# (المادة, معرّف, كتب [(اسم, مصدر, رقم, اسم الملف)], أسئلة الدورات [(سنة, ...)], سلالم, حلول: مصدر O حلولنا والباقي للمدرّسين)
S = [
 ('الرياضيات', 'math',
  [('كتاب الجبر', M, '3779', 'algebra'), ('كتاب الهندسة', M, '3780', 'geometry'), ('دليل المعلم', M, '4251', 'math-teacher')],
  [('2026', O, 'math-2026-exam'), ('2025', O, 'math-2025-exam'), ('2024', O, 'math-2024-exam'),
   ('2023', O, 'math-2023-exam'), ('2022', O, 'math-2022-exam'), ('2021', O, 'math-2021-exam'), ('2021 الاستثنائية', O, 'math-2021x-exam'),
   ('2020', O, 'math-2020-exam'), ('2020 الاستثنائية', O, 'math-2020x-exam'), *((f'2019 {g}', O, f'math-2019-{k}-exam') for k, g in G19)],
  [('2026', O, 'math-2026-scheme'), ('2025', O, 'math-2025-scheme'), ('2024', O, 'math-2024-scheme'),
   ('2023', O, 'math-2023-scheme'), ('2022', O, 'math-2022-scheme'), ('2021', O, 'math-2021-scheme'), ('2020', O, 'math-2020-scheme'), ('2020 الاستثنائية', O, 'math-2020x-scheme'),
   *((f'2019 {g}', O, f'math-2019-{k}-scheme') for k, g in G19), ('2019 طرطوس المكفوفون', O, 'math-2019-blind-scheme'), ('2018 دمشق', O, 'math-2018-damascus-scheme'), ('2018 حلب', O, 'math-2018-aleppo-scheme'), ('2018 حمص', O, 'math-2018-homs-scheme'),
   ('2018 حماة', O, 'math-2018-hama-scheme'), ('2018 إدلب', O, 'math-2018-idlib-scheme'), ('2018 درعا', O, 'math-2018-daraa-scheme'), ('2018 السويداء', O, 'math-2018-sweida-scheme')],
  [*((str(y), O, f'math-{y}-solution') for y in range(2026, 2020, -1)), ('2021 الاستثنائية', O, 'math-2021x-solution'), ('2020', O, 'math-2020-solution'), ('2020 الاستثنائية', O, 'math-2020x-solution'), *((f'2019 {g}', O, f'math-2019-{k}-solution') for k, g in G19)]),
 ('اللغة العربية', 'arabic',
  [('كتاب الطالب', K, 'arabic-book', 'arabic'), ('كتاب المدرّس', M, '4433', 'arabic-teacher')],
  [('2026', C, 'arabic-2026'), ('2025', D, '1tEEGbVL-OZv4hrCaB6SSg8_0lYz36ClX'), ('2024', C, 'arabic-2024'), ('2023', C, 'arabic-2023'),
   ('2022', C, 'arabic-2022'), ('2021', D, '19kqZymtQXeXU5SVhJEi5elysAxAXUZ5p'), ('2020', C, 'arabic-2020'), ('2020 نظام قديم', C, 'arabic-2020-old'), ('2019 كل المحافظات', D, '14kNgcSbD1XPgsWA_6H66iGRnpdCoXpii')],
  [('2026', D, '17pUEBI8P5jK_iXScZ5IVnSfFacbYCN64'), ('2025', D, '1jzuJB9rVCKchCx-TQwJerEAYTUQ9oPjQ'), ('2024', N, '1-CMqrND0hV0ww0wrYL60JiNQSUm28xps'),
   ('2023', D, '1lKSIu3mdhDjRomFXQ5jHwljW7ire8CVM'), ('2022', N, '1JPH3VCtarnVCWKoWiSOIVa4sZfVAzfkD'), ('2021', K, 'arabic-2021-scheme'), ('2020', N, '1tQJcRSYg5bpKzPUqYdeMwSe2URwTCEsO'),
   ('2020 الاستثنائية', N, '1SBcOHpk-ANxwo8DDbAVRgdriS1nw2ufW'), ('2020 نظام قديم', N, '1ntjwKC6jIIHkDtt19rP4M6kNXPUebWfz'),
   ('2020 قديم استثنائية', N, '1L9Dp7SehdMqFioCKswd_WzD6EwD4Xql6'), ('2019 كل المحافظات', D, '1CiW1_cPX19KvEjuzsT1HGE_ifKM0gZma'), ('2018 دمشق', M, '3915'), ('2018 حلب', M, '3911'), ('2018 حمص', M, '3913'), ('2018 حماة', M, '3912'),
   ('2018 إدلب', M, '3909'), ('2018 درعا', M, '3914'), ('2018 السويداء', M, '3910'), ('2018 دير الزور', M, '3916')],
  [('2026', N, '1nwVq-kiKgCzOc3LA0qqNU9Qz426My6Bb'), ('2024', N, '1zY6TK3Db7aX5P9BBmydIVxEP96W0_SJe'), ('2023', N, '1kpiS0irMilWD6VF5GNOeHx3QL6fgC9I6'),
   ('2022', N, '1H8jMp_sZmxFdmsWq_U_xytURKHeHILKz')]),
 ('العلوم العامة', 'science',
  [('كتاب الفيزياء والكيمياء', K, 'physics-chemistry-book', 'physics-chemistry'), ('كتاب علم الأحياء والأرض', K, 'biology-book', 'biology'), ('دليل مدرّس الأحياء', M, '4422', 'biology-teacher')],
  [('2026', C, 'science-2026'), ('2025', C, 'science-2025'), ('2024', C, 'science-2024'),
   ('2023', C, 'science-2023'), ('2022', C, 'science-2022'), ('2021', C, 'science-2021'),
   ('2020', K, 'science-2020'), ('2020 نظام قديم', K, 'science-2020-old'), ('2019 كل المحافظات', D, '1J6YaA178zhxPWJUMtMoVNztQJW3I2Dpq')],
  [('2026 أحياء', N, '14JlTTEsIho-QdvbxE6IIw5fuZXT_Rz57'), ('2026 فيزياء وكيمياء (ناقص صفحة)', K, 'science-2026-scheme-phys'), ('2025 أحياء', K, 'science-2025-scheme-bio'),
   ('2025 فيزياء وكيمياء (ناقص صفحة)', K, 'science-2025-scheme-phys'), ('2024', N, '10e2xDciXNzCTRTME8DPjAZh_3pQunl8V'), ('2023', N, '1gsGygahBokFc1ZjHc4P9Syiq5iTFoz2y'),
   ('2022', N, '1E6CGpynEZRU1diX_SHNTPrSaziZzZGIt'), ('2021 أحياء', N, '12DCagtZ4o6hm4LtzRotljurZEint5WCV'), ('2021 فيزياء وكيمياء', N, '1CzCbLjEDDdVRjyoXRDHgp9vybOkMW_dL'),
   ('2020 أحياء', D, '1tfz1OIPpGhbToR-wVqM2txEr4GsndKhu'), ('2020 فيزياء وكيمياء', D, '1niuSwMw_55AuFUJfhdABTBSZ13s8C9yC'),
   ('2020 أحياء استثنائية', D, '195pZq_kHwKDZ_TQ5mtwOs_jLqVFpF4GP'), ('2020 فيزياء وكيمياء استثنائية', D, '1VAiW2FiHWMWgyXdIzGvNHFKKdJqmAuH7'),
   ('2020 أحياء قديم', D, '1kEYvfslR0Yue9emyFpBheKfBPAI4BlU3'), ('2020 فيزياء وكيمياء قديم', D, '147Yi2n9-eq83amhn0vLLl6ocFnifkhYk'),
   ('2020 أحياء قديم استثنائية', D, '12SoWi8K4tYUNFTRXuBONnLV4Hu9KlWNJ'), ('2020 فيزياء وكيمياء قديم استثنائية', D, '1PT0g5IF-L2Q4WHqUBS4_5moG7mtErNiG'),
   ('2019 أحياء كل المحافظات', D, '1IxCXwlXTlPuWklRdZIcCSdez8-_JIW76'), ('2019 فيزياء وكيمياء كل المحافظات', D, '1g4wuDq_UvomlJy-SWPsZBsuWAWgVRf-R')],
  [('2026 أحياء', C, 'science-2026-sol-bio'), ('2026 فيزياء وكيمياء', C, 'science-2026-sol-phys'), ('2025 أحياء', N, '1V5GfyZDUwfUCbkbraYUhO90BFgfpy8cZ'),
   ('2025 فيزياء وكيمياء', N, '1-rHCt9GWpaXNi9kziRkvDYRer-UdVnME'), ('2024', N, '10Og3igKvl9nMbzH_dNHv4EDQ84aUI4Kq'), ('2023 أحياء', C, 'science-2023-sol-bio'),
   ('2023 أحياء حل تاني', N, '1gQgridx8eT-4Drycgco70WSI2sa134ao'), ('2023 أحياء حل تالت', C, 'science-2023-sol-bio2'), ('2023 فيزياء وكيمياء', C, 'science-2023-sol-phys'),
   ('2023 فيزياء وكيمياء حل تاني', N, '1gQ56WT5QKeWo-feJ6Zl2CSLLI8VyeYdv'), ('2022 أحياء', C, 'science-2022-sol-bio'), ('2022 فيزياء وكيمياء', N, '1DgVEeuF2t3yhx912vvPXUsJhCb5DSvxs'),
   ('2022 فيزياء وكيمياء حل تاني', N, '1DgzGrK-Bhi1CwwHVESkisMiWzid_4uJ_')]),
 ('الاجتماعيات', 'social',
  [('كتاب التاريخ', K, 'history-book', 'history'), ('كتاب الجغرافية', K, 'geography-book', 'geography')],
  [('2026', C, 'social-2026'), ('2025', C, 'social-2025'), ('2024', C, 'social-2024'),
   ('2023', C, 'social-2023'), ('2022', N, '1Ci3Q_0igFspmSc_cvmwCP3Rfsdg9FDO9'), ('2021', K, 'social-2021'),
   ('2020', K, 'social-2020'), ('2020 نظام قديم', K, 'social-2020-old'), ('2019 كل المحافظات', D, '1ecisya4kthsEavomwiJZxTB4DLG6b7Q_')],
  [('2026', K, 'social-2026-scheme'), ('2025 تاريخ', D, '1p3n-2KSsOwwf_epw_fxHdrFX0KCz7X7e'), ('2024', N, '1zxH7tf0DJlJYoe252htVRm0RYsF0jE4h'), ('2023', N, '1gEjQrEwY5ySNxwK_wytCtmfbSi34dBIn'),
   ('2022', K, 'social-2022-scheme'), ('2022 وطنية نظام قديم', K, 'social-2022-old-scheme'), ('2021', D, '1dFsQO7use6I-j_Ogz5tvxlkWs3NbTVlH'),
   ('2020 تاريخ', D, '1I3c1hwdaKWRmAX5fo5Iat4pgy60sA8-r'), ('2020 جغرافية', D, '1LdZXYAP0kL9YpvAknok0LYDl08voa-0k'), ('2020 وطنية', D, '1nc_NVOKw0YT49thRsk9RBogn2pMqzNSd'),
   ('2020 الاستثنائية', K, 'social-2020x-scheme'), ('2020 تاريخ قديم', D, '1FxMZnreHmsYaEVmFBENptCPYbHLmyIgh'), ('2020 جغرافية قديم', D, '13kbO2Dgv5gChQnge0lSwmbbvkmn-nhtr'),
   ('2020 قديم استثنائية', K, 'social-2020x-old-scheme'), ('2019 تاريخ كل المحافظات', D, '1DPD72saQy_iJPq1q3cygYipS87YMxrZ7'),
   ('2019 جغرافية كل المحافظات', D, '1PKh2_IVT1jFLtniDDhbqN66BF6RSQis3'), ('2019 وطنية كل المحافظات', D, '1svTPMiqRoN2ieXYBgHBsk93FxupE0H9m')],
  [('2026', N, '1FeBt0LlizfjULGsNuygFwnFr-R56BYpy'), ('2025 تاريخ', N, '1lF4WI9lu45FjcPbVBxc1w3YUnr-Xrnji'), ('2025 جغرافية', N, '1C-kdNThDon7qTDM6G8iwoc09zz0mTL5Y'),
   ('2024', N, '1xcuRdt51eQU0bJqWqdEgOS9MLNm4Ji9E'), ('2023 تاريخ', N, '1exbJ-QJBUb8623AWAgupXIyriWFGxGkj'), ('2023 جغرافية', N, '1ejIDXxcfWROaUQQ-qTi3Sc8X-oS7_T4l'),
   ('2023 وطنية', N, '1erIOu25FXhLcYB-aqOM-ouDCt9X6crev'), ('2022', N, '1Cjl1bqAc8zFuu-FhGtOk057sSzLcNQpy'), ('2022 حل تاني', N, '1CkuD2K41EPFJJMkAz5z8SMn-HYWACXqC')]),
 ('اللغة الإنكليزية', 'english',
  [('كتاب الطالب', M, '3782', 'english'), ('كتاب الأنشطة', M, '3783', 'english-activity')],
  [('2026', C, 'english-2026'), ('2025', C, 'english-2025'), ('2024', C, 'english-2024'), ('2023', C, 'english-2023'),
   ('2022', C, 'english-2022'), ('2022 نظام قديم', C, 'english-2022-old'), ('2021', C, 'english-2021'),
   ('2020', K, 'english-2020'), ('2019 كل المحافظات', D, '1G3VQFgzFr5zYbCn5_yuiIbfneQVMs6VG')],
  [('2025', K, 'english-2025-scheme'), ('2024', K, 'english-2024-scheme'), ('2023', D, '1l0fxFwqmjRDXGO_TukuBz9_8_dlXILmd'),
   ('2022', N, '1FexKAiSxqxX56KBlJM0AiLC7YsUp3EQB'), ('2022 نظام قديم', K, 'english-2022-old-scheme'), ('2021', N, '1NBtHJJYEB0TIj-TfHtJ_eUCb0tQ8zwuy'),
   ('2020', D, '1l5cp0I0pRJEi26Hh8XfaUr1fcQDPONM7'), ('2020 الاستثنائية', K, 'english-2020x-scheme'), ('2019 كل المحافظات', D, '1DspZUeq927RDkJq4XLd16xDjM1pIkxT-')],
  [('2026', C, 'english-2026-sol'), ('2024', N, '1-lrLFgXRTQ2Hfd735f6VHAP5uDHdY5s5'), ('2023', N, '1k8XG7N0JEublNXSn6JjRJeg9EKBF1wFU'),
   ('2022', C, 'english-2022-sol'), ('2021', C, 'english-2021-sol')]),
 ('اللغة الفرنسية', 'french',
  [('كتاب الطالب', K, 'french-book', 'french'), ('كتاب الأنشطة', K, 'french-activity-book', 'french-activity')],
  [('2026', D, '1W-uClpBtV6uZ39E9xMcOErnPpvPSQERR'), ('2025', K, 'french-2025'), ('2024', C, 'french-2024'), ('2023', C, 'french-2023'), ('2023 نظام قديم', C, 'french-2023-old'),
   ('2022', C, 'french-2022'), ('2022 نظام قديم', C, 'french-2022-old'),
   ('2021', D, '1EsNhYWHUZ3cFliannyjCvCFUcd0TwpMi'), ('2020', K, 'french-2020'), ('2020 نظام قديم', K, 'french-2020-old'), ('2019 كل المحافظات', D, '1qohHAfP_OX0NrHt_qGXf6U3s_bqzCviz')],
  [('2026 (أول صفحة)', D, '170-A1OPg-J1osSueYeF8vc7-_jF0C_B3'), ('2025', K, 'french-2025-scheme'), ('2024', K, 'french-2024-scheme'), ('2023', N, '1iOduc5lII-Ja1-maqwZZuvFEENtX_87U'), ('2022', N, '1K7HaxRnF0NTuidhVcG-W8nyZ-GvzPQCS'), ('2022 نظام قديم', K, 'french-2022-old-scheme'), ('2021', D, '1c82bHSqnPpxSMTzx_iMKF0NSv0ztQE-2'),
   ('2020 الاستثنائية', C, 'french-2020x-scheme'), ('2020 قديم استثنائية', C, 'french-2020x-old-scheme'),
   ('2020', D, '1JjrCSaCG69Z-_l5OjQ3NLXYhQN6JCAhZ'), ('2020 نظام قديم', D, '17KAZjYc39X7EQcnSYSlECdHb_ZuObzku'), ('2019 كل المحافظات', D, '1g3WJNjXumrIgK8-VyO5Epcqg7ZKz8DLG')],
  [('2024', N, '1ybfOM3pDeNA-_ksgg0RfxtXtBrTYXT1a'), ('2023', N, '1hQf67YIL-dkdT-sYXNC5H17bmxNIpeY3')]),
 ('التربية الدينية', 'islamic',
  [('كتاب التربية الإسلامية', K, 'islamic-book', 'islamic')],
  [('2026', C, 'islamic-2026'), ('2026 مسيحية (طرفها مقصوص)', D, '1fvkA-VUqg6Rb8FUBkprE1xjKYirquwtm'), ('2025', C, 'islamic-2025'), ('2025 مسيحية', C, 'christian-2025'), ('2024', C, 'islamic-2024'), ('2023', C, 'islamic-2023'), ('2022', C, 'islamic-2022'),
   ('2022 مسيحية', C, 'christian-2022'), ('2021', D, '14XkcL8Iv-2KERDg3c07hKGxJLt7hnV-w'), ('2021 مسيحية', D, '154n8UxcPX-6CIV2l_38gfXN3P1Ba1AhT'), ('2020', C, 'islamic-2020'), ('2020 نظام قديم', C, 'islamic-2020-old'), ('2020 مسيحية', K, 'christian-2020'),
   ('2019 كل المحافظات', N, '1KEvF-y6eshD3bNuA0PnBmGxuQAGN5r_M'), ('2019 مسيحية كل المحافظات', D, '1-EGiJdxiCMHLqROyNXIvbZXWWl43EUQG')],
  [('2025', D, '1pkj8epMsWyICkb31BSKE11BUUKA-u8I8'), ('2023', N, '1hN2R2VIORbRiXI7hfg3qhEoroV_3rNlI'), ('2022', N, '1IFfvhHrM6FDsIMOH1VRE7JaKI1N2-Gfx'), ('2022 مسيحية', K, 'christian-2022-scheme'), ('2022 مسيحية نظام قديم', K, 'christian-2022-old-scheme'),
   ('2021', K, 'islamic-2021-scheme'), ('2020', D, '1MY2MfUw5jzx8TDaXDzJC4OcAola49OXS'),
   ('2020 الاستثنائية', C, 'islamic-2020x-scheme'), ('2020 نظام قديم', D, '11CCV04DQ4sShqJKSuHY0fUrGlgTPoVK0'), ('2020 قديم استثنائية', C, 'islamic-2020x-old-scheme'), ('2020 مسيحية', D, '1fQI3YzP3YTPt-A098XokvWXggAcbbxMp'), ('2020 مسيحية استثنائية', K, 'christian-2020x-scheme'), ('2019 كل المحافظات', N, '1aPZKNJXjXQqMrlOgzoUEDNVPG5ZxG7jl'), ('2019 مسيحية كل المحافظات', D, '1urFH_KIl2wsPms8BCp8T2PTGrhilaEDf')],
  [('2024', C, 'islamic-2024-sol'), ('2023', N, '1grXwbIGCKw6OjTKBN8m5O1HmKVmxJ8qN'), ('2023 حل تاني', C, 'islamic-2023-sol2')]),
 ('اللغة الروسية', 'russian', [('كتاب الطالب', K, 'russian-book', 'russian-book')],
  [('2026', K, 'russian-2026'), ('2025', D, '1ocmJTusBxdcxYY7Dbv8StHdL0z_pnITS'), ('2021', K, 'russian-2021')],
  [('2022', K, 'russian-2022-scheme'), ('2020', D, '1JdChmxHIG5NiZE-eNVZCAdXVCSvJsVkV'), ('2020 الاستثنائية', K, 'russian-2020x-scheme')], []),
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
        pdf = link(src, fid, f'{key}-{kind}-{y}-{seen[y]}.pdf')
        # أوراقنا إلها صفحة قراءة بمجلد r من syria-grade9-site/src/web.py
        chips.append(f'<span class="two">{a(f"r/{fid}.html", text)}<a href="{html.escape(pdf)}" aria-label="تحميل {text} PDF">PDF</a></span>' if src == O else a(pdf, text))
    return f'<h3>{title}</h3><p class="years {kind}">{"".join(chips)}</p>' if rows else ''

def subject(title, key, books, papers, schemes, solutions):
    out = []
    for text, src, fid, name in books:
        url = link(src, fid, f'{key}-book-{name}.pdf')
        out.append(a(url, f'<b>{text}</b><span>{(SRC / src / f"{fid}.pdf").stat().st_size / 1e6:.1f} ميغا</span>'))
    return (f'<section id="{key}"><h2>{title}</h2><div class="books">{"".join(out)}</div>'
            + years(key, 'exam', 'أسئلة الدورات', papers) + years(key, 'scheme', 'سلالم التصحيح الرسمية', schemes)
            + years(key, 'answer', 'حلولنا', [r for r in solutions if r[1] == O])
            + years(key, 'solution', 'حلول المدرّسين', [r for r in solutions if r[1] != O]) + '</section>')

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
