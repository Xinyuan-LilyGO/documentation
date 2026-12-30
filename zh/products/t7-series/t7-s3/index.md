---
title: T7-S3
show_source: false
tags: ESP32-S3, Wi-Fi, Bluetooth, PSRAM, Qwiic, IoT, General Purpose
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t7-s3" />
<SkuBadge sku="H582" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t7-series/t7-s3/index/image/t7-s3-1.jpg', alt: 'T7-S3 正面图' },
  { src: '/products/t7-series/t7-s3/index/image/t7-s3-2.jpg', alt: 'T7-S3 背面图' },
  { src: '/products/t7-series/t7-s3/index/image/t7-s3-3.jpg', alt: 'T7-S3 尺寸图' },
]" />

## 概述

LILYGO T7-S3 是基于 **ESP32-S3-WROOM-1** 的紧凑型通用开发板，具备 16 MB Flash、8 MB PSRAM、USB-C 和蓝牙 5.0。配备 STEMMA QT / Qwiic JST-SH 接口便于 I2C 扩展，支持锂聚合物电池，尺寸仅 3.9×3.1 cm。适用于 IoT 原型、传感器集线器等需要 ESP32-S3 双核 LX7 性能和 USB OTG 功能的项目。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t7-s3" />

### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
2. 在 **工具 → 开发板** 中配置：

| Arduino IDE 设置 | 值 |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Flash Size | **16MB (128Mb)** |
| PSRAM | **OPI PSRAM** |
| USB Mode | **CDC and JTAG** |

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- ESP32-S3-WROOM-1，双核 LX7 @ 240 MHz，Wi-Fi + 蓝牙 5.0
- 16 MB Flash，8 MB PSRAM
- USB-C（供电、烧录、USB OTG）
- STEMMA QT / Qwiic JST-SH I2C 扩展接口
- 支持锂聚合物电池充电
- 紧凑外形 39 × 31 mm

## 产品参数

| 参数 | 值 |
| --- | --- |
| SOC | ESP32-S3-WROOM-1，双核 LX7 @ 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB |
| 无线 | Wi-Fi 2.4 GHz，蓝牙 5.0 |
| USB | 1 × USB-C（支持 OTG） |
| 扩展 | Qwiic / STEMMA QT（I2C） |
| 尺寸 | 39 × 31 mm |

![T7-S3 规格参数](/products/t7-series/t7-s3/index/image/t7-s3-info.jpg)

## 引脚图

<img src="/products/t7-series/t7-s3/index/image/t7-s3-pinout.jpg" alt="T7-S3 引脚图" width=100%>

### 引脚映射

#### 电池检测

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO2 |

#### 板载 LED

| LED      | LED    |
| :------: | :----: |
| ESP32-S3 | GPIO17 |

#### UART0

| UART0    | TXD    | RXD    | U0RTS  | U0CTS  |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 | GPIO15 | GPIO16 |

#### UART1

| UART1    | U1TXD  | U1RXD  |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO17 | GPIO18 |

GPIO17 同时连接板载 LED。

#### 触摸通道

| Touch    | TOUCH01 | TOUCH02 | TOUCH03 | TOUCH04 | TOUCH05 | TOUCH06 | TOUCH07 | TOUCH08 | TOUCH09 | TOUCH10 | TOUCH11 | TOUCH12 | TOUCH13 | TOUCH14 |
| :------: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: |
| ESP32-S3 | GPIO1   | GPIO2   | GPIO3   | GPIO4   | GPIO5   | GPIO6   | GPIO7   | GPIO8   | GPIO9   | GPIO10  | GPIO11  | GPIO12  | GPIO13  | GPIO14  |

TOUCH 表示 ESP32-S3 的电容触摸通道。图中未标出独立触摸控制器的 INT、SDA、SCL 或 RST。

#### ADC1

| ADC1     | CH0   | CH1   | CH2   | CH4           | CH6   | CH7   | CH8   | CH9    |
| :------: | :---: | :---: | :---: | :-----------: | :---: | :---: | :---: | :----: |
| ESP32-S3 | GPIO1 | GPIO2 | GPIO3 | GPIO4 / GPIO5 | GPIO7 | GPIO8 | GPIO9 | GPIO10 |

#### ADC2

| ADC2     | CH0    | CH1    | CH2    | CH3            | CH4    | CH5    | CH6    | CH7    |
| :------: | :----: | :----: | :----: | :------------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO11 | GPIO12 | GPIO13 | GPIO6 / GPIO14 | GPIO15 | GPIO16 | GPIO17 | GPIO18 |

图中 ADC1_CH4 和 ADC2_CH3 各标在两个 GPIO 上，未标出唯一的 GPIO 映射。斜线分隔的是相互冲突的标注，实际通道待核对。

#### FSPI

| FSPI     | CLK    | WP              | Q      | CS0    | HD    | D      |
| :------: | :----: | :-------------: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO12 | GPIO14 / GPIO38 | GPIO13 | GPIO10 | GPIO9 | GPIO11 |

#### JTAG

| JTAG     | TDO    | TDI    | TCK    | TMS    |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO40 | GPIO41 | GPIO39 | GPIO42 |

#### 时钟输出

| Clock    | CLK_OUT1 | CLK_OUT2 |
| :------: | :------: | :------: |
| ESP32-S3 | GPIO43   | GPIO44   |

#### STEMMA QT / QWIIC

上图左下角四针接口标有 GND、3V3、14 和 13，未标出 SDA 与 SCL 的对应关系。

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单

- 1 × T7-S3 V1.1
- 2 × 2.54 mm 公排针（1 × 10P）
- 2 × 2.54 mm 加长母排针（1 × 10P）
- 2 × 2.54 mm 短母排针（1 × 10P）
- 1 × JST 1.25 mm 2P 连接器

![T7-S3 包装清单](/products/t7-series/t7-s3/index/image/t7-s3-package.jpg)

## 原理图

<!-- 待核对：请补充权威产品信息。 -->

## 数据手册

<!-- 待核对：请补充权威产品信息。 -->

## 软件开发

* [LilyGo-T7-S3 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T7-S3)

## 常见问题

## 版本迭代

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| V1.0 | | 初始版本 |
