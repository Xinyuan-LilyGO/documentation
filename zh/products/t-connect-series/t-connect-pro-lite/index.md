---
title: LILYGO T-Connect Pro Lite
show_source: false
tags: ESP32-S3, LoRa, CAN, Ethernet, RS485, Industrial
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-connect-pro?variant=52093076308149" />
<SkuBadge sku="H788" />
<SkuBadge sku="H788-01" />
<SkuBadge sku="H788-03" />
<SkuBadge sku="H788-02" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-connect-series/t-connect-pro-lite/index/image/t-connect-pro-lite-1.jpg', alt: 'T-Connect Pro Lite' }
]" />

## 概述

T-Connect Pro Lite 是 T-Connect Pro 的无屏独立硬件版本，采用 ESP32-S3，集成 LoRa、以太网、CAN、RS485/RS232 和继电器接口。它与带 ST7796 触摸屏的 T-Connect Pro 使用不同的硬件配置，不能将带屏版本的屏幕或触摸示例直接用于本产品。H788 系列 SKU 仅按 LoRa 频段区分，共用本页面。

| 射频版本 | SKU |
| :-- | :-- |
| 915 MHz | `H788` |
| 868 MHz | `H788-01` |
| 920 MHz | `H788-03` |
| 433 MHz | `H788-02` |

## 快速开始

<ProductFirmwareFlasher />

### 示例应用

- [T-Connect-Pro 示例](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/Original_Test)
- [CAN 示例](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/CAN)
- [RS485 示例](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/RS485)
- [以太网示例](https://github.com/Xinyuan-LilyGO/T-Connect-Pro/tree/main/examples/Ethernet_HTTP)

### PlatformIO

克隆 [T-Connect-Pro](https://github.com/Xinyuan-LilyGO/T-Connect-Pro)，在 `platformio.ini` 中选择无屏版本对应示例并上传。

### Arduino

安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 ESP32 开发板支持包，选择 **ESP32S3 Dev Module**，再按照仓库说明配置端口。

### 开发平台

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## 相关视频

<!-- 待核对：请补充权威产品视频。 -->

## 主要特性

- ESP32-S3 双核 LX7，16 MB Flash，8 MB PSRAM
- LoRa、W5500 以太网、CAN、RS485/RS232
- 10 A 继电器输出，12–24 V DC 宽电压输入
- 无 ST7796 屏幕和 CST226SE 触摸模块，保留工业接口
- H788 系列仅改变 LoRa 频段

## 产品参数

| 组件 | 参数 |
| :-- | :-- |
| MCU | ESP32-S3-R8 |
| Flash / PSRAM | 16 MB / 8 MB |
| LoRa | SX1262 / HPD16A，按 SKU 选择频段 |
| 以太网 | W5500 |
| CAN | TD501MCANFD |
| RS485 / RS232 | TD501D485H-A / TD501D232H |
| 继电器 | 10 A 输出 |
| 电源输入 | 12–24 V DC / 5 V USB |

## 引脚图

<img src="/products/t-connect-series/t-connect-pro-lite/index/image/t-connect-pro-lite-pinout.jpg" alt="T-Connect Pro Lite 引脚图" width=100%>

### 引脚映射

#### QWIIC 1 (I2C)

| QWIIC 1  | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO40 |

#### QWIIC 2 (I2C)

| QWIIC 2  | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO2 | GPIO1 |

#### UART

| UART     | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO16 | GPIO15 |

#### LoRa

| SX1262   | CS     | INT/DIO1 | RST    | SCLK   | MOSI   | MISO   | BUSY   |
| :------: | :----: | :------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO14 | GPIO45   | GPIO42 | GPIO12 | GPIO11 | GPIO13 | GPIO38 |

#### 以太网

| W5500    | CS     | MOSI   | SCLK   | MISO   | RST    | INT   |
| :------: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO10 | GPIO11 | GPIO12 | GPIO13 | GPIO48 | GPIO9 |

SX1262 和 W5500 共用 SPI 总线，分别通过 GPIO14 和 GPIO10 片选。

#### RS232

| RS232    | TX    | RX    |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO4 | GPIO5 |

#### RS485

| RS485    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO17 | GPIO18 |

#### CAN

| CAN      | TX    | RX    |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO6 | GPIO7 |

#### 继电器

| Relay    | RELAY |
| :------: | :---: |
| ESP32-S3 | GPIO8 |

#### RGB LED

| WS2812   | DATA1  | DATA2 | DATA3  | DATA4  |
| :------: | :----: | :---: | :----: | :----: |
| ESP32-S3 | GPIO46 | GPIO3 | GPIO21 | GPIO41 |

#### 按键

| Button   | A      | B      | BOOT  |
| :------: | :----: | :----: | :---: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO0 |

按键 A、B 分别与 QWIIC 1 的 SDA、SCL 共用 GPIO39、GPIO40。

## 尺寸图

![T-Connect Pro Lite 尺寸图](/products/t-connect-series/t-connect-pro-lite/index/image/t-connect-pro-lite-dimensions.jpg)

## 包装清单

![T-Connect Pro Lite 包装清单](/products/t-connect-series/t-connect-pro-lite/index/image/package-contents-1.jpg)

## 原理图

- [T-Connect-Pro V1.0](/products/t-connect-series/t-connect-pro/index/hardware/T-Connect-Pro_V1.0.pdf)
- [T-Connect-Pro V1.1](/products/t-connect-series/t-connect-pro/index/hardware/T-Connect-Pro_v1.1.pdf)

## 数据手册

- [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
- [SX1262 Datasheet](/datasheet/DS_SX1261-2_V2_1.pdf)
- [W5500 Datasheet](/datasheet/W5500_Datasheet.pdf)

## 软件开发

- [T-Connect-Pro GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Connect-Pro)

### 依赖库

以仓库中的 `platformio.ini` 和库目录为准。

## 常见问题

* **Q. T-Connect Pro Lite 是否有屏幕？**<br>
  A. 没有。H788 系列是无屏版本，带屏版本请查看 T-Connect Pro 文档。

* **Q. 不同 H788 SKU 的代码是否不同？**<br>
  A. PCB 和接口定义相同，主要差异是 LoRa 频段。请按 SKU 选择对应射频配置。

## 版本迭代

| 版本 | 日期 | 说明 |
| :-- | :-- | :-- |
| T-Connect Pro Lite | — | 无屏硬件版本，H788 系列按 LoRa 频段销售 |
