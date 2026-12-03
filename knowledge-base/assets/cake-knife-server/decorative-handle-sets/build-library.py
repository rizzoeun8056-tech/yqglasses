"""Export locally archived photographs and rebuild the offline selection gallery."""

from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont
import hashlib
import html
import io
import json

ROOT = Path(__file__).resolve().parent
LIMIT = 30_000
LABELS = {"scene": "整套展示", "detail": "手柄细节", "packaging": "礼盒包装", "reference": "尺寸参考"}


def export_webp(image, path):
    image = ImageOps.exif_transpose(image).convert("RGB")
    image.thumbnail((600, 600), Image.Resampling.LANCZOS)
    while True:
        for quality in range(94, 59, -1):
            buf = io.BytesIO()
            image.save(buf, "WEBP", quality=quality, method=6)
            if len(buf.getvalue()) < LIMIT:
                path.write_bytes(buf.getvalue())
                return image.width, image.height, len(buf.getvalue()), quality
        image.thumbnail((int(image.width * .95), int(image.height * .95)), Image.Resampling.LANCZOS)


def main():
    plan = json.loads((ROOT / "asset-plan.json").read_text())
    archive = json.loads((ROOT / "sources.json").read_text())
    sources = {row["id"]: row for row in archive["sources"]}
    assets = []
    for item in plan:
        source = sources[item["source_id"]]
        reference = item["category"] == "reference"
        master = source["file"] if reference else f'masters/{item["slug"]}.png'
        output = ("reference/" if reference else "") + item["slug"] + ".webp"
        with Image.open(ROOT / master) as image:
            width, height, size, quality = export_webp(image, ROOT / output)
        assets.append({**item, "file": output, "original": source["file"], "master": master,
                       "width": width, "height": height, "bytes": size, "webp_quality": quality,
                       "retouched": not reference, "sha256": hashlib.sha256((ROOT / output).read_bytes()).hexdigest(),
                       "tags": ["cake knife", "cake server", LABELS[item["category"]]],
                       "usage_note": "该图片中的尺寸仅适用于所示产品，使用前核对。" if reference else ""})
    manifest = {"title": "装饰手柄蛋糕刀铲素材", "updated": "2026-12-02", "source_page": archive["source_page"],
                "original_count": len(sources), "photo_count": sum(a["retouched"] for a in assets),
                "reference_count": sum(not a["retouched"] for a in assets),
                "max_edge_px": 600, "exclusive_max_bytes": LIMIT,
                "naming": "Visual descriptions only; no brand or model names.",
                "processing": "Built-in image_gen for restrained photo cleanup; Pillow for WebP resizing and compression only.",
                "images": assets}
    (ROOT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    make_readme(manifest)
    make_gallery(manifest)
    make_preview(assets)
    print(json.dumps({"photos": manifest["photo_count"], "references": manifest["reference_count"],
                      "total_webp_bytes": sum(a["bytes"] for a in assets),
                      "largest_webp_bytes": max(a["bytes"] for a in assets),
                      "gallery": str(ROOT / "index.html")}, ensure_ascii=False))


def make_readme(manifest):
    lines = ["# 装饰手柄蛋糕刀铲图片素材", "", "整理日期：2026-12-02。仅按画面特征命名，不记录品牌或型号。",
             "", f'来源：[用户提供的商品页]({manifest["source_page"]})。26 处图片引用去重后保留 20 张原图；导出 17 张轻修产品照片和 1 张尺寸参考图。',
             "", "[打开本地选图预览](index.html)：支持分类筛选、关键词搜索、原图对照、复制英文 alt / 本地路径以及导出选图清单。",
             "", "## 文件与用途", "", "- 根目录 WebP：可供后续博客与页面选用的 17 张产品照片。",
             "- `reference/`：1 张尺寸参考图，不将其中的尺寸套用到其他款式。",
             "- `originals/`：20 张未经修改的来源 JPEG，以中性序号命名；来源 URL 与校验值见 `sources.json`。",
             "- `masters/`：17 张轻修 PNG 母版，供日后重新导出；不直接作为网页图片使用。",
             "- `manifest.json`：英文 alt、用途、尺寸、字节数及原图对应关系。",
             "- `retouching.json`：本次内置 image_gen 编辑提示与母版校验值。",
             "- `preview.webp`：仅供素材库总览的缩略图拼版，不作为单件产品照片使用。",
             "", "所有选用 WebP 均为每边不超过 600 px、单张严格小于 30,000 字节。保留原始画面比例，不拉伸产品。",
             "", "## 图片索引", "", "| 文件 | 用途 | English alt | 像素 | 字节 |",
             "|---|---|---|---|---:|"]
    for a in manifest["images"]:
        lines.append(f'| [{a["file"]}]({a["file"]}) | {a["recommended_use"]} | {a["alt"]} | {a["width"]} × {a["height"]} | {a["bytes"]:,} |')
    lines += ["", "## 处理与选图说明", "", "产品照片使用内置 image_gen 轻调光线、色偏和清晰度，保留原有产品造型、配色与场景；未添加新场景、装饰物或文字。尺寸参考图仅缩放压缩，保留原始标注。",
              "", "原图 `source-19.jpg`、`source-20.jpg` 是供应商产能宣传与定制流程海报，仅作来源归档，不纳入产品选图，也不能当作本公司的产能或流程证明。",
              "", "英文 alt 使用画面可见特征，不将装饰颗粒称为天然钻石，不从图片推定手柄的具体材质。礼盒图片仅说明画面展示的包装。",
              "", "图片保存在本地知识库；正式选入文章或页面时，再复制所选 WebP 并沿用对应 alt。",
              "", "## 重新导出", "", "在本目录运行 `python3 build-library.py`，从已保存的母版重新生成 WebP、清单和离线预览，不会重新调用图像服务。", ""]
    (ROOT / "README.md").write_text("\n".join(lines))


def make_gallery(manifest):
    dataset = json.dumps(manifest["images"], ensure_ascii=False).replace("<", "\\u003c")
    cards = []
    for a in manifest["images"]:
        e = html.escape
        cards.append(f'''<article class="card" data-id="{a['source_id']}" data-category="{a['category']}">
<a class="picture" href="{a['file']}" target="_blank" rel="noopener"><img src="{a['file']}" alt="{e(a['alt'], quote=True)}" width="{a['width']}" height="{a['height']}" loading="lazy"></a>
<div class="card-body"><div class="card-top"><span class="tag">{LABELS[a['category']]}</span><label><input type="checkbox" data-action="select"> 选择</label></div>
<h2>{e(a['title'])}</h2><p class="filename">{e(a['file'])}</p><p class="alt">{e(a['alt'])}</p>
<p class="meta">{a['width']} × {a['height']} px · {a['bytes']/1000:.1f} KB</p>
<p class="use">{e(a['recommended_use'])}</p><div class="actions"><button data-action="alt">复制 alt</button><button data-action="path">复制路径</button><button data-action="compare">查看原图</button></div></div></article>''')
    page = '''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>装饰手柄刀铲 · 本地素材库</title><style>
:root{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#25302e;background:#f6f7f4}*{box-sizing:border-box}body{margin:0}header{padding:40px max(24px,calc((100vw - 1360px)/2));background:#fff;border-bottom:1px solid #e1e6de}header p{color:#617066;line-height:1.7;margin:10px 0 0}h1{font-size:30px;font-weight:650;margin:8px 0}.eyebrow{font-size:12px;letter-spacing:2px;color:#70816e}.toolbar{position:sticky;top:0;z-index:2;background:#f6f7f4f5;backdrop-filter:blur(10px);border-bottom:1px solid #dfe5db;padding:16px 24px}.controls{max-width:1360px;margin:auto;display:flex;gap:12px;align-items:center;flex-wrap:wrap}input[type=search]{font:inherit;padding:10px 14px;border:1px solid #cbd6c7;border-radius:8px;flex:1;min-width:200px}.filters{display:flex;gap:6px;flex-wrap:wrap}button{font:inherit;font-size:13px;cursor:pointer;border:1px solid #ccd6c6;background:white;border-radius:7px;padding:9px 12px;color:#334a39}button:hover,button:focus-visible{border-color:#698561;background:#edf2e9}button.active,#export{background:#354f3b;color:white;border-color:#354f3b}main{max-width:1408px;margin:24px auto;padding:0 24px}.status{color:#66755f;font-size:13px;margin:0 0 18px}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:20px}.card{background:#fff;border:1px solid #e0e6dd;border-radius:13px;overflow:hidden;min-width:0}.picture{display:block;background:white;padding:10px}.picture img{width:100%;height:270px;object-fit:contain;display:block}.card-body{padding:18px}.card-top{display:flex;justify-content:space-between;gap:10px;align-items:center;font-size:12px;color:#667260}.tag{padding:5px 8px;background:#f0f3ec;border-radius:5px}h2{font-size:17px;margin:14px 0 10px}.filename{font-size:12px;color:#5a7155;overflow-wrap:anywhere;font-family:ui-monospace,monospace}.alt{font-size:14px;line-height:1.6;min-height:45px;color:#354037}.meta,.use{font-size:12px;color:#73806b;line-height:1.5}.actions{display:flex;gap:7px;flex-wrap:wrap;margin-top:15px}.actions button{font-size:12px;padding:7px 9px}footer{max-width:1360px;margin:32px auto;padding:0 24px 40px;color:#72806b;font-size:13px;line-height:1.7}footer a{color:#405c40}.toast{position:fixed;bottom:24px;left:50%;transform:translateX(-50%);background:#263e2c;color:white;padding:12px 22px;border-radius:8px;z-index:5;opacity:0;pointer-events:none;transition:opacity .15s}.toast.show{opacity:1}[hidden]{display:none!important}@media(max-width:600px){header{padding:26px 20px}h1{font-size:25px}.toolbar{position:static;padding:14px 20px}main{padding:0 16px}.picture img{height:280px}}
</style></head><body><header><div class="eyebrow">LOCAL IMAGE LIBRARY · 2026.12.02</div><h1>装饰手柄蛋糕刀铲</h1><p>17 张轻修产品照片 · 1 张尺寸参考 · 已保留 20 张原图<br>WebP · 每边 ≤ 600 px · 单张 &lt; 30 KB · 英文文件名与 alt</p></header>
<div class="toolbar"><div class="controls"><input id="search" type="search" aria-label="搜索图片" placeholder="搜索：金色、手柄、礼盒、amber…"><div class="filters" aria-label="按用途筛选"><button class="active" data-filter="all" aria-pressed="true">全部</button><button data-filter="scene" aria-pressed="false">整套展示</button><button data-filter="detail" aria-pressed="false">手柄细节</button><button data-filter="packaging" aria-pressed="false">礼盒包装</button><button data-filter="reference" aria-pressed="false">尺寸参考</button></div><button id="export">导出选图清单（0）</button></div></div>
<main><p class="status" id="status" aria-live="polite">18 张可选图片。点击图片查看完整 WebP。</p><div class="grid">CARDS</div><p id="empty" hidden>没有匹配的图片，请换个关键词。</p></main><footer>查看原图可对照处理效果；尺寸参考只对应图示产品。两张供应商宣传海报仅存原图归档，不在此处选用。<br><a href="README.md">素材说明</a> · <a href="manifest.json">完整图片清单</a> · <a href="preview.webp">缩略图总览</a></footer><div class="toast" role="status"></div>
<script type="application/json" id="asset-data">DATASET</script><script>
const assets=JSON.parse(document.querySelector('#asset-data').textContent), selected=new Set(), cards=[...document.querySelectorAll('.card')];
let category='all',toastTimer;
function toast(text){const el=document.querySelector('.toast');el.textContent=text;el.classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>el.classList.remove('show'),2200)}
async function copy(text){try{await navigator.clipboard.writeText(text)}catch{const t=document.createElement('textarea');t.value=text;t.style.position='fixed';t.style.top='-1000px';document.body.append(t);t.select();const ok=document.execCommand('copy');t.remove();if(!ok){prompt('复制以下文本',text);return}}toast('已复制')}
function filter(){const q=document.querySelector('#search').value.trim().toLowerCase();let count=0;cards.forEach(card=>{const a=assets.find(a=>a.source_id===Number(card.dataset.id));const match=(category==='all'||a.category===category)&&[a.title,a.alt,a.file,a.recommended_use,...a.tags].join(' ').toLowerCase().includes(q);card.hidden=!match;if(match)count++});document.querySelector('#status').textContent=`显示 ${count} / ${assets.length} 张 · 已选择 ${selected.size} 张`;document.querySelector('#empty').hidden=count>0;document.querySelector('#export').textContent=`导出选图清单（${selected.size}）`}
document.querySelector('#search').addEventListener('input',filter);
document.querySelectorAll('[data-filter]').forEach(btn=>btn.addEventListener('click',()=>{category=btn.dataset.filter;document.querySelectorAll('[data-filter]').forEach(b=>{b.classList.toggle('active',b===btn);b.setAttribute('aria-pressed',String(b===btn))});filter()}));
document.querySelector('.grid').addEventListener('click',event=>{const button=event.target.closest('[data-action]');if(!button)return;const card=button.closest('.card'),a=assets.find(a=>a.source_id===Number(card.dataset.id));if(button.dataset.action==='alt')copy(a.alt);if(button.dataset.action==='path')copy(decodeURIComponent(new URL(a.file,location.href).pathname));if(button.dataset.action==='select'){button.checked?selected.add(a.source_id):selected.delete(a.source_id);filter()}if(button.dataset.action==='compare'){const img=card.querySelector('img'),original=button.dataset.original!=='true';img.src=original?a.original:a.file;card.querySelector('.picture').href=img.src;button.dataset.original=String(original);button.textContent=original?'返回轻修图':'查看原图'}});
document.querySelector('#export').addEventListener('click',()=>{if(!selected.size){toast('请先选择图片');return}const result=assets.filter(a=>selected.has(a.source_id)).map(a=>({file:a.file,local_path:decodeURIComponent(new URL(a.file,location.href).pathname),alt:a.alt,width:a.width,height:a.height,bytes:a.bytes,usage:a.recommended_use}));const blob=new Blob([JSON.stringify(result,null,2)],{type:'application/json'}),url=URL.createObjectURL(blob),link=document.createElement('a');link.href=url;link.download='selected-images.json';link.click();setTimeout(()=>URL.revokeObjectURL(url),1000);toast('已导出选图清单')});
filter();
</script></body></html>'''
    (ROOT / "index.html").write_text(page.replace("CARDS", "\n".join(cards)).replace("DATASET", dataset))


def make_preview(assets):
    canvas = Image.new("RGB", (600, 600), "#f3f5f0")
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.load_default()
    for index, a in enumerate(assets):
        x, y = (index % 5) * 120, (index // 5) * 150
        with Image.open(ROOT / a["file"]) as image:
            image.thumbnail((114, 120), Image.Resampling.LANCZOS)
            canvas.paste(image, (x + (120 - image.width) // 2, y + (120 - image.height) // 2))
        draw.text((x + 6, y + 124), f'{index + 1:02d} {a["category"]}', fill="#364c39", font=font)
    export_webp(canvas, ROOT / "preview.webp")


if __name__ == "__main__":
    main()
