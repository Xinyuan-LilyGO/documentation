---
title: T-TWR-Plus
show_source: false
tags: ESP32-S3, SA868, VHF, UHF, Walkie-Talkie, GPS, OLED, Radio, APRS
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/en-us/products/t-twr-plus" />
<SkuBadge sku="H632" />
<SkuBadge sku="H633" />
<SkuBadge sku="H645" />
<SkuBadge sku="H646" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-twr-series/t-twr-plus/index/image/t-twr-plus-1.jpg', alt: 'T-TWR-Plus 正面图' },
  { src: '/products/t-twr-series/t-twr-plus/index/image/t-twr-plus-2.jpg', alt: 'T-TWR-Plus 背面图' },
  { src: '/products/t-twr-series/t-twr-plus/index/image/t-twr-plus-3.jpg', alt: 'T-TWR-Plus 尺寸图' },
  { src: '/products/t-twr-series/t-twr-plus/index/image/t-twr-plus-info.jpg', alt: 'T-TWR-Plus 规格参数' },
]" />

## 概述

LILYGO T-TWR-Plus 是一款可编程对讲机开发板，基于 **ESP32-S3-WROOM-1**（双核 LX7，16 MB Flash，8 MB PSRAM），集成 **SA868 UHF 无线模块**（400–480 MHz）。配备 **1.3 英寸 SH1106 OLED**、**L76K GNSS** 接收器、PTT 按键、扬声器、麦克风、TF 卡槽和 21700 电池座。兼容 OpenRTX 和 APRS，可实现完全自定义的无线电应用。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-twr-plus" />

### 示例应用

| 示例 | PlatformIO/Arduino | ESP-IDF | 描述 |
| :-----: | :----------------: | :-----: | :---------: |
| [T-TWR](https://github.com/Xinyuan-LilyGO/T-TWR) | ✓ | | SA868 无线电、GPS、OLED、音频示例 |

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
2. 在 **工具 → 开发板** 中配置：

| Arduino IDE 设置 | 值 |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Flash Size | **16MB (128Mb)** |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| USB Mode | **CDC and JTAG** |

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->


## 相关视频

- [T-TWR Plus 工厂生产实拍](https://www.youtube.com/watch?v=NAwmVrDkx2Q)

## 主要特性

- ESP32-S3-WROOM-1，双核 LX7 @ 240 MHz，Wi-Fi + 蓝牙 5.0
- SA868 UHF 无线模块，400–480 MHz（可选 VHF 136–174 MHz）
- 16 MB Flash，8 MB PSRAM
- 1.3 英寸 SH1106 OLED（128×64，I2C）
- L76K GNSS（GPS/北斗/GLONASS）
- PTT 按键、扬声器、麦克风
- TF 卡槽，21700 电池座
- 兼容 OpenRTX、APRS

## 产品参数

| 参数 | 值 |
| --- | --- |
| SOC | ESP32-S3-WROOM-1，双核 LX7 @ 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB |
| 无线 | Wi-Fi 2.4 GHz，蓝牙 5.0 |
| 无线电 | SA868 UHF 400–480 MHz |
| 显示屏 | 1.3 英寸 SH1106 OLED，128×64 |
| GNSS | L76K |
| 存储 | TF 卡槽 |
| 电池 | 21700 锂离子电池座 |

![T-TWR-Plus 规格参数](/products/t-twr-series/t-twr-plus/index/image/t-twr-plus-info.jpg)


## 引脚图

<img src="/products/t-twr-series/t-twr-plus/index/image/t-twr-plus-pinout.jpg" alt="T-TWR-Plus 引脚图" width=100%>

### 引脚映射

#### PTT 按键

| Button   | PTT   |
| :------: | :---: |
| ESP32-S3 | GPIO3 |

#### 对讲机模块

| SA868    | TX     | RX     | PTT    | PD     | RF     | AU    |
| :------: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO39 | GPIO48 | GPIO41 | GPIO40 | GPIO38 | GPIO1 |

上图主板视图将 RF 标为 **GPIO38**，右上角模块视图标为 **GPIO39**，后者还标为 TX。使用前请核对相应版本的原理图。

#### 麦克风

| Microphone | MIC    |
| :--------: | :----: |
| ESP32-S3   | GPIO18 |

#### SPI

| SPI      | MOSI   | MISO   | SCK    | CS     |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO11 | GPIO13 | GPIO12 | GPIO10 |

#### OLED 显示屏

| SH1106   | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO9 |

#### 电源管理

| AXP2102  | SDA   | SCL   | IRQ   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO9 | GPIO4 |

#### QWIIC（I2C）

| QWIIC    | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO9 |

OLED、电源管理芯片和 QWIIC 共用 I2C 总线。LDO1、LDO2、LDO3、DC1、DC5 是电源输出。

#### GNSS

| L76K     | TX    | RX    | PPS   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO6 | GPIO5 | GPIO7 |

#### 电池检测

| Battery  | ADC    |
| :------: | :----: |
| ESP32-S3 | GPIO15 |

#### 旋转编码器

| Encoder  | A      | B      | OK     |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO47 | GPIO46 | GPIO21 |

#### RGB LED

| WS2812   | DATA   |
| :------: | :----: |
| ESP32-S3 | GPIO42 |

#### 时钟输出

| Clock    | CLK_OUT1 | CLK_OUT2 |
| :------: | :------: | :------: |
| ESP32-S3 | GPIO43   | GPIO44   |

#### UART

| UART     | U0CTS  | U0RTS  |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO16 | GPIO15 |

GPIO15 同时标为 BAT ADC 和 U0RTS，使用 UART 硬件流控时请注意引脚复用。

扩展接口还引出 GPIO2、GPIO11、GPIO12、GPIO13、GPIO14 和 GPIO45。

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单


> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

* [T-TWR-Plus Rev2.0 原理图](/products/t-twr-series/t-twr-plus/index/hardware/T-TWR-Plus_Rev2.0.pdf)
* [T-TWR-Plus Rev2.1 原理图](/products/t-twr-series/t-twr-plus/index/hardware/T-TWR-Plus_Rev2.1.pdf)

## 数据手册

<!-- 待核对：请补充权威产品信息。 -->

## 软件开发

* [T-TWR GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-TWR)
* [OpenRTX 开源无线电固件](https://github.com/OpenRTX/OpenRTX)
* [ESP32APRS T-TWR](https://github.com/nakhonthai/ESP32APRS_T-TWR)

## 常见问题

* **Q. 支持哪些频段？**  A. 标准版使用 SA868 UHF 模块（400–480 MHz），另有 VHF 版本（136–174 MHz）可选。
* **Q. 可以用于业余无线电吗？**  A. SA868 模块支持 FM 语音发射，请确认您持有当地的业余无线电执照。

## 版本迭代

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| V1.0 | | 初始版本 |


## 功耗参考

| 硬件版本 | 模式 / 测试固件 | 电流 |
| :-- | :-- | :-- |
| T-TWR Rev2.1 | 深度睡眠 / `Factory` 示例 | 约 680 µA |

> 数据来自[官方 T-TWR 仓库](https://github.com/Xinyuan-LilyGO/T-TWR#faq)。无线电发射电流明显更高，并随发射功率档位变化；请使用能够满足峰值电流需求的电池。
