from pathlib import Path
import re
from datetime import date

ROOT=Path('.')
snapshot_date=date.today().isoformat()
def links(text):
    direct=[]
    for m in re.finditer(r'<ShopLink\s+href=["\']([^"\']*)',text,re.I):
        if m.group(1).strip(): direct.append(m.group(1).strip())
    shops=[]
    for m in re.finditer(r'https?://(?:www\.)?lilygo\.cc[^)\s"<>]*',text,re.I):
        shops.append(m.group(0).rstrip('.,'))
    direct=list(dict.fromkeys(direct))
    shops=list(dict.fromkeys(shops))
    refs=[u for u in shops if u not in direct]
    gh=list(dict.fromkeys(m.group(0).rstrip('.,;`') for m in re.finditer(r'https://github\.com/Xinyuan-LilyGO/[^)\s"<>]+',text)))
    return direct,refs,gh

supplementary={lang: sum(1 for p in (ROOT/f'{lang}/products').rglob('*.md') if p.name not in ('index.md','source-audit.md')) for lang in ('en','zh')}
supp_rows={}
for lang in ('en','zh'):
    items=[]
    for p in sorted((ROOT/f'{lang}/products').rglob('*.md')):
        if p.name in ('index.md','source-audit.md'): continue
        text=p.read_text(errors='ignore'); direct,refs,body_gh=links(text); shops=direct+refs
        marker = bool(re.search(r'\b(caution|conflict|inconsisten|different|verify|not yet|whereas)\b',text,re.I)) if lang=='en' else bool(re.search(r'冲突|不一致|差异|注意|核对|不同|暂未',text,re.I))
        items.append((str(p.relative_to(ROOT/f'{lang}/products')),len(shops),len(body_gh),marker))
    supp_rows[lang]=items

def title(text):
    m=re.search(r'^title:\s*(.+?)\s*$',text,re.M)
    return m.group(1).strip() if m else ''

def package_status(text,lang):
    h='Package Contents' if lang=='en' else '包装清单'
    m=re.search(r'^## '+re.escape(h)+r'\s*$([\s\S]*?)(?=^## |\Z)',text,re.M)
    body=m.group(1).strip() if m else ''
    if not body or 'Pending verification' in body or '待核对' in body: return 'pending'
    return 'recorded'

def review_reasons(text,shop,gh,pkg,lang,has_shoplink=True):
    reasons=[]
    if not has_shoplink: reasons.append('missing ShopLink in page header' if lang=='en' else '页面标题缺少 ShopLink')
    if len(shop)>1: reasons.append('multiple shop URLs / SKU or variant review' if lang=='en' else '存在多个购买链接，需核对 SKU 或变体')
    if not gh: reasons.append('no Xinyuan-LilyGO link' if lang=='en' else '缺少 Xinyuan-LilyGO GitHub 链接')
    if pkg=='pending': reasons.append('package contents pending source verification' if lang=='en' else '包装清单待来源核对')
    marker = r'\b(caution|conflict|inconsisten|differs|different|discrep|mismatch|verify|not yet documented|whereas|however)\b' if lang=='en' else r'冲突|不一致|差异|区别|注意|核对|不同|暂未|取决于'
    if re.search(marker,text,re.I): reasons.append('page contains an explicit caution, difference, or verification note' if lang=='en' else '页面保留了注意、差异或待核对说明')
    return reasons

def esc(s): return s.replace('|','\\|').replace('\n',' ')
def safe_url(url): return url.replace('(', '%28').replace(')', '%29').replace(' ', '%20')
def safe_route(url): return url.replace('.', '%2E')
def link_list(urls):
    if not urls:return '—'
    return '<br>'.join(f'[{i+1}]({safe_url(u)})' for i,u in enumerate(urls))

rows=[]
for p in sorted((ROOT/'en/products').rglob('index.md')):
    rel=p.relative_to(ROOT/'en/products')
    if len(rel.parts)!=3: continue
    z=ROOT/'zh/products'/rel
    et=p.read_text(errors='ignore'); zt=z.read_text(errors='ignore') if z.exists() else ''
    direct,shop_refs,gh=links(et); zdirect,zshop_refs,zgh=links(zt); shop=direct+shop_refs; pkg=package_status(et,'en')
    reasons=review_reasons(et,direct,gh,pkg,'en',bool(direct))
    if shop_refs: reasons.append(f'{len(shop_refs)} additional LILYGO URL reference(s) in page body')
    if direct != zdirect:
        reasons.append('English and Chinese ShopLink values differ or one is missing; preserve both for manual review')
    rows.append(dict(rel=str(rel.parent), en_title=title(et), zh_title=title(zt), shop=shop, shop_direct=direct, zh_shop_direct=zdirect, shop_refs=shop_refs, gh=gh, pkg=pkg, reasons=reasons,
                     en_page='/en/products/'+str(rel.parent)+'/', zh_page='/zh/products/'+str(rel.parent)+'/'))

shared={}
for r in rows:
    for u in r['shop_direct']:
        shared.setdefault(u,[]).append(r['rel'])
for r in rows:
    same=[]
    for u in r['shop_direct']:
        if len(shared.get(u,[]))>1:
            same.extend(x for x in shared[u] if x!=r['rel'])
    if same:
        r['reasons'].append('purchase link shared with '+', '.join(sorted(set(same)))+'; verify variant/SKU mapping')

def render(lang):
    en=lang=='en'
    if en:
        lines=['---','title: Product source audit','show_source: false','---','', '# Product Source Audit', '',
        f'> Scope: all product pages under `en/products/{{series}}/{{product}}/index.md` and their mirrored Chinese pages. This report is generated from the repository snapshot on {snapshot_date}. It records links already present in the pages. Online availability, current SKU selections, and package contents still require human verification.', '',
        '## Trusted source policy', '',
        '- A LILYGO shop URL already present in a product page is recorded as the purchase source.',
        '- A link under `https://github.com/Xinyuan-LilyGO/` is recorded as the product or software source.',
        '- Existing caution, difference, and mapping notes remain in the product pages. Rows below flag them for follow-up instead of resolving them silently.', '',
        '## Summary', '',
        f'- Product pages audited: **{len(rows)}** in English and **{len(rows)}** in Chinese.',
        f'- Supplementary product documents scanned: **{supplementary["en"]}** English and **{supplementary["zh"]}** Chinese Markdown files.',
        f'- Pages with a non-empty English ShopLink in the page header: **{sum(bool(r["shop_direct"]) for r in rows)}**.',
        f'- Pages with a non-empty Chinese ShopLink in the page header: **{sum(bool(r["zh_shop_direct"]) for r in rows)}**.',
        f'- Pages with an Xinyuan-LilyGO link: **{sum(bool(r["gh"]) for r in rows)}**.',
        f'- Pages with a recorded package list or package image: **{sum(r["pkg"]=="recorded" for r in rows)}**.',
        f'- Pages whose package contents remain pending: **{sum(r["pkg"]=="pending" for r in rows)}**.', '',
        '## Sales variant grouping', '',
        '- Independent hardware pages: T-Pico 2350, T-Pico Pro, and T-Pico C3; T-Connect Pro and T-Connect Pro Lite; T-Panel S3 RS485, CANFD, and Lite; T3-S3 E-Paper SX1262 and SX1280; T5 E-Paper S3 Pro with GPS and without GPS; T-Dongle S3 Plus; T-Display K230 Kit.',
        '- Shared radio-frequency pages: T-Mini E-Paper S3, T-Beam 1W, T-Deck MAX, T-Display K230, T-Echo Card, T-Halow, T-Halow RJ45, T-Impulse Plus, T-LoRa C6, T-Sim Shield, T-TWR, T-Watch S3, and T-Watch Ultra. Their page headers list the sold SKUs.', '',
        '## Product-by-product review', '',
        '| Product page | English title | Chinese title | Purchase source (EN) | Purchase source (ZH) | Xinyuan-LilyGO source(s) | Package list | Follow-up / preserved conflict |',
        '| --- | --- | --- | --- | --- | --- | --- | --- |']
        for r in rows:
            lines.append(f'| [{esc(r["rel"])}]({safe_route(r["en_page"])}) | {esc(r["en_title"])} | {esc(r["zh_title"])} | {link_list(r["shop_direct"])} | {link_list(r["zh_shop_direct"])} | {link_list(r["gh"])} | {"recorded" if r["pkg"]=="recorded" else "pending"} | {esc("; ".join(r["reasons"]) or "No automatic conflict marker found; continue routine review.")} |')
        lines += ['', '## Preserved conflict notes', '', 'The following excerpts contain explicit difference or caution wording in the product pages. They are reproduced for follow-up and are not resolved by this audit.', '']
        conflict_re=r'\b(caution|conflict|inconsisten|differs|different|discrep|mismatch|whereas|however)\b'
        for r in rows:
            text=(ROOT/'en/products'/Path(r['rel'])/'index.md').read_text(errors='ignore')
            excerpts=[re.sub(r'\s+',' ',x.strip()) for x in text.splitlines() if re.search(conflict_re,x,re.I)]
            if excerpts:
                lines.append(f'- [{r["rel"]}]({safe_route(r["en_page"])})')
                for x in excerpts[:3]: lines.append('  - `'+x.replace('`','\\`')[:240]+'`')
        lines += ['', '## Review notes', '', '- `pending` means the page keeps a required Package Contents section but does not claim an unverified list.', '- Multiple shop URLs are retained because they may represent different variants or regional listings.', '- A missing source link is an audit finding. It is not evidence that the product has no official shop page or GitHub repository.', '']
        lines += ['## Supplementary documents scanned', '', '| Document | LILYGO URL count | Xinyuan-LilyGO URL count | Caution or difference marker |', '| --- | ---: | ---: | --- |']
        for path,nshop,ngh,marker in supp_rows['en']:
            lines.append(f'| `{path}` | {nshop} | {ngh} | {"yes" if marker else "no"} |')
        lines.append('')
    else:
        lines=['---','title: 产品来源核对表','show_source: false','---','', '# 产品来源核对表', '',
        f'> 范围：`en/products/{{系列}}/{{产品}}/index.md` 及其中文镜像页面中的全部产品页。本表根据 {snapshot_date} 仓库快照生成，仅记录页面中已经存在的链接。链接可用性、当前 SKU 选项和包装内容仍需人工核对。', '',
        '## 可信来源规则', '',
        '- 产品页中已有的 LILYGO 商店链接作为购买来源记录。',
        '- `https://github.com/Xinyuan-LilyGO/` 下的链接作为产品或软件来源记录。',
        '- 产品页中已有的注意、差异和映射说明继续保留。下表仅标记后续核对项，不静默替用户裁决。', '',
        '## 汇总', '',
        f'- 已核对产品页：英文 **{len(rows)}** 页，中文 **{len(rows)}** 页。',
        f'- 已扫描产品目录中的补充文档：英文 **{supplementary["en"]}** 个，中文 **{supplementary["zh"]}** 个 Markdown 文件。',
        f'- 英文标题中有非空 ShopLink：**{sum(bool(r["shop_direct"]) for r in rows)}** 页。',
        f'- 中文标题中有非空 ShopLink：**{sum(bool(r["zh_shop_direct"]) for r in rows)}** 页。',
        f'- 有 Xinyuan-LilyGO 链接：**{sum(bool(r["gh"]) for r in rows)}** 页。',
        f'- 已记录包装清单或包装图片：**{sum(r["pkg"]=="recorded" for r in rows)}** 页。',
        f'- 包装清单仍待核对：**{sum(r["pkg"]=="pending" for r in rows)}** 页。', '',
        '## 销售变体归类', '',
        '- 独立硬件页面：T-Pico 2350、T-Pico Pro、T-Pico C3；T-Connect Pro、T-Connect Pro Lite；T-Panel S3 RS485、CANFD、Lite；T3-S3 E-Paper SX1262 和 SX1280；带 GPS 和无 GPS 的 T5 E-Paper S3 Pro；T-Dongle S3 Plus；T-Display K230 Kit。',
        '- 共用射频页面：T-Mini E-Paper S3、T-Beam 1W、T-Deck MAX、T-Display K230、T-Echo Card、T-Halow、T-Halow RJ45、T-Impulse Plus、T-LoRa C6、T-Sim Shield、T-TWR、T-Watch S3、T-Watch Ultra。页面头部列出当前销售 SKU。', '',
        '## 逐产品核对', '',
        '| 产品页面 | 英文标题 | 中文标题 | 英文购买来源 | 中文购买来源 | Xinyuan-LilyGO 来源 | 包装清单 | 后续核对 / 已保留冲突 |',
        '| --- | --- | --- | --- | --- | --- | --- | --- |']
        for r in rows:
            reasons=[]
            if not r['shop_direct']: reasons.append('英文页面标题缺少 ShopLink')
            if not r['zh_shop_direct']: reasons.append('中文页面标题缺少 ShopLink')
            if r['shop_direct'] != r['zh_shop_direct']: reasons.append('中英文 ShopLink 不同或一方缺失，保留两者供人工核对')
            if len(r['shop_direct'])>1: reasons.append('多个购买链接，需核对 SKU 或变体')
            if not r['gh']: reasons.append('缺少 Xinyuan-LilyGO GitHub 链接')
            if r['pkg']=='pending': reasons.append('包装清单待来源核对')
            marker=re.search(r'冲突|不一致|差异|区别|注意|核对|不同|暂未|取决于', (ROOT/'zh/products'/Path(r['rel'])/'index.md').read_text(errors='ignore'), re.I)
            if marker: reasons.append('页面保留了注意、差异或待核对说明')
            lines.append(f'| [{esc(r["rel"])}]({safe_route(r["zh_page"])}) | {esc(r["en_title"])} | {esc(r["zh_title"])} | {link_list(r["shop_direct"])} | {link_list(r["zh_shop_direct"])} | {link_list(r["gh"])} | {"已记录" if r["pkg"]=="recorded" else "待核对"} | {esc("；".join(reasons) or "未发现自动冲突标记，继续常规核对。") } |')
        lines += ['', '## 已保留的冲突说明', '', '以下摘录来自产品页中的差异或注意措辞，供后续人员核对。本审计不对这些冲突作裁决。', '']
        conflict_re=r'冲突|不一致|差异|区别|注意|不同'
        for r in rows:
            text=(ROOT/'zh/products'/Path(r['rel'])/'index.md').read_text(errors='ignore')
            excerpts=[re.sub(r'\s+',' ',x.strip()) for x in text.splitlines() if re.search(conflict_re,x,re.I)]
            if excerpts:
                lines.append(f'- [{r["rel"]}]({safe_route(r["zh_page"])})')
                for x in excerpts[:3]: lines.append('  - `'+x.replace('`','\\`')[:240]+'`')
        lines += ['', '## 核对说明', '', '- `待核对` 表示页面保留了必需的“包装清单”章节，但没有把未经确认的清单写成事实。', '- 多个购买链接予以保留，因为它们可能对应不同变体或地区页面。', '- 缺少来源链接是审计发现，不代表该产品不存在官方购买页或 GitHub 仓库。', '']
        lines += ['## 已扫描的补充文档', '', '| 文档 | LILYGO 链接数 | Xinyuan-LilyGO 链接数 | 注意或差异标记 |', '| --- | ---: | ---: | --- |']
        for path,nshop,ngh,marker in supp_rows['zh']:
            lines.append(f'| `{path}` | {nshop} | {ngh} | {"是" if marker else "否"} |')
        lines.append('')
    return '\n'.join(lines)

(ROOT/'en/products/source-audit.md').write_text(render('en'))
(ROOT/'zh/products/source-audit.md').write_text(render('zh'))
print('rows',len(rows))
