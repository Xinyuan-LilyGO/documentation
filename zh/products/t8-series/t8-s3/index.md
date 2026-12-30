---
title: T8-S3
show_source: false
tags: ESP32-S3, PSRAM, Wi-Fi, Bluetooth, MicroPython, TF 卡
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t8-c3" />
<SkuBadge sku="H669" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t8-series/t8-s3/index/image/t8-s3-1.jpg', alt: 'T8-S3 正面图' },
  { src: '/products/t8-series/t8-s3/index/image/t8-s3-2.jpg', alt: 'T8-S3 侧面图' },
  { src: '/products/t8-series/t8-s3/index/image/t8-s3-dimensions.jpg', alt: 'T8-S3 尺寸图' },
]" />

## 概述

LILYGO T8-S3 是基于 ESP32-S3 的高资源开发板，板载 16 MB Flash 和 8 MB PSRAM。它提供 2.4 GHz Wi-Fi、Bluetooth 5、TF 卡槽、USB Type-C、锂电池接口、可编程 LED 和 3D 天线，适合图像处理、MicroPython 和数据密集型 IoT 应用。

T8-S3 与 T8-C3 是两款不同的硬件。T8-S3 的引脚、TF 卡 SPI 配置和内存资源不能套用到 T8-C3。

## 快速开始

- PlatformIO：克隆 [T8-S3 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T8-S3)，使用仓库中的 `esp32s3_flash_16MB` 板卡定义。
- Arduino IDE：选择 **dfrobot_firebeetle2_esp32s3**，并将仓库 `libraries` 目录复制到 Arduino 库目录。
- 使用外部 PSRAM 时启用 PSRAM 支持，Flash 按 16 MB 配置。
- TF 卡和板载 LED 的引脚请使用本页的 T8-S3 配置。

详细操作步骤见[快速开始](./quick-start)。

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

<!-- 待核对：请补充 T8-S3 的权威视频链接。 -->

## 主要特性

- ESP32-S3 双核 Xtensa LX7，最高 240 MHz
- 16 MB Flash，8 MB 外部 PSRAM
- 2.4 GHz Wi-Fi 802.11 b/g/n 和 Bluetooth 5 LE
- TF 卡槽，SPI 引脚为 GPIO10、GPIO11、GPIO12、GPIO13
- GPIO48 板载 LED，GPIO21 电源使能
- USB Type-C、BOOT/RESET 按键和 JST-PH 1.25 mm 2 针电池接口
- 板载 3D Wi-Fi 天线，支持外接 IPEX 天线改装
- 支持 MicroPython、Arduino 和 ESP-IDF

## 产品参数

| 参数 | 值 |
| --- | --- |
| SoC | ESP32-S3，双核 Xtensa LX7，最高 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB，外部 QSPI PSRAM |
| 无线 | 2.4 GHz Wi-Fi 802.11 b/g/n，Bluetooth 5 LE |
| 存储 | TF 卡槽，SPI 模式 |
| USB | 1 × USB Type-C |
| 板载 LED | GPIO48 |
| 电源使能 | GPIO21 |
| 电池接口 | JST-PH 1.25 mm，2 针 |
| 尺寸 | 约 63 × 26 × 7 mm |

![T8-S3 规格参数](/products/t8-series/t8-s3/index/image/t8-s3-info.jpg)

## 引脚图

<img src="/products/t8-series/t8-s3/index/image/t8-s3-pinout.jpg" alt="T8-S3 引脚图" width=100%>

### 引脚映射

#### TF 卡

| TF       | CS     | MOSI   | SCK    | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO10 | GPIO11 | GPIO12 | GPIO13 |

#### 外设供电

| Power    | EN         |
| :------: | :--------: |
| ESP32-S3 | **GPIO21** |

初始化 TF 卡前，将 `Power_Enable_Pin`（**GPIO21**）置为**高电平**。

#### 板载 LED

| LED      | LED_Pin |
| :------: | :-----: |
| ESP32-S3 | GPIO48  |

GPIO48 未引出到排针。

#### 电池检测（V1.2）

| Battery  | BAT_ADC |
| :------: | :-----: |
| ESP32-S3 | GPIO4   |

#### UART

| UART     | TX     | RX     | U0RTS  | U0CTS  | U1TXD  | U1RXD  |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 | GPIO15 | GPIO16 | GPIO17 | GPIO18 |

#### JTAG

| JTAG     | MTMS   | MTDI   | MTDO   | MTCK   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO42 | GPIO41 | GPIO40 | GPIO39 |

#### FSPI

| FSPI     | WP     | Q      | CLK    | D      | CS0    | HD     |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO38 | GPIO37 | GPIO36 | GPIO35 | GPIO34 | GPIO33 |

#### 触摸通道

| Touch    | TOUCH01 | TOUCH02 | TOUCH03 | TOUCH05 | TOUCH06 | TOUCH07 | TOUCH08 | TOUCH09 |
| :------: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: | :-----: |
| ESP32-S3 | GPIO1   | GPIO2   | GPIO3   | GPIO5   | GPIO6   | GPIO7   | GPIO8   | GPIO9   |

#### ADC1

| ADC1     | CH1   | CH2   | CH3   | CH5   | CH6   | CH7   | CH8   | CH9   |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| ESP32-S3 | GPIO1 | GPIO2 | GPIO3 | GPIO5 | GPIO6 | GPIO7 | GPIO8 | GPIO9 |

#### ADC2

| ADC2     | CH3    | CH4    | CH5    | CH6    | CH7    |
| :------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO14 | GPIO15 | GPIO16 | GPIO17 | GPIO18 |

#### 扩展接口

按上图方向，左侧排针引出 GPIO1、GPIO2、GPIO3、GPIO5 至 GPIO9、GPIO14 至 GPIO18、GPIO32 和 GND。右侧排针引出 GPIO21、GPIO33 至 GPIO42、GND、3V3 和 5V。使用 STEMMA QT/QWIIC 接口前，请按所用版本的丝印和原理图核对接线。

## 尺寸图

![T8-S3 尺寸图](/products/t8-series/t8-s3/index/image/t8-s3-dimensions.jpg)

## 包装清单

- T8-S3 主板
- 两排 2.6 mm 间距、1×15 针排针
- 1 根电源线
- 1 条长度 130 mm 的 LED 柔性灯带

![T8-S3 包装清单](/products/t8-series/t8-s3/index/image/t8-s3-package.jpg)

## 原理图

- [T8-S3 V1.2 原理图](/products/t8-series/t8-s3/index/hardware/T8-S3_v1.2.pdf)

## 数据手册

- [ESP32-S3 数据手册](/datasheet/esp32-s3_datasheet_en.pdf)

## 软件开发

- [T8-S3 GitHub 示例代码](https://github.com/Xinyuan-LilyGO/T8-S3)
- [Arduino-ESP32 文档](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
- [ESP-IDF 文档](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)
- [MicroPython ESP32-S3 下载页](https://micropython.org/download/ESP32_GENERIC_S3/)

## 常见问题

- **Q. T8-S3 的 PSRAM 如何启用？**<br>
  A. PlatformIO 使用仓库中的 16 MB 板卡定义并保留 `BOARD_HAS_PSRAM` 配置。Arduino IDE 需要选择支持 PSRAM 的 ESP32-S3 配置。
- **Q. TF 卡初始化失败怎么办？**<br>
  A. 确认使用 SPI 模式，并设置 CS=GPIO10、MOSI=GPIO11、SCK=GPIO12、MISO=GPIO13，同时先将 GPIO21 置高以开启外设供电。
- **Q. T8-S3 和 T8-C3 的程序可以直接互刷吗？**<br>
  A. 不可以。两款芯片架构、Flash/PSRAM 资源和引脚映射都不同，请使用对应仓库和板卡定义。

## 版本迭代

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| V1.0–V1.1 | | 早期硬件版本 |
| V1.2 | 2023-08 | 当前公开原理图和引脚标识版本 |
