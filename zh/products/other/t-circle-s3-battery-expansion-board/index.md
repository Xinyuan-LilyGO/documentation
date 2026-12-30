---
title: T-Circle S3 电池扩展座
show_source: false
tags: T-Circle S3, Battery Expansion
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-circle-s3?variant=52878808449205" />
<SkuBadge sku="H781" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-circle-s3-battery-expansion-board/index/image/t-circle-s3-battery-expansion-board-1.jpg', alt: 'T-Circle S3 电池扩展座' }
]" />

## 概述

T-Circle S3 电池扩展座是 [T-Circle S3](../t-circle-s3/) 的配套电池扩展座，用于为 T-Circle S3 增加电池安装和连接位置。T-Circle S3 电池扩展座是独立销售的配件，不包含 T-Circle S3 主板，也不带 SoC 或 MCU。

该扩展座需要与 T-Circle S3 配合使用，不能替代 T-Circle S3 主板，也不适用于 T-Circle 无主控屏幕驱动板。

## 快速开始

1. 关闭 T-Circle S3，断开 USB 和其他外部电源。
2. 按照产品结构和官方图示，将扩展座与 T-Circle S3 对齐并安装。安装前确认接触点和方向没有偏移。
3. 使用符合 T-Circle S3 和该扩展座要求的电池，核对电池极性和连接器方向后再接入。
4. 安装完成后再接通电源。首次使用时检查 T-Circle S3 能否正常启动，并观察电池和连接器是否异常发热。

请勿单独给扩展座上电，也不要在通电状态下插拔扩展座或电池。电池型号、容量和充电限制请以产品实际版本和官方说明为准。

<ProductFirmwareFlasher />

### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- T-Circle S3 专用电池扩展座
- 为 T-Circle S3 提供电池安装和连接位置
- 独立配件，不带 SoC、MCU 或可独立运行的软件
- 外径约 38 mm，高度约 16 mm（以官方产品图示为准）

## 产品参数

| 参数 | 值 |
| :--: | :--: |
| 适配主板 | T-Circle S3 |
| 产品类型 | 电池扩展座 / 扩展板 |
| SoC / MCU | 无 |
| 电池规格 | 请以 T-Circle S3 和该扩展座的实际版本及官方说明为准 |
| 外形尺寸 | 约 38 mm × 16 mm（官方图示） |

## 引脚图

### 接口说明

扩展座没有主控，GPIO 映射不适用。请仅使用 T-Circle S3 的专用连接结构，勿将扩展座直接连接到其他开发板。

## 尺寸图

<img src="/products/other/t-circle-s3-battery-expansion-board/index/image/t-circle-s3-battery-expansion-board-1.jpg" alt="T-Circle S3 电池扩展座 官方尺寸图" width=100%>

## 包装清单

官方页面未公开可核对的包装清单。请以购买时所选的产品配置和实际包装为准。

## 原理图

扩展座的独立原理图暂未公开。请参阅 [T-Circle S3 产品文档](../t-circle-s3/) 了解主板的电源和电池相关信息。

## 数据手册

扩展座暂无独立数据手册。电池安全、容量和充电限制请以官方产品资料为准。

## 软件开发

扩展座不需要独立软件。电池状态和电源管理由 T-Circle S3 主板及其固件处理，软件资料请参阅 [T-Circle S3 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Circle-S3)。

## 常见问题

* **Q. 扩展座是否包含 T-Circle S3 主板？**
  A. 不包含。扩展座是单独销售的电池扩展座，需另行准备 T-Circle S3。

* **Q. 扩展座能否用于 T-Circle？**
  A. 不能。扩展座是 T-Circle S3 的配套配件，T-Circle 是另一款无主控的屏幕驱动板。

* **Q. 可以使用任意电池吗？**
  A. 不可以。请先核对 T-Circle S3 和该扩展座实际版本的电池规格、极性和充电限制，再连接电池。

## 版本迭代

| 版本 | 日期 | 说明 |
| :--: | :--: | :-- |
| — | — | T-Circle S3 电池扩展座 |
