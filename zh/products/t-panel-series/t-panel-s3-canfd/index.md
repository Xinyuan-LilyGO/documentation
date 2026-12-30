---
title: T-Panel S3 CANFD
show_source: false
tags: ESP32-S3, ESP32-H2, CAN FD, Touch Screen, HMI
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-panel-s3?variant=44273605509301" />
<SkuBadge sku="H720" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-panel-series/t-panel-s3-canfd/index/image/t-panel-s3-canfd-1.jpg', alt: 'T-Panel S3 CANFD' }
]" />

## 概述

T-Panel S3 CANFD 是 T-Panel S3 系列中带 CAN FD 现场总线模块的独立硬件版本。它采用 ESP32-S3 主控和 ESP32-H2 无线协处理器，配备 4.0 英寸 480×480 IPS 触摸屏、MicroSD、XL9535 IO 扩展和 CAN FD 接口。H720 与 RS485 版本 H719、精简版 H702 的现场总线或主控配置不同，请按 SKU 使用对应文档。

## 快速开始

<ProductFirmwareFlasher />

### 硬件组装

<!-- 待核对：请补充 CAN FD 模块组装步骤。 -->

### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置。 -->

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->

### ESP-IDF

克隆 [T-Panel](https://github.com/Xinyuan-LilyGO/T-Panel)，在 `project/` 目录中选择 CAN FD 相关示例。

## 相关视频

<!-- 待核对：请补充权威产品视频。 -->

## 主要特性

- ESP32-S3 + ESP32-H2 双 MCU
- 4.0 英寸 480×480 IPS 触摸屏
- XL9535 16 位 IO 扩展和 MicroSD 卡
- CAN FD 现场总线接口
- Wi-Fi、Bluetooth LE、Thread 和 Zigbee
- 7–24 V 输入，支持 Arduino、PlatformIO 和 ESP-IDF

## 产品参数

| 参数 | 值 |
| :-- | :-- |
| 主控 | ESP32-S3，16 MB Flash，8 MB PSRAM |
| 无线协处理器 | ESP32-H2-MINI-1，4 MB Flash |
| 显示屏 | 4.0 英寸 480×480 IPS，ST7701S |
| 触摸 | CST3240，I2C |
| 现场总线 | CAN FD |
| IO 扩展 | XL9535，16 位，I2C |
| 输入电压 | 7–24 V |

## 引脚图

### 引脚映射

> **待核对：** 当前仓库没有可核对的 H720 CAN FD 引脚图或 GPIO 映射，暂不填写推断值。

## 尺寸图

<!-- 待核对：请补充 H720 尺寸图。 -->

## 包装清单

- 1 × T-Panel S3 CANFD
- 天线及 CAN FD 配件以商店页面当前 SKU 为准

## 原理图

- [T-Panel V1.2 原理图（含 CAN 模块）](/products/t-panel-series/t-panel-s3/index/hardware/T-Panel_V1.2.pdf)

## 数据手册

- [ST7701S 显示控制器](/datasheet/ST7701S_SPEC_V1.4.pdf)
- [CST3240 触摸控制器](/datasheet/HYNITRON-CST3240_V1.0.pdf)
- [XL9535 IO 扩展芯片](/datasheet/XL9535.pdf)
- [ESP32-H2-MINI-1](/datasheet/esp32-h2-mini-1_mini-1u_datasheet_en.pdf)

## 软件开发

- [T-Panel GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Panel)

### 依赖库

请以仓库中的项目配置和库目录为准。

## 常见问题

* **Q. H720 可以使用 H719 RS485 版本的配置吗？**<br>
  A. 不能直接套用。H720 的现场总线器件为 CAN FD，请按仓库中的 CAN FD 示例配置。

## 版本迭代

| 版本 | 日期 | 说明 |
| :-- | :-- | :-- |
| H720 | — | T-Panel S3 CAN FD 独立销售版本 |
