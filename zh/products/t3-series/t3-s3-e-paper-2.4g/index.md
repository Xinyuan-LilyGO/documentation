---
title: LILYGO T3-S3 E-Paper 2.4G
show_source: false
tags: ESP32-S3, E-Paper, SX1280, LoRa, 2.4GHz
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/ts-s3-epaper?variant=44611883827381" />
<SkuBadge sku="H730" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t3-series/t3-s3-e-paper-2.4g/index/image/t3-s3-e-paper-2.4g-1.jpg', alt: 'T3-S3 E-Paper 2.4G' }
]" />

## 概述

T3-S3 E-Paper 2.4G 是 T3-S3 E-Paper 系列中使用 SX1280 射频器件的独立硬件版本。它与 H727/H729 的 SX1262 868/915 MHz 版本共用显示、主控和外壳，但射频芯片、频段和相应固件配置不同。使用 H730 时请按本页面的 2.4GHz 配置开发。

## 快速开始

<ProductFirmwareFlasher />

### 示例应用

- [Lilygo-LoRa-Epaper-series](https://github.com/Xinyuan-LilyGO/Lilygo-LoRa-Epaper-series)

### PlatformIO

克隆项目仓库，在 `platformio.ini` 中选择 SX1280/2.4GHz 相关示例后编译上传。

### Arduino

安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 ESP32 Arduino 支持包，选择 ESP32S3 Dev Module，并按仓库配置上传。

### 开发平台

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## 相关视频

<!-- 待核对：请补充权威产品视频。 -->

## 主要特性

- ESP32-S3FH4R2，4 MB Flash，2 MB PSRAM
- 2.13 英寸 DEPG0213BN 电子墨水屏（250×122）
- SX1280 2.4GHz 射频模块，H730 SKU
- TF 卡、STEMMA QT/QWIIC、USB-C 和锂电池供电

## 产品参数

| 组件 | 参数 |
| :-- | :-- |
| MCU | ESP32-S3FH4R2 |
| Flash / PSRAM | 4 MB / 2 MB |
| 屏幕 | 2.13 英寸 DEPG0213BN，250×122 |
| LoRa | SX1280，2.4GHz |
| 存储 | TF 卡 |
| 电源 | USB-C 或 3.7V 锂电池 |

## 引脚图

<img src="/products/t3-series/t3-s3-e-paper/index/image/t3-s3-e-paper-zh.jpg" alt="T3-S3 E-Paper 引脚图" width=100%>

### 引脚映射

#### 电子纸

| DEPG0213BN | DC     | CS     | CLK   | RST    | BUSY   | MOSI   |
| :--------: | :----: | :----: | :---: | :----: | :----: | :----: |
| ESP32-S3   | GPIO16 | GPIO15 | GPIO4 | GPIO47 | GPIO48 | GPIO11 |

#### LoRa

| SX1280   | MOSI  | SCLK  | CS    | DIO    | RST   | MISO  |
| :------: | :---: | :---: | :---: | :----: | :---: | :---: |
| ESP32-S3 | GPIO6 | GPIO5 | GPIO7 | GPIO33 | GPIO8 | GPIO3 |

#### TF 卡

| TF       | CS     | MOSI   | SCK    | MISO  |
| :------: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO13 | GPIO11 | GPIO14 | GPIO2 |

电子纸和 TF 卡共用 GPIO11（MOSI），分别使用 GPIO15 和 GPIO13 作为片选。

#### QWIIC（UART）

| QWIIC    | TXD    | RXD    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

图中 QWIIC 接口还引出 GND 和 3V3，未标出单独的 SDA 或 SCL。

#### UART（排针复用）

| UART     | U0CTS  | U0RTS  | U1RXD  |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO16 | GPIO15 | GPIO18 |

#### FSPI（排针复用）

| FSPI     | TOUCH12 / CLK | HD     | CS0    | D      | CLK    | Q      |
| :------: | :-----------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO12        | GPIO33 | GPIO34 | GPIO35 | GPIO36 | GPIO37 |

排针还引出 GPIO48、GPIO47、GPIO0、GPIO38、GPIO39、GPIO40、GPIO41、GPIO45、GPIO46 和 GPIO42。GPIO16、GPIO15、GPIO47、GPIO48 已连接电子纸，GPIO33 已连接 LoRa。

## 尺寸图

<!-- 待核对：请补充 H730 尺寸图。 -->

## 包装清单

- 1 × T3-S3 E-Paper 2.4G
- 天线及配件以商店页面当前 SKU 为准

## 原理图

- [T3-S3 E-Paper V1.0 (SX1280) 原理图](/products/t3-series/t3-s3-e-paper/index/hardware/T3S3_E-paper-V1.0-23-12-16.pdf)

## 数据手册

- [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
- [SX1280 Datasheet](/datasheet/DS_SX1280-1_V3.3.pdf)

## 软件开发

- [Lilygo-LoRa-Epaper-series GitHub 仓库](https://github.com/Xinyuan-LilyGO/Lilygo-LoRa-Epaper-series)

### 依赖库

请以仓库中的 RadioLib 和项目配置为准。

## 常见问题

* **Q. H730 能否直接使用 H727/H729 的 SX1262 配置？**<br>
  A. 不能。H730 使用 SX1280 和 2.4GHz 射频参数，请使用对应的板级配置。

## 版本迭代

| 版本 | 日期 | 说明 |
| :-- | :-- | :-- |
| H730 | — | SX1280 2.4GHz 独立硬件版本 |
