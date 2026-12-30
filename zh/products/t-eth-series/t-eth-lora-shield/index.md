---
title: LILYGO T-ETH LoRa Shield
show_source: false
tags: LoRa, SX1262, GPS, Ethernet, Shield
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-eth-elite-1?variant=44498256298165" />
<SkuBadge sku="H744-04" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-eth-series/t-eth-lora-shield/index/image/t-eth-lora-shield-1.jpg', alt: 'T-ETH LoRa Shield 正面图' },
  { src: '/products/t-eth-series/t-eth-lora-shield/index/image/t-eth-lora-shield-2.jpg', alt: 'T-ETH LoRa Shield 实物图' },
  { src: '/products/t-eth-series/t-eth-lora-shield/index/image/t-eth-lora-shield-3.jpg', alt: 'T-ETH LoRa Shield 引脚图' }
]" />

## 概述

LILYGO T-ETH LoRa Shield 是一款专为 T-ETH-Elite 主板设计的扩展模块，集成多频段 LoRa 通信（支持 T-LR1121、SX1262/SX1276/SX1280 等模块，覆盖 2.4GHz 及 830-945MHz 频段）与 L76K 高精度 GPS 定位，适用于远距离物联网通信与位置追踪。提供 40-PIN GPIO（兼容树莓派布局）、SPI 接口及控制引脚，支持快速部署 LoRa 终端节点，广泛应用于物流追踪、资产定位、野外传感器数据回传等场景。

**适用组合：** T-ETH-Elite 主板 + T-ETH-LoRa 扩展板

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher />

### 示例应用

更多示例代码请参考 [GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGO-T-ETH-Series/tree/master)。

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台
1. [VS Code](https://code.visualstudio.com/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [Platform IO](https://platformio.org/)


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- 多频段 LoRa：支持 SX1276/SX1262/SX1280/T-LR1121，覆盖 2.4GHz 及 830-945MHz
- L76K GPS 模块，高精度定位
- 40-PIN GPIO 扩展（兼容树莓派）
- SPI 接口（MISO/MOSI/SCLK/CS）及 RST/IRQ/BUSY 控制引脚
- 4 × M2.5 安装孔

## 产品参数

| 组件 | 描述 |
| :--: | :--: |
| LoRa | SX1276/SX1262/SX1280/T-LR1121 |
| 频段 | 2.4GHz 及 830-945MHz |
| GPS | L76K |
| 接口 | SPI + 40-PIN GPIO（兼容树莓派） |
| 安装孔 | 4 × M2.5 |

## 引脚图

<img src="/products/t-eth-series/t-eth-lora-shield/index/image/t-eth-lora-shield-3.jpg" alt="T-ETH LoRa Shield 引脚图" width=100%>

### 引脚映射

#### GPS 和 LoRa


| GPS | GPS_RX | GPS_TX |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO42 |

| LoRa | RADIO_MISO | RADIO_MOSI | RADIO_SCLK | RADIO_CS | RADIO_RST | RADIO_IRQ | RADIO_BUSY |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO9 | GPIO11 | GPIO10 | GPIO12 | GPIO46 | GPIO8 | GPIO16 |

| 按键 | Button ADC |
| :------: | :----: |
| ESP32-S3 | GPIO7 |

#### 扩展接口


| 扩展接口 | SDA | SCL | TX | RX | 3V3 | 5V | GND |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO17 | GPIO18 | GPIO2 | GPIO1 | 3V3 | 5V | GND |
## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单


> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

* [T-ETH-ELite-LoRa-Shield](/products/t-eth-series/t-eth-lora-shield/index/hardware/T-ETH-ELite-LoRa-Shield.pdf)

## 数据手册

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## 软件开发

* [LilyGO-T-ETH-Series GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGO-T-ETH-Series/tree/master)

### 依赖库

* [AceButton](https://github.com/bxparks/AceButton)
* [Adafruit_NeoPixel](https://github.com/adafruit/Adafruit_NeoPixel)
* [Adafruit_BME280_Library](https://github.com/adafruit/Adafruit_BME280_Library)
* [ESPAsyncWebServer](https://github.com/me-no-dev/ESPAsyncWebServer)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)

## 常见问题

* **Q. T-ETH LoRa Shield 必须配合 T-ETH-Elite 使用吗？**<br>
  A. 是的，该扩展板专为 T-ETH-Elite 主板设计，需要与主板组合使用。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :----------------: |
| T-ETH-ELite-LoRa-Shield_V1.0 | — | 初始版本 |
