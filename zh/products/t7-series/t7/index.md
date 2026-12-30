---
title: T7
show_source: false
tags: ESP32, WROVER, Wi-Fi, Bluetooth, MicroPython, IoT, General Purpose
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/en-us/products/t7-v1-3-mini-32-esp32" />
<SkuBadge sku="H201" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t7-series/t7/index/image/t7-1.jpg', alt: 'T7 正面图' },
  { src: '/products/t7-series/t7/index/image/t7-2.jpg', alt: 'T7 背面图' },
  { src: '/products/t7-series/t7/index/image/t7-3.jpg', alt: 'T7 尺寸图' },
]" />

## 概述

LILYGO T7（Mini32）是一款紧凑型通用 ESP32-WROVER 开发板，基于 **ESP32-WROVER-E** 模组，具备 4–16 MB Flash、8 MB PSRAM、Wi-Fi 和蓝牙 4.2 + BLE。兼容 MicroPython、Arduino 和 ESP-IDF，配备 CH9102 USB 转串口芯片和 STEMMA QT/Qwiic JST 接口，体积小巧，适合原型设计和量产。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher />

### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
2. 在 **工具 → 开发板** 中选择 **ESP32 Wrover Module**，启用 **PSRAM**

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- ESP32-WROVER-E 双核 Xtensa LX6 @ 240 MHz，Wi-Fi + 蓝牙 4.2 + BLE
- 4 或 16 MB Flash，8 MB PSRAM
- CH9102 USB 转串口
- STEMMA QT / Qwiic JST-SH 接口
- 紧凑型 Mini32 外形（40×31 mm）
- 支持 MicroPython，可接锂聚合物电池

## 产品参数

| 参数 | 值 |
| --- | --- |
| SOC | ESP32-WROVER-E，双核 LX6 @ 240 MHz |
| Flash | 4 MB 或 16 MB |
| PSRAM | 8 MB |
| 无线 | Wi-Fi 2.4 GHz，蓝牙 4.2 + BLE |
| 尺寸 | 40 × 31 mm |

## 引脚图

<img src="/products/t7-series/t7/index/image/t7-1.jpg" alt="T7 V1.3 板载引脚丝印" width=100%>

### 引脚映射

V1.3 的排针按上图正面方向排列，USB 接口朝下。每列从上到下依次读取。数字丝印按 GPIO 编号表示，其余按原丝印保留，NC 表示未连接。

#### 左侧排针（外列）

| Left outer | 1     | 2     | 3     | 4      | 5      | 6      | 7     | 8     | 9     | 10    |
| :--------: | :---: | :---: | :---: | :----: | :----: | :----: | :---: | :---: | :---: | :---: |
| ESP32      | GND   | NC    | VN    | GPIO35 | GPIO33 | GPIO34 | TMS   | NC    | SD2   | CMD   |

#### 左侧排针（内列）

| Left inner | 1     | 2     | 3      | 4      | 5      | 6      | 7     | 8     | 9     | 10    |
| :--------: | :---: | :---: | :----: | :----: | :----: | :----: | :---: | :---: | :---: | :---: |
| ESP32      | RST   | VP    | GPIO26 | GPIO18 | GPIO19 | GPIO23 | GPIO5 | 3V3   | TCK   | SD3   |

#### 右侧排针（内列）

| Right inner | 1     | 2     | 3      | 4      | 5      | 6      | 7     | 8     | 9     | 10    |
| :---------: | :---: | :---: | :----: | :----: | :----: | :----: | :---: | :---: | :---: | :---: |
| ESP32       | TXD   | RXD   | GPIO22 | GPIO21 | GPIO17 | GPIO16 | GND   | 5V    | TDO   | SD0   |

#### 右侧排针（外列）

| Right outer | 1     | 2      | 3      | 4      | 5     | 6     | 7     | 8     | 9     | 10    |
| :---------: | :---: | :----: | :----: | :----: | :---: | :---: | :---: | :---: | :---: | :---: |
| ESP32       | GND   | GPIO27 | GPIO25 | GPIO32 | TDI   | GPIO4 | GPIO0 | GPIO2 | SD1   | CLK   |

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单

- 1 × TTGOT7 Mini32 V1.3 开发板
- 2 × 加长母排针
- 4 × 短母排针
- 2 × 排针

![T7 V1.3 Mini32 包装清单](/products/t7-series/t7/index/image/t7-package.jpg)

## 原理图

<!-- 待核对：请补充权威产品信息。 -->

## 数据手册

<!-- 待核对：请补充权威产品信息。 -->

## 软件开发

* [TTGO-T7-Demo GitHub 仓库](https://github.com/LilyGO/TTGO-T7-Demo)

## 常见问题

## 版本迭代

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| V1.3 | | 初始版本 |
| V1.5 | | 新增 PSRAM |
