---
title: LILYGO T5 E-Paper S3 Pro 无 GPS
show_source: false
tags: E-Paper, ESP32-S3, LoRa, No GPS, Magsafe
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t5-e-paper-s3-pro?variant=52458433806517" />
<SkuBadge sku="H752-A" />
<SkuBadge sku="H752-B" />
<SkuBadge sku="H752-D" />
<SkuBadge sku="H752-C" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t5-series/t5-e-paper-s3-pro-no-gps/index/image/t5-e-paper-s3-pro-no-gps-1.jpg', alt: 'T5 E-Paper S3 Pro 无 GPS 版本' }
]" />

## 概述

T5 E-Paper S3 Pro 无 GPS 版本是 T5-4.7-S3 E-Paper Pro 的独立硬件配置，保留 4.7 英寸电子墨水屏、GT911 触摸、SX1262 LoRa、PCF85063 RTC、TPS65185 和电池管理，省略 MIA-M10Q GPS 模块。H752-A/B/C/D 仅按 LoRa 频段区分，共用本页面。带 GPS 的 H752-01/02/03/04 版本请查看 T5 E-Paper S3 Pro 文档。

| 射频版本 | SKU |
| :-- | :-- |
| 868 MHz | `H752-A` |
| 915 MHz | `H752-B` |
| 433 MHz | `H752-D` |
| 920 MHz | `H752-C` |

## 快速开始

<ProductFirmwareFlasher />

### 示例应用

- [T5S3-4.7-e-paper-PRO 示例](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO)

### PlatformIO

克隆仓库，在 `platformio.ini` 中选择无 GPS 配置对应的示例编译并上传。

### Arduino

安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 ESP32 Arduino 支持包，选择 ESP32S3 Dev Module。

### 开发平台

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## 相关视频

<!-- 待核对：请补充权威产品视频。 -->

## 主要特性

- ESP32-S3-WROOM-1，16 MB Flash，8 MB PSRAM
- 4.7 英寸 ED047TC1 电子墨水屏（960×540）和 GT911 电容触摸
- SX1262 LoRa，H752-A/B/C/D 按频段销售
- 不含 MIA-M10Q GPS，支持 MagSafe、USB、TF 卡和 QWIIC

## 产品参数

| 组件 | 参数 |
| :-- | :-- |
| MCU | ESP32-S3-WROOM-1 |
| 屏幕 | 4.7 英寸 ED047TC1，960×540 |
| 触摸 | GT911，两点触控 |
| LoRa | SX1262，按 SKU 选择 433/868/915/920 MHz |
| GPS | 不含 |
| RTC | PCF85063 |
| 存储 | TF 卡 |
| 充电 | MagSafe + USB |

## 引脚图

<img src="/products/t5-series/t5-e-paper-s3-pro/index/image/t5-e-paper-s3-pro-zh.jpg" alt="T5 E-Paper S3 Pro 无 GPS 版本引脚图" width=100%>

### 引脚映射

H752-A/B/C/D 未安装 GPS，请忽略图中的可选 GPS 接口。

#### 电子墨水屏（引脚图）

| ED047TC1 | D7     | D6     | D5     | D4     | D3     | D2     | D1     | D0     | BL              | STH   | CKH    | CKV    | CFG_CLK | CFG_STR | CFG_DATA |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :-------------: | :---: | :----: | :----: | :-----: | :-----: | :------: |
| ESP32-S3 | GPIO38 | GPIO45 | GPIO47 | GPIO21 | GPIO14 | GPIO13 | GPIO12 | GPIO11 | GPIO40 / GPIO11 | GPIO9 | GPIO10 | GPIO39 | GPIO42  | GPIO1   | GPIO2    |

中文图将 BL 标为 GPIO40，英文图标为 GPIO11。图中部分显示信号与触摸屏、LoRa 和 TF 卡的引脚标注重叠，接线前请核对实物版本。

#### LoRa（引脚图）

| SX1262   | MISO  | MOSI   | SCLK   | CS     | IRQ    | RST   | BUSY   |
| :------: | :---: | :----: | :----: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO8 | GPIO17 | GPIO18 | GPIO46 | GPIO10 | GPIO1 | GPIO47 |

#### 触摸屏

| GT911    | RST   | INT   | SCL    | SDA    |
| :------: | :---: | :---: | :----: | :----: |
| ESP32-S3 | GPIO9 | GPIO3 | GPIO40 | GPIO39 |

#### 实时时钟

| PCF85063 | SDA    | SCL    | INT   |
| :------: | :----: | :----: | :---: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO2 |

触摸屏和 RTC 共用 I2C。

#### TF 卡

| TF       | CS     | SCLK   | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO12 | GPIO14 | GPIO13 | GPIO21 |

## 尺寸图

<!-- 待核对：请补充无 GPS 版本尺寸图。 -->

## 包装清单

- 1 × T5 E-Paper S3 Pro 无 GPS
- 天线及配件以商店页面当前 SKU 为准

## 原理图

- [T5 E-Paper S3 Pro V1.0 参考原理图](/products/t5-series/t5-e-paper-s3-pro/index/hardware/T5-E-paper-S3-Pro-V1.0-24-12-24.pdf)

无 GPS 版本未安装图中的 MIA-M10Q GPS 模块。

## 数据手册

- [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
- [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)

## 软件开发

- [T5S3-4.7-e-paper-PRO GitHub 仓库](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO)

### 依赖库

请以仓库中的项目配置为准。

## 常见问题

* **Q. 无 GPS 版本可以使用 GPS 示例吗？**<br>
  A. 不可以。H752-A/B/C/D 未安装 MIA-M10Q GPS 模块。

## 版本迭代

| 版本 | 日期 | 说明 |
| :-- | :-- | :-- |
| H752-A/B/C/D | — | 无 GPS 硬件版本，按 LoRa 频段销售 |
