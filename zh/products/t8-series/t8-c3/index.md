---
title: T8-C3
show_source: false
tags: ESP32-C3, RISC-V, Wi-Fi, Bluetooth, MicroPython, TF 卡
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t8-c3" />
<!-- SKU 待核对。 -->

<ImageGallery :columns="3" :images="[
  { src: '/products/t8-series/t8-c3/index/image/t8-c3-1.jpg', alt: 'T8-C3 正面图' },
  { src: '/products/t8-series/t8-c3/index/image/t8-c3-2.jpg', alt: 'T8-C3 背面图' },
  { src: '/products/t8-series/t8-c3/index/image/t8-c3-dimensions.jpg', alt: 'T8-C3 尺寸图' },
]" />

## 概述

LILYGO T8-C3 是基于 ESP32-C3 的低功耗开发板。它使用单核 RISC-V MCU，提供 2.4 GHz Wi-Fi、Bluetooth 5 LE、TF 卡槽、USB Type-C、锂电池接口和 3D 天线，适合低功耗 IoT、传感器节点和 MicroPython 应用。T8-C3 与 T8-S3 是两款不同的硬件，不能共用引脚和资源配置。

当前 LILYGO 购买页使用 T8 产品页展示相关型号，C3 资料和示例代码请以 [T8-C3 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T8-C3)为准。

## 快速开始

- PlatformIO：克隆 [T8-C3 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T8-C3)，使用 `esp32-c3-devkitm-1` 环境。
- Arduino IDE：选择 **ESP32C3 Dev Module**。
- MicroPython：下载 [ESP32-C3 固件](https://micropython.org/download/esp32c3/)，烧录地址使用 `0x0`。
- USB、TF 卡和电池接口的引脚请先对照下方引脚表，避免套用 T8-S3 的配置。

详细操作步骤见[快速开始](./quick-start)。

<ProductFirmwareFlasher product-id="t8-c3" />

### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->


## 相关视频

<!-- 待核对：请补充 T8-C3 的权威视频链接。 -->

## 主要特性

- ESP32-C3 单核 RISC-V 处理器，最高 160 MHz
- 4 MB Flash，无 PSRAM
- 2.4 GHz Wi-Fi 802.11 b/g/n
- Bluetooth 5 LE
- TF 卡槽，SPI 引脚独立列出
- USB Type-C、复位键、BOOT 键和电池开关
- JST-PH 1.25 mm 2 针锂电池接口
- 3D Wi-Fi 天线，并支持外接 IPEX 天线改装

## 产品参数

| 参数 | 值 |
| --- | --- |
| SoC | ESP32-C3，单核 RISC-V，最高 160 MHz |
| Flash | 4 MB |
| PSRAM | 无 |
| 无线 | 2.4 GHz Wi-Fi 802.11 b/g/n，Bluetooth 5 LE |
| 存储 | TF 卡槽，SPI 模式 |
| USB | 1 × USB Type-C，ESP32-C3 原生 USB |
| 电池接口 | JST-PH 1.25 mm，2 针，支持锂电池充电管理 |
| 天线 | 板载 3D 天线，可改接 IPEX 外置天线 |
| 尺寸 | 约 63 × 26 × 13 mm |

## 引脚图

<img src="/products/t8-series/t8-c3/index/image/t8-c3-pinout.jpg" alt="T8-C3 引脚图" width=100%>

### 引脚映射

#### TF 卡（V1.1）

| TF       | CS    | SCK   | MISO / DAT0 | MOSI  |
| :------: | :---: | :---: | :---------: | :---: |
| ESP32-C3 | GPIO6 | GPIO4 | **GPIO5**   | GPIO7 |

上图将 MISO 标为 GPIO2。V1.1 原理图和 `example/test/test.ino` 均使用 **GPIO5**，其他硬件版本请按相应原理图核对。

#### 按键（V1.1）

| Button   | BOOT  |
| :------: | :---: |
| ESP32-C3 | GPIO9 |

上图将 BOOT 标为 GPIO8，V1.1 原理图中 BOOT 按键 K4 接到 GPIO9。

#### 板载 LED

| LED      | LED_PIN |
| :------: | :-----: |
| ESP32-C3 | GPIO3   |

#### 电池检测

| Battery  | ADC   |
| :------: | :---: |
| ESP32-C3 | GPIO0 |

#### ADC

| ADC      | ADC1_CH0 | ADC1_CH1 | ADC1_CH2 | ADC1_CH3 | ADC1_CH4 | ADC2_CH0 |
| :------: | :------: | :------: | :------: | :------: | :------: | :------: |
| ESP32-C3 | GPIO0    | GPIO1    | GPIO2    | GPIO3    | GPIO4    | GPIO5    |

#### FSPI

| FSPI     | Q     | HD    | WP    | CLK   | D     | CS0    |
| :------: | :---: | :---: | :---: | :---: | :---: | :----: |
| ESP32-C3 | GPIO2 | GPIO4 | GPIO5 | GPIO6 | GPIO7 | GPIO10 |

#### UART0

| UART0    | RX     | TX     |
| :------: | :----: | :----: |
| ESP32-C3 | GPIO20 | GPIO21 |

#### USB

| USB      | D−     | D+     |
| :------: | :----: | :----: |
| ESP32-C3 | GPIO18 | GPIO19 |

V1.1 两侧排针引出 GPIO0、GPIO1、GPIO2、GPIO3、GPIO9、GPIO10、GPIO20 和 GPIO21，另有 3V3、5V、GND 和 RST。原生 USB 的 GPIO18、GPIO19 未引出到排针。

## 尺寸图

![T8-C3 尺寸图](/products/t8-series/t8-c3/index/image/t8-c3-dimensions.jpg)

官方 DXF 尺寸文件：[T8-C3_V1.1.dxf](/products/t8-series/t8-c3/index/hardware/T8-C3_V1.1.dxf)

## 包装清单
- 1 × T8-C3
- 2 × PH2.54 排针（1 × 15P）
- 1 × JST 1.25 mm 2P 连接线


![T8-C3 包装内容](/products/t8-series/t8-c3/index/image/t8-c3-package.jpg)

## 原理图

- [T8-C3 V1.1 原理图](/products/t8-series/t8-c3/index/hardware/T8-C3_V1.1.pdf)

## 数据手册

- [ESP32-C3 数据手册](/datasheet/esp32-c3_datasheet_en.pdf)

## 软件开发

- [T8-C3 GitHub 示例代码](https://github.com/Xinyuan-LilyGO/T8-C3)
- [Arduino-ESP32 文档](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
- [ESP-IDF 文档](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c3/)
- [MicroPython ESP32-C3 下载页](https://micropython.org/download/esp32c3/)

## 常见问题

- **Q. T8-C3 是否有 PSRAM？**<br>
  A. 没有。T8-C3 使用 4 MB Flash，PSRAM 相关 API 不适用于此型号。
- **Q. Arduino IDE 应选择哪个开发板？**<br>
  A. 选择 **ESP32C3 Dev Module**，不要使用 ESP32-S3 或 ESP32 Wrover 配置。
- **Q. TF 卡使用哪些引脚？**<br>
  A. 按 V1.1 原理图和仓库示例，CS=GPIO6、SCK=GPIO4、MISO=GPIO5、MOSI=GPIO7。官方引脚图上的 MISO 标注为 GPIO2，使用前请核对硬件修订版。

## 版本迭代

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| V1.1 | | 当前公开原理图版本 |
