# -*- coding: utf-8 -*-
"""Ghép part3_template.md + data/part3_generated.md thành 03_Danh_sach_bai_trong_diem.md (chạy từ thư mục gốc repo)."""
import os, re
BASE = os.path.join(os.getcwd(), 'LO_TRINH_DSA_7_NGAY')
tpl = open(os.path.join(BASE, 'data', 'scripts', 'part3_template.md'), encoding='utf-8').read()
gen = open(os.path.join(BASE, 'data', 'part3_generated.md'), encoding='utf-8').read()
for key in ('MASTER', 'SCHEMAS', 'GHEP', 'NBD', 'TC', 'RESERVE', 'STATS'):
    m = re.search(r'<!-- BEGIN:%s -->\n(.*?)<!-- END:%s -->' % (key, key), gen, re.S)
    assert m, key
    assert tpl.count('{{%s}}' % key) == 1, key
    block = m.group(1).rstrip()
    if key == 'STATS':
        block = re.sub(r'(\d)\.(\d)(?!\d)', r'\1,\2', block)  # số thập phân kiểu Việt Nam
    tpl = tpl.replace('{{%s}}' % key, block)
assert '{{' not in tpl
open(os.path.join(BASE, '03_Danh_sach_bai_trong_diem.md'), 'w', encoding='utf-8').write(tpl)
print('ok', len(tpl.splitlines()), 'lines')
