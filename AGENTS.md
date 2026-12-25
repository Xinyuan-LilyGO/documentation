# Project Agent Instructions

## General documentation rules

- This documentation site has Chinese and English versions under `zh/` and `en/`.
- When content is changed in either language, update the corresponding content in the other language in the same change. Keep paths, section order, links, and technical data synchronized.
- Read this file before modifying any product page under `zh/products/` or `en/products/`.

## Product page format baseline

Use `zh/products/t-deck-series/t-deck/index.md` as the reference for product page structure, content organization, and Markdown format. Use the English counterpart for English wording. Do not copy product-specific facts or unresolved placeholders into another product page.

### Required top-level sections

Keep these `##` sections in this exact order. Keep a section when information is unavailable and mark it as pending or not applicable.

Chinese pages:

```md
## 概述
## 快速开始
## 相关视频
## 主要特性
## 产品参数
## 引脚图
## 尺寸图
## 包装清单
## 原理图
## 数据手册
## 软件开发
## 常见问题
## 版本迭代
```

English pages:

```md
## Overview
## Quick Start
## Related Videos
## Key Features
## Specifications
## Pinout
## Dimensions
## Package Contents
## Schematic
## Datasheets
## Software Development
## FAQ
## Changelog
```

### Page header

- Use frontmatter fields `title`, `show_source: false`, and comma-separated `tags`.
- Use `# {{ $frontmatter.title }}` for the page title and place `<ShopLink href="..." />` after it.
- Add one standalone `<SkuBadge sku="..." />` line for each known SKU.
- Use `<ImageGallery :columns="3" :images="[...]" />` near the top. Use `/products/...` paths and provide an accurate `alt` for every image.

### Section content

- `Overview` or `概述` must describe the main controller, major peripherals, power source, and use cases in a complete paragraph.
- `Quick Start` or `快速开始` should follow the T-Deck pattern of example support, PlatformIO, Arduino, and development platforms. Link to a same-directory `quick-start.md` when detailed instructions are separate.
- `Related Videos` or `相关视频` contains authoritative product or tutorial videos. Keep the section and mark it pending when no verified video is available.
- `Key Features` or `主要特性` uses concise bullet points.
- `Specifications` or `产品参数` places a product information image before the parameter table.
- `Pinout` or `引脚图` places the pin diagram first, then a pin mapping group and one GPIO table per onboard peripheral. Explain shared buses, power-enable pins, and reserved pins.
- `Dimensions` or `尺寸图` contains public PCB or enclosure dimension drawings.
- `Package Contents` or `包装清单` groups items by configuration or version, using nested lists and package images.
- `Schematic` or `原理图` and `Datasheets` or `数据手册` contain authoritative links.
- `Software Development` or `软件开发` provides the project repository and a dependency-library subsection with driver and example links.
- `FAQ` or `常见问题` uses the `Q.` and `A.` format.
- `Changelog` or `版本迭代` uses a table with version, date, and update description columns.

### Markdown and resource format

- Use `<img>` with `alt` and `width=100%` for technical diagrams. Use Markdown image syntax for ordinary images.
- Use `/products/...` root paths for local assets. Use relative paths for documents in the same product directory.
- Wrap configuration items, file paths, and error codes in backticks. In Pinout mapping tables, write signal labels and GPIO values as plain text without inline-code backticks. Bold values that require special configuration.
- Use the `GPIO<n>` form for host-controller pins, for example `GPIO10` and `GPIO0`. Do not introduce `IO<n>` as an alternative spelling in a host GPIO mapping. Preserve distinct non-host labels such as `P0.11`, `E-IO02`, `U0RX`, or `NC` when those labels are what the hardware source shows.
- Use Markdown tables for specifications and pin mappings, with consistent alignment markers.
- Preserve official product, chip, interface, and software names and their capitalization.
- Link to authoritative shop pages, GitHub repositories, or vendor documentation.
- Do not invent specifications, GPIO mappings, package contents, links, or video sources. Keep a pending marker when source data is unavailable.

### Pinout evidence and review rules

- Treat every GPIO value as hardware data. Add or change a mapping only when the value is visible in the product's own pinout image, an official schematic, an official configuration header, or official source code for the same hardware revision.
- Never infer a GPIO from a similar product, a microcontroller's default peripheral assignment, a connector convention, or a value found in another product page.
- If an image labels a signal but does not show its host GPIO, preserve the signal as an unassigned label. Use `NC` only when the source explicitly says `NC`. Use a visible pending note when no authoritative value is available.
- Put the pinout image before the mapping tables. Keep one table per onboard peripheral, and keep power, shared-bus, reserved, and unassigned signals explicit.
- Do not add generic `Pinout source` or `引脚来源` prose to the Pinout section. Verify values against the product's own pinout image, official schematic, configuration header, or official source code before adding them.
- Apply the same image and mapping data to the Chinese and English pages in the same change. If authoritative sources conflict across hardware revisions, preserve the conflict in concise technical content instead of silently choosing a value.
- Before finishing, run `npm run check:pinout`. Use `python3 scripts/check-pinout-docs.py --strict` when validating a focused pinout change.

### Before finishing a product-page change

- Confirm the required `##` sections remain present and ordered.
- Confirm every local image path exists and every image has meaningful `alt` text.
- Confirm links, SKU values, GPIO mappings, and technical parameters against an authoritative source.
- Update both language versions and keep their structure synchronized.
