# 装饰手柄蛋糕刀铲图片素材

整理日期：2026-12-02。仅按画面特征命名，不记录品牌或型号。

来源：[用户提供的商品页](https://detail.1688.com/offer/665751311286.html)。26 处图片引用去重后保留 20 张原图；导出 17 张轻修产品照片和 1 张尺寸参考图。

[打开本地选图预览](index.html)：支持分类筛选、关键词搜索、原图对照、复制英文 alt / 本地路径以及导出选图清单。

## 文件与用途

- 根目录 WebP：可供后续博客与页面选用的 17 张产品照片。
- `reference/`：1 张尺寸参考图，不将其中的尺寸套用到其他款式。
- `originals/`：20 张未经修改的来源 JPEG，以中性序号命名；来源 URL 与校验值见 `sources.json`。
- `masters/`：17 张轻修 PNG 母版，供日后重新导出；不直接作为网页图片使用。
- `manifest.json`：英文 alt、用途、尺寸、字节数及原图对应关系。
- `retouching.json`：本次内置 image_gen 编辑提示与母版校验值。
- `preview.webp`：仅供素材库总览的缩略图拼版，不作为单件产品照片使用。

所有选用 WebP 均为每边不超过 600 px、单张严格小于 30,000 字节。保留原始画面比例，不拉伸产品。

## 图片索引

| 文件 | 用途 | English alt | 像素 | 字节 |
|---|---|---|---|---:|
| [amber-handle-set.webp](amber-handle-set.webp) | 产品主图、博客配图 | Cake knife and server with amber-filled handles | 600 × 600 | 28,306 |
| [gold-studded-set.webp](gold-studded-set.webp) | 款式展示、产品卡片 | Cake knife and server with gold studded handles | 600 × 600 | 28,620 |
| [clear-handle-set.webp](clear-handle-set.webp) | 场景展示、博客配图 | Clear-handled cake knife and server on a plate | 600 × 600 | 29,860 |
| [amber-gift-box.webp](amber-gift-box.webp) | 礼盒包装、送礼内容 | Amber-handled cake knife and server in a blue box | 600 × 600 | 28,396 |
| [gold-studded-pair.webp](gold-studded-pair.webp) | 产品卡片、款式展示 | Gold-studded cake knife and server on white | 600 × 600 | 18,050 |
| [gold-filled-set.webp](gold-filled-set.webp) | 产品主图、婚庆内容 | Gold-filled cake knife and server on a plate | 600 × 600 | 28,230 |
| [silver-handle-set.webp](silver-handle-set.webp) | 简洁款式展示 | Silver-handled cake knife and server on a plate | 600 × 600 | 29,370 |
| [silver-square-set.webp](silver-square-set.webp) | 产品卡片、款式展示 | Cake knife and server with silver square handles | 600 × 600 | 20,602 |
| [gold-square-set.webp](gold-square-set.webp) | 婚庆内容、款式展示 | Cake knife and server with gold square handles | 600 × 600 | 29,214 |
| [reference/silver-studded-size.webp](reference/silver-studded-size.webp) | 仅作该画面产品的尺寸参考 | Cake knife and server dimension diagram | 600 × 600 | 28,882 |
| [silver-filled-set.webp](silver-filled-set.webp) | 产品主图、博客配图 | Silver-filled cake knife and server on a plate | 600 × 600 | 28,970 |
| [silver-handle-detail.webp](silver-handle-detail.webp) | 透明手柄及填充装饰细节 | Close-up of a silver-filled transparent handle | 600 × 600 | 29,232 |
| [silver-set-crossed.webp](silver-set-crossed.webp) | 场景展示、博客插图 | Silver-filled cake knife and server crossed on a plate | 600 × 600 | 29,270 |
| [amber-set-crossed.webp](amber-set-crossed.webp) | 款式展示、博客插图 | Amber-handled cake knife and server crossed on white | 600 × 600 | 25,402 |
| [amber-handle-detail.webp](amber-handle-detail.webp) | 手柄填充及端部细节 | Close-up of amber-filled handles with gold caps | 600 × 600 | 29,644 |
| [gold-set-crossed.webp](gold-set-crossed.webp) | 场景展示、博客插图 | Gold-filled cake knife and server crossed on a plate | 600 × 600 | 28,258 |
| [gold-set-plate.webp](gold-set-plate.webp) | 婚庆场景、博客插图 | Gold-filled cake knife and server beside yellow tulips | 600 × 600 | 25,784 |
| [gold-gift-box.webp](gold-gift-box.webp) | 礼盒包装、送礼内容 | Gold-filled cake knife and server in a blue box | 600 × 600 | 29,782 |

## 处理与选图说明

产品照片使用内置 image_gen 轻调光线、色偏和清晰度，保留原有产品造型、配色与场景；未添加新场景、装饰物或文字。尺寸参考图仅缩放压缩，保留原始标注。

原图 `source-19.jpg`、`source-20.jpg` 是供应商产能宣传与定制流程海报，仅作来源归档，不纳入产品选图，也不能当作本公司的产能或流程证明。

英文 alt 使用画面可见特征，不将装饰颗粒称为天然钻石，不从图片推定手柄的具体材质。礼盒图片仅说明画面展示的包装。

图片保存在本地知识库；正式选入文章或页面时，再复制所选 WebP 并沿用对应 alt。

## 重新导出

在本目录运行 `python3 build-library.py`，从已保存的母版重新生成 WebP、清单和离线预览，不会重新调用图像服务。
