# -*- coding: utf-8 -*-
"""Sinh bảng cho Phần 3 từ selection_spec.py + dữ liệu đã ghép.

Cách chạy (từ thư mục gốc repo):
  python3 -I LO_TRINH_DSA_7_NGAY/data/scripts/render_part3.py
Kết quả:
  LO_TRINH_DSA_7_NGAY/data/part3_generated.md   (các bảng được chèn vào 03_Danh_sach_bai_trong_diem.md)
  LO_TRINH_DSA_7_NGAY/data/bai_trong_diem.csv
"""
import csv, os, re, sys, statistics as st, collections, importlib.util
import openpyxl

ROOT = os.getcwd()
BASE = os.path.join(ROOT, 'LO_TRINH_DSA_7_NGAY')
spec_path = os.path.join(BASE, 'data', 'scripts', 'selection_spec.py')
s = importlib.util.spec_from_file_location('selection_spec', spec_path)
spec = importlib.util.module_from_spec(s); s.loader.exec_module(spec)

rows = {int(r['id']): r for r in csv.DictReader(open(os.path.join(BASE, 'data', 'dsa_3711_chu_de_rating.csv'), encoding='utf-8'))}
nc = {int(r['id']): r for r in csv.DictReader(open(os.path.join(BASE, 'data', 'neetcode150_blind75.csv'), encoding='utf-8'))}
links = {}
ws = openpyxl.load_workbook(os.path.join(ROOT, 'LeetCode_DSA_Python_3711_Theo_Doi_Tao_Bai_Giang.xlsx'), read_only=True)['Danh muc DSA']
for r in ws.iter_rows(min_row=6, values_only=True):
    if r[2] is not None: links[int(r[2])] = r[10]
for _i, _l in list(links.items()):
    if 'problemset/?search' in (_l or '') and _i in rows:  # Excel chỉ có link tìm kiếm: dựng slug từ tên bài
        _slug = re.sub(r'-+', '-', re.sub(r'[^a-z0-9 -]', '', rows[_i]['title'].lower()).strip().replace(' ', '-'))
        links[_i] = f'https://leetcode.com/problems/{_slug}/'

ORDER = ["N1", "S01", "S02", "S03", "S04", "S05", "S23", "S06", "S07", "S08", "S09", "S10", "S11", "S12", "S18",
         "N3", "S13", "S14", "S15", "S17", "S16", "S19", "S20", "S21", "S22", "S24", "S25", "S26", "S27", "S28"]
ROLE_ORDER = ["KD", "NEO", "DC", "BT", "DCH", "GHEP", "NBD", "TC"]
ROLE_VI = {"KD": "Khởi động", "NEO": "Neo (kiến thức mới)", "DC": "Củng cố (đồng cấu)", "BT": "Biến thể (mở rộng)",
           "DCH": "Đối chứng (ranh giới)", "GHEP": "Nâng cao (ghép)", "NBD": "Nhận diện (plan-only)", "TC": "Tùy chọn"}
ROLE_SHORT = {"KD": "Khởi động", "NEO": "Neo", "DC": "Củng cố", "BT": "Biến thể", "DCH": "Đối chứng", "GHEP": "Ghép"}
SCH = {x['code']: x for x in spec.SCHEMAS}
assert set(ORDER) == set(SCH), set(ORDER) ^ set(SCH)

def info(i):
    r = rows[i]
    return r
def title_link(i):
    r = rows[i]
    return f"[{i}. {r['title']}]({links[i]})"
def nb(i):
    r = rows[i]
    if r['notebook_status'] == 'Đã có notebook' and r['notebook_file']:
        return f"[✓](../{r['notebook_file']})"
    return "—"
def ncflag(i):
    x = nc.get(i)
    if not x: return ""
    return "NC150" + (" · B75" if x['blind75'] == '1' else "") if x['neetcode150'] == '1' else ("B75" if x['blind75'] == '1' else "")
def diff(i):
    r = rows[i]; d = r['difficulty']
    return d + (f" · {r['rating']}" if r['rating'] else "")

# ---- xác định schema/vai trò chính cho mỗi id ----
occ = collections.defaultdict(list)  # id -> [(schema, role, item)]
for code in ORDER:
    for it in SCH[code]['items']:
        occ[it['id']].append((code, it['role'], it))
primary = {}
for i, lst in occ.items():
    own = [x for x in lst if x[1] in ("KD", "NEO", "DC", "BT", "NBD", "TC")]
    if own:
        primary[i] = own[0]
    elif any(x[1] == "GHEP" for x in lst):
        primary[i] = [x for x in lst if x[1] == "GHEP"][0]
    else:  # chỉ xuất hiện ở vai trò đối chứng: gán cho schema học muộn nhất
        primary[i] = max(lst, key=lambda x: (SCH[x[0]]['day'], ORDER.index(x[0])))
MAIN_ROLES = {"KD", "NEO", "DC", "BT", "DCH", "GHEP"}
main_ids = [i for i in primary if primary[i][1] in MAIN_ROLES]
nbd_ids = [i for i in primary if primary[i][1] == "NBD"]
tc_ids = [i for i in primary if primary[i][1] == "TC"]
reserve_ids = [x[0] for x in spec.RESERVE]
assert not (set(primary) & set(reserve_ids)), set(primary) & set(reserve_ids)
for i in primary: assert i in rows, i

def day_of(i):
    code, role, it = primary[i]
    if role == "GHEP": return spec.GHEP_DAY[i]
    return SCH[code]['day']

# ---- thứ tự học tổng ----
seq = []
for code in ORDER:
    items = sorted(SCH[code]['items'], key=lambda it: ROLE_ORDER.index(it['role']))
    for it in items:
        i = it['id']
        if primary[i][0] == code and primary[i][1] == it['role'] and it['role'] in MAIN_ROLES and it['role'] != "GHEP":
            seq.append((SCH[code]['day'], code, it['role'], i))
ghep = [i for i in main_ids if primary[i][1] == "GHEP"]
for i in sorted(ghep, key=lambda x: (spec.GHEP_DAY[x], x)):
    seq.append((spec.GHEP_DAY[i], "Ghép", "GHEP", i))
seq.sort(key=lambda x: (x[0], 0 if x[1] != "Ghép" else 1))

out = []
P = out.append
P("<!-- BEGIN:MASTER -->")
P("| STT | Ngày | Schema | Vai trò | Bài | Độ khó · rating | Notebook | NeetCode |")
P("|---|---|---|---|---|---|---|---|")
for k, (d, code, role, i) in enumerate(seq, 1):
    P(f"| {k} | {d} | {code} | {ROLE_SHORT[role]} | {title_link(i)} | {diff(i)} | {nb(i)} | {ncflag(i)} |")
P("<!-- END:MASTER -->")
P("")

# ---- khối chi tiết theo schema ----
P("<!-- BEGIN:SCHEMAS -->")
for code in ORDER:
    sc = SCH[code]
    P(f"### {code} · {sc['name']}")
    P("")
    P(f"*Ngày {sc['day']} · Tiên quyết của schema: {sc['prereq']}*")
    P("")
    neos = [it for it in sc['items'] if it['role'] == "NEO"]
    for it in neos:
        i = it['id']; r = rows[i]
        P(f"**Bài neo: {title_link(i)}** — {diff(i)} · notebook {nb(i)}" + (f" · {ncflag(i)}" if ncflag(i) else ""))
        P("")
        P(f"- **Dạng và kiến thức đại diện:** {it['dang']}")
        P(f"- **Lý do chọn:** {it['lydo']}")
        P(f"- **Kiến thức tiên quyết:** {it['tienquyet']}")
        P(f"- **Vai trò trong lộ trình:** bài hình thành kiến thức mới (neo)")
        P("")
    others = sorted([it for it in sc['items'] if it['role'] != "NEO"], key=lambda it: ROLE_ORDER.index(it['role']))
    if others:
        P("| Loại | Bài | Độ khó · rating | Notebook | Điểm mới / vì sao chọn |")
        P("|---|---|---|---|---|")
        for it in others:
            i = it['id']
            shared = ""
            if primary[i][0] != code or primary[i][1] != it['role']:
                pc, pr, _ = primary[i]
                shared = f" *(dùng chung, xem {pc if pr != 'GHEP' else 'mục Ghép'})*" if pr != "GHEP" or pc != code else ""
            if it['role'] == "GHEP" and primary[i][0] == code:
                shared = " *(xem mục Ghép)*"
            P(f"| {ROLE_VI[it['role']]} | {title_link(i)}{shared} | {diff(i)} | {nb(i)} | {it['note']} |")
        listed = {it['id'] for it in sc['items']}
        for gi in sorted(ghep, key=lambda x: (spec.GHEP_DAY[x], x)):
            if gi not in listed and code in re.findall(r'[SN]\d\d?', spec.GHEP_SCHEMAS[gi]):
                P(f"| {ROLE_VI['GHEP']} | {title_link(gi)} *(bài Ghép của {primary[gi][0]}, ngày {spec.GHEP_DAY[gi]})* | {diff(gi)} | {nb(gi)} | {primary[gi][2]['note']} |")
        for ri, rsch, rnote in spec.RESERVE:
            if code in re.findall(r'[SN]\d\d?', rsch):
                P(f"| Nâng cao (kiểm tra, chưa mở) | {title_link(ri)} | {diff(ri)} | {nb(ri)} | Thuộc kho Hard dự bị: không luyện trước, dùng để kiểm tra chuyển giao (Phần 5). {rnote}. |")
        P("")
P("<!-- END:SCHEMAS -->")
P("")

# ---- bảng Ghép ----
P("<!-- BEGIN:GHEP -->")
P("| Ngày | Bài | Độ khó · rating | Ghép các schema | Notebook | Ý chính |")
P("|---|---|---|---|---|---|")
for i in sorted(ghep, key=lambda x: (spec.GHEP_DAY[x], x)):
    P(f"| {spec.GHEP_DAY[i]} | {title_link(i)} | {diff(i)} | {spec.GHEP_SCHEMAS[i]} | {nb(i)} | {primary[i][2]['note']} |")
P("<!-- END:GHEP -->")
P("")

# ---- kho nhận diện ----
P("<!-- BEGIN:NBD -->")
P("| Từ ngày | Bài | Độ khó | Schema đúng (ẩn khi làm) | Dấu hiệu cần nhận ra |")
P("|---|---|---|---|---|")
for i in sorted(nbd_ids, key=lambda x: (day_of(x), ORDER.index(primary[x][0]))):
    code = primary[i][0]
    d = 6 if i == 1696 else day_of(i)
    P(f"| {d} | {title_link(i)} | {rows[i]['difficulty']} | {code} | {primary[i][2]['note'].replace('Nhận diện: ', '').replace('Nhận diện (từ ngày 6): ', '')} |")
P("<!-- END:NBD -->")
P("")

# ---- tùy chọn ----
P("<!-- BEGIN:TC -->")
P("| Schema | Bài | Độ khó | Vì sao đáng làm nếu dư thời gian |")
P("|---|---|---|---|")
for i in sorted(tc_ids, key=lambda x: ORDER.index(primary[x][0])):
    P(f"| {primary[i][0]} | {title_link(i)} | {diff(i)} | {primary[i][2]['note']} |")
P("<!-- END:TC -->")
P("")

# ---- kho Hard dự bị ----
P("<!-- BEGIN:RESERVE -->")
P("| Bài | Độ khó · rating | Schema cần dùng | Notebook | Ghi chú |")
P("|---|---|---|---|---|")
for i, sch, note in spec.RESERVE:
    P(f"| {title_link(i)} | {diff(i)} | {sch} | {nb(i)} | {note} |")
P("<!-- END:RESERVE -->")
P("")

# ---- thống kê ----
def est(i, role):
    d = rows[i]['difficulty']
    if role == "KD": return 8
    if role == "NEO": return {"Easy": 30, "Medium": 50, "Hard": 70}[d]
    if role == "GHEP": return {"Easy": 25, "Medium": 35, "Hard": 50}[d]
    return {"Easy": 12, "Medium": 25, "Hard": 45}[d]
roles_main = collections.Counter(primary[i][1] for i in main_ids)
dcount = collections.Counter(rows[i]['difficulty'] for i in main_ids)
nbcount = sum(rows[i]['notebook_status'] == 'Đã có notebook' for i in main_ids)
ncc = sum(1 for i in main_ids if i in nc and nc[i]['neetcode150'] == '1')
b75 = sum(1 for i in main_ids if i in nc and nc[i]['blind75'] == '1')
mins = sum(est(i, primary[i][1]) for i in main_ids)
nbd_min = 5 * len(nbd_ids)
per_day = collections.Counter()
for i in main_ids: per_day[day_of(i)] += est(i, primary[i][1])
rated = [int(rows[i]['rating']) for i in main_ids if rows[i]['rating']]
# độ bao phủ nhãn
GENERIC = {'Array','String','Math','Matrix','Simulation','Enumeration','Design','Brainteaser','Interactive','Iterator','Data Stream','Recursion'}
ALT = {'Manacher','Extended KMP','Aho-Corasick','Range Query','Tournament Sort','Algorithm X','Dancing Links','K-D Tree','Binary Lifting','Graph Coloring','A* Search','Heuristic Search','Planar Graph','Triangulation','Persistent Data Structure','Sqrt Decomposition','Cartesian Tree'}
def tech(r):
    return set(t for t in r['tags'].split('; ') if t) - GENERIC - ALT
sel_tags = set().union(*[tech(rows[i]) for i in main_ids])
tagged = [r for r in rows.values() if r['tags'] and 'Pandas' not in r['tags']]
cov = collections.Counter(); tot = collections.Counter()
for r in tagged:
    tot[r['difficulty']] += 1
    if tech(r) <= sel_tags: cov[r['difficulty']] += 1
t1_tags = set()
for r in tagged:
    if r['scope_tier_adjusted'] == 'T1': t1_tags |= tech(r)
missing = sorted(t1_tags - sel_tags)

P("<!-- BEGIN:STATS -->")
P(f"| Chỉ số | Giá trị |")
P(f"|---|---|")
P(f"| Bài chính (khởi động + neo + củng cố + biến thể + đối chứng + ghép) | **{len(main_ids)}** |")
P(f"| …theo vai trò | khởi động {roles_main['KD']} · neo {roles_main['NEO']} · củng cố {roles_main['DC']} · biến thể {roles_main['BT']} · đối chứng {roles_main['DCH']} · ghép {roles_main['GHEP']} |")
P(f"| …theo độ khó | Easy {dcount['Easy']} · Medium {dcount['Medium']} · Hard {dcount['Hard']} |")
P(f"| …đã có notebook trong repo | {nbcount}/{len(main_ids)} |")
P(f"| …thuộc NeetCode 150 / Blind 75 | {ncc} / {b75} |")
P(f"| …có rating (bài thi đấu) | {len(rated)} bài, trung vị {int(st.median(rated)) if rated else '-'} |")
P(f"| Kho nhận diện (plan-only) | {len(nbd_ids)} bài × 5 phút ≈ {nbd_min/60:.1f} giờ |")
P(f"| Tùy chọn | {len(tc_ids)} bài |")
P(f"| Kho Hard dự bị (không luyện trước) | {len(reserve_ids)} bài |")
P(f"| Thời gian ước tính cho bài chính | ≈ {mins/60:.1f} giờ (neo: Easy 30′ / Medium 50′ / Hard 70′; bài khác: 12′ / 25′ / 45′; ghép Hard 50′; khởi động 8′) |")
P(f"| Phân bổ theo ngày (giờ) | " + " · ".join(f"N{d}: {per_day[d]/60:.1f}" for d in sorted(per_day)) + " |")
core_ids = [i for i in main_ids if primary[i][1] in ("NEO", "DC", "DCH", "GHEP")]
core_min = sum(est(i, primary[i][1]) for i in core_ids)
core_day = collections.Counter()
for i in core_ids: core_day[day_of(i)] += est(i, primary[i][1])
P(f"| Lộ trình tối thiểu (bỏ khởi động và biến thể) | {len(core_ids)} bài ≈ {core_min/60:.1f} giờ · " + " · ".join(f"N{d}: {core_day[d]/60:.1f}" for d in sorted(core_day)) + " |")
P(f"| Nhãn kỹ thuật được bài chính bao phủ | {len(sel_tags)} nhãn |")
P(f"| Bài trong 3.626 bài có nhãn mà mọi nhãn kỹ thuật đều đã gặp trong bài chính | Easy {cov['Easy']}/{tot['Easy']} ({100*cov['Easy']/tot['Easy']:.0f}%) · Medium {cov['Medium']}/{tot['Medium']} ({100*cov['Medium']/tot['Medium']:.0f}%) · Hard {cov['Hard']}/{tot['Hard']} ({100*cov['Hard']/tot['Hard']:.0f}%) |")
P(f"| Nhãn kỹ thuật thuộc T1 nhưng không có trong bài chính | {', '.join(missing) if missing else 'không có'} |")
P("<!-- END:STATS -->")

open(os.path.join(BASE, 'data', 'part3_generated.md'), 'w', encoding='utf-8').write("\n".join(out) + "\n")

with open(os.path.join(BASE, 'data', 'bai_trong_diem.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['nhom', 'thu_tu', 'ngay', 'schema', 'vai_tro', 'id', 'title', 'difficulty', 'rating', 'notebook_file', 'neetcode150', 'blind75', 'link'])
    for k, (d, code, role, i) in enumerate(seq, 1):
        r = rows[i]; x = nc.get(i, {})
        w.writerow(['chinh', k, d, code if code != 'Ghép' else spec.GHEP_SCHEMAS[i], role, i, r['title'], r['difficulty'], r['rating'], r['notebook_file'], x.get('neetcode150', ''), x.get('blind75', ''), links[i]])
    for grp, ids in (('nhan_dien', nbd_ids), ('tuy_chon', tc_ids)):
        for i in ids:
            r = rows[i]; x = nc.get(i, {})
            w.writerow([grp, '', 6 if i == 1696 else day_of(i), primary[i][0], primary[i][1], i, r['title'], r['difficulty'], r['rating'], r['notebook_file'], x.get('neetcode150', ''), x.get('blind75', ''), links[i]])
    for i, sch, note in spec.RESERVE:
        r = rows[i]; x = nc.get(i, {})
        w.writerow(['du_bi_kiem_tra', '', 7, sch, 'RESERVE', i, r['title'], r['difficulty'], r['rating'], r['notebook_file'], x.get('neetcode150', ''), x.get('blind75', ''), links[i]])

print('main', len(main_ids), dict(roles_main), dict(dcount), 'nb', nbcount, 'nc150', ncc, 'b75', b75)
print('minutes', mins, 'hours', round(mins/60, 1), 'per day', {d: round(v/60, 1) for d, v in sorted(per_day.items())})
print('nbd', len(nbd_ids), 'tc', len(tc_ids), 'reserve', len(reserve_ids))
print('coverage', {d: f"{cov[d]}/{tot[d]}" for d in tot}, 'missing T1 tags', missing)
