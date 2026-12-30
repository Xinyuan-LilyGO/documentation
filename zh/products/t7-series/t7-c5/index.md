---
title: T7-C5
show_source: false
tags: ESP32-C5, WiFi6, 5GHz, Thread, Zigbee, Bluetooth5, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t7-c5" />
<SkuBadge sku="H723-01-A" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t7-series/t7-c5/index/image/t7-c5-1.jpg', alt: 'T7-C5 正面图' },
  { src: '/products/t7-series/t7-c5/index/image/t7-c5-2.jpg', alt: 'T7-C5 背面图' },
  { src: '/products/t7-series/t7-c5/index/image/t7-c5-3.jpg', alt: 'T7-C5 尺寸图' },
]" />

## 概述

LILYGO T7-C5 基于 **ESP32-C5-MINI-1** 模组，这是乐鑫首款支持 **双频 Wi-Fi 6（802.11ax，2.4 GHz + 5 GHz）** 的芯片，同时支持蓝牙 5 和 IEEE 802.15.4（Thread/Zigbee）。配备 4 MB Flash、USB-C 接口和紧凑外形，专为需要高吞吐量无线连接和多协议支持的下一代智能家居及工业 IoT 应用设计。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t7-c5" />

### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software)
2. 安装 ESP32 Arduino 核心（v3.x 或更高版本，支持 ESP32-C5）
3. 在 **工具 → 开发板** 中选择 **ESP32C5 Dev Module**

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->

### ESP-IDF

1. 安装 [ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/latest/) v5.3 或更高版本
2. 设置目标：`idf.py set-target esp32c5`
3. 编译并烧录：`idf.py build flash`

## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- ESP32-C5-MINI-1 @ 240 MHz，RISC-V 单核
- 双频 Wi-Fi 6（802.11ax）：2.4 GHz + 5 GHz
- 蓝牙 5（LE）
- IEEE 802.15.4（Thread / Zigbee）
- 4 MB Flash，USB-C

## 产品参数

| 参数 | 值 |
| --- | --- |
| MCU | ESP32-C5-MINI-1，RISC-V @ 240 MHz |
| Flash | 4 MB |
| Wi-Fi | 2.4 GHz + 5 GHz，802.11ax（Wi-Fi 6） |
| 蓝牙 | Bluetooth 5（LE） |
| 802.15.4 | Thread / Zigbee |
| USB | 1 × USB-C |

![T7-C5 规格参数](/products/t7-series/t7-c5/index/image/t7-c5-info.jpg)

## 引脚图

<img src="/products/t7-series/t7-c5/index/image/t7-c5-pinout.jpg" alt="T7-C5 引脚图" width=100%>

### 引脚映射

#### QWIIC（I2C）

| QWIIC    | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-C5 | GPIO3 | GPIO2 |

#### UART

| UART     | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-C5 | GPIO11 | GPIO12 |

图中 UART 接口从左到右依次为 GND、3V、TX、RX，QWIIC 接口按 1 至 4 脚依次为 GND、3V3、SDA、SCL。

#### SDIO

| SDIO     | CLK   | D0    |
| :------: | :---: | :---: |
| ESP32-C5 | GPIO9 | GPIO8 |

#### ADC

| ADC1     | CH0   | CH1   | CH2   | CH3   | CH4   | CH5   |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: |
| ESP32-C5 | GPIO1 | GPIO0 | GPIO3 | GPIO4 | GPIO5 | GPIO6 |

#### 排针

按上图背面方向，左侧排针从上到下为 GPIO9、GPIO27、GPIO26、GPIO25、GPIO24、GPIO23、GND、5V、GPIO15、GPIO8。右侧为 EN、GPIO3、GPIO4、GPIO5、GPIO6、GPIO0、GPIO1、3V3、GPIO7、GPIO10。

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单
- 1 × T7-C5
- 2 × 排针
- 1 × 电源线


![包装清单图片 1](/products/t7-series/t7-c5/index/image/package-contents-1.jpg)

## 原理图

<!-- 待核对：请补充权威产品信息。 -->

## 数据手册

<!-- 待核对：请补充权威产品信息。 -->

## 软件开发

* [LilyGo-T7-C5 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T7-C5)

## 常见问题

* **Q. Wi-Fi 6 的优势是什么？**  A. Wi-Fi 6 相比 Wi-Fi 4 提供更高吞吐量、更低延迟，在密集无线环境下性能更佳。
* **Q. 支持 5 GHz 网络吗？**  A. 支持。ESP32-C5 是首款支持双频（含 5 GHz）Wi-Fi 的 ESP32 芯片。

## 版本迭代

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| V1.0 | | 初始版本 |
