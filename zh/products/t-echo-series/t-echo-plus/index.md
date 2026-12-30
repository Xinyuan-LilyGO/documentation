---
title: T-Echo-Plus
show_source: false
tags: NRF52840, LoRa, SX1262, E-Ink, Meshtastic, GPS, BLE, BHI260AP
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/en-us/products/t-echo-plus" />
<SkuBadge sku="K275-A-01" />
<SkuBadge sku="K275-A" />
<SkuBadge sku="K275-A-02" />
<SkuBadge sku="K275-A-03" />
<SkuBadge sku="K275-01" />
<SkuBadge sku="K275" />
<SkuBadge sku="K275-02" />
<SkuBadge sku="K275-03" />
<SkuBadge sku="K275-C-01" />
<SkuBadge sku="K275-C" />
<SkuBadge sku="K275-C-02" />
<SkuBadge sku="K275-C-03" />
<SkuBadge sku="K275-B-01" />
<SkuBadge sku="K275-B" />
<SkuBadge sku="K275-B-02" />
<SkuBadge sku="K275-B-03" />
<SkuBadge sku="K269-A-01" />
<SkuBadge sku="K269-A" />
<SkuBadge sku="K269-A-02" />
<SkuBadge sku="K269-A-03" />
<SkuBadge sku="K269-01" />
<SkuBadge sku="K269" />
<SkuBadge sku="K269-02" />
<SkuBadge sku="K269-03" />
<SkuBadge sku="K269-C-01" />
<SkuBadge sku="K269-C" />
<SkuBadge sku="K269-C-02" />
<SkuBadge sku="K269-C-03" />
<SkuBadge sku="K269-B-01" />
<SkuBadge sku="K269-B" />
<SkuBadge sku="K269-B-02" />
<SkuBadge sku="K269-B-03" />
<SkuBadge sku="DEK269" />
<SkuBadge sku="USK269-A" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-echo-series/t-echo-plus/index/image/t-echo-plus-1.jpg', alt: 'T-Echo-Plus 正面图' },
  { src: '/products/t-echo-series/t-echo-plus/index/image/t-echo-plus-2.jpg', alt: 'T-Echo-Plus 背面图' },
  { src: '/products/t-echo-series/t-echo-plus/index/image/t-echo-plus-3.jpg', alt: 'T-Echo-Plus 尺寸图' },
  { src: '/products/t-echo-series/t-echo-plus/index/image/t-echo-plus-info.jpg', alt: 'T-Echo-Plus 规格参数' },
]" />

## 概述

LILYGO T-Echo-Plus 是 T-Echo 的升级版本，专为 Meshtastic 网状网络设计。采用 **Nordic nRF52840** MCU（蓝牙 5.0 + NFC），搭配 **Semtech SX1262 LoRa** 收发器（433/868/915 MHz），配备 **1.54 英寸电子墨水屏**、**L76K GNSS** 接收器、**BHI260AP** 智能传感器中枢（IMU）、蜂鸣器和振动马达。相比标准 T-Echo，新增了传感器中枢、蜂鸣器和振动反馈，适用于离网通信、资产追踪和便携式 Meshtastic 节点。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-echo-plus" />

### 示例应用

| 示例 | PlatformIO/Arduino | ESP-IDF | 描述 |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-T-Echo](https://github.com/Xinyuan-LilyGO/LilyGo-T-Echo) | ✓ | | LoRa、电子墨水屏、GPS、Meshtastic 示例 |

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->

### Meshtastic

直接通过 [flasher.meshtastic.org](https://flasher.meshtastic.org/) 烧录 Meshtastic 固件，选择 T-Echo 设备即可。也可通过 Meshtastic Android/iOS 应用进行配置。

## 相关视频

- [T-Echo Plus 新版本介绍](https://www.youtube.com/watch?v=dnpQUUoGmmU)

## 主要特性

- Nordic nRF52840 @ 64 MHz，蓝牙 5.0 + NFC
- Semtech SX1262 LoRa（433/868/915 MHz），最大 +22 dBm，灵敏度 −139 dBm
- 1.54 英寸电子墨水屏（超低功耗，强光下可读）
- L76K GNSS（支持 GPS/北斗/GLONASS/QZSS）
- BHI260AP 智能传感器中枢（六轴 IMU）
- 蜂鸣器 + 振动马达（相比标准 T-Echo 新增）
- 支持锂聚合物电池充电
- 兼容 Meshtastic

## 产品参数

| 参数 | 值 |
| --- | --- |
| MCU | Nordic nRF52840，64 MHz，蓝牙 5.0 + NFC |
| Flash | 2 MB（MCU 内置） |
| RAM | 256 KB |
| LoRa | SX1262，433/868/915 MHz，+22 dBm |
| 蓝牙 | Bluetooth 5.0 |
| 显示屏 | 1.54 英寸电子墨水屏 |
| GNSS | L76K |
| IMU | BHI260AP 传感器中枢 |
| 提示 | 蜂鸣器 + 振动马达 |
| USB | 1 × USB-C |

![T-Echo-Plus 规格参数](/products/t-echo-series/t-echo-plus/index/image/t-echo-plus-info.jpg)

## 引脚图

<img src="/products/t-echo-series/t-echo-plus/index/image/t-echo-plus-pinout.jpg" alt="T-Echo-Plus 引脚图" width=100%>

### 引脚映射

#### LoRa

| SX1262   | MISO  | MOSI  | SCLK  | CS    | RST   | DIO1  | BUSY  | DIO3  |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 | P0.23 | P0.22 | P0.19 | P0.24 | P0.25 | P0.20 | P0.17 | P0.21 |

#### GNSS

| L76K     | TX    | RX    | Wake  | Reset | PPS   |
| :------: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 | P1.08 | P1.09 | P1.02 | P1.05 | P1.04 |

#### 电子纸

| E-Paper  | MISO  | MOSI  | SCLK  | CS    | DC    | RST   | BUSY  | BL    |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 | P1.06 | P0.29 | P0.31 | P0.30 | P0.28 | P0.02 | P0.03 | P1.11 |

#### 蜂鸣器

| Buzzer   | BUZZER |
| :------: | :----: |
| nRF52840 | P0.06  |

#### 振动马达

| Motor    | EN    |
| :------: | :---: |
| nRF52840 | P0.08 |

马达驱动使用 I2C，图中仅标出了使能引脚。

#### IMU

| BHI260AP | SDA   | SCL   |
| :------: | :---: | :---: |
| nRF52840 | P0.26 | P0.27 |

#### RTC

| RTC      | RTC   |
| :------: | :---: |
| nRF52840 | P0.16 |

#### 电池检测

| Battery  | ADC   |
| :------: | :---: |
| nRF52840 | P0.04 |

#### 电源

| Power    | EN    |
| :------: | :---: |
| nRF52840 | P0.12 |

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单


![包装清单图片 1](/products/t-echo-series/t-echo-plus/index/image/package-contents-1.jpg)


## 原理图

<!-- 待核对：请补充权威产品信息。 -->

## 数据手册

<!-- 待核对：请补充权威产品信息。 -->

## 软件开发

* [LilyGo-T-Echo GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGo-T-Echo)
* [Meshtastic 固件](https://github.com/meshtastic/firmware)

## 常见问题

* **Q. 如何烧录 Meshtastic？**  A. 访问 [flasher.meshtastic.org](https://flasher.meshtastic.org/)，选择 T-Echo 设备，按提示完成烧录。
* **Q. 与标准 T-Echo 的区别？**  A. T-Echo-Plus 新增了 BHI260AP 智能传感器中枢、蜂鸣器和振动马达。

## 版本迭代

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| V1.0 | | 初始版本，新增 BHI260AP、蜂鸣器、振动马达 |
