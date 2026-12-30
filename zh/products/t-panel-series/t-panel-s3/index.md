---
title: T-Panel S3
show_source: false
tags: ESP32-S3, ESP32-H2, RS485, CAN, Touch Screen
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-panel-s3?variant=43906149318837" />
<SkuBadge sku="H719" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-panel-series/t-panel-s3/index/image/t-panel-s3-1.jpg', alt: 'T-Panel S3 正面' },
  { src: '/products/t-panel-series/t-panel-s3/index/image/t-panel-s3-2.jpg', alt: 'T-Panel S3 背面' },
]" />

## 概述

T-Panel S3 是一款面向智能家居和工业 HMI 场景的紧凑型控制面板，采用双 MCU 架构：ESP32-S3 作为主应用处理器，ESP32-H2 提供 IEEE 802.15.4 / Thread / Zigbee 无线协处理器功能。当前 H719 页面对应 RS485 现场总线版本，板载 4.0 英寸 480×480 IPS RGB 触摸屏、MicroSD 卡槽和 16 位 I2C IO 扩展芯片（XL9535）。CAN FD 版本 H720 请查看独立的 T-Panel S3 CANFD 文档。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-panel-s3" />

### 硬件组装

<!-- 焊接排针、安装天线等。 -->

### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- Arduino 开发环境配置教程链接或说明。 -->

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->

### ESP-IDF

需要 ESP-IDF ≥ v5.5.4。克隆仓库后打开 `project/` 目录下的任意示例：

```bash
git clone https://github.com/Xinyuan-LilyGO/T-Panel.git
cd T-Panel
idf.py set-target esp32s3
idf.py build flash monitor
```

## 相关视频

<!-- 产品宣传视频和使用教程视频。 -->

## 主要特性

- 4.0 英寸 480×480 IPS LCD，SPI 初始化 + RGB 并行数据总线（ST7701S 控制器）
- 双 MCU 架构：ESP32-S3（16 MB Flash，8 MB PSRAM）+ ESP32-H2（4 MB Flash）
- Wi-Fi 2.4 GHz + 蓝牙 5 LE（ESP32-S3）；IEEE 802.15.4 + 蓝牙 5 LE（ESP32-H2）
- CST3240 电容触摸（I2C 接口）
- MicroSD 卡槽（SPI 接口）
- XL9535 16 位 IO 扩展芯片（I2C，地址 0x20）
- RS485（500 kbps）现场总线模块（H719）
- 输入电压范围：7–24 V
- 支持 Arduino、PlatformIO 和 ESP-IDF 开发环境

## 产品参数

| 参数 | 值 |
| --- | --- |
| SOC | ESP32-S3 |
| Flash | 16 MB |
| PSRAM | 8 MB |
| 协处理器 | ESP32-H2-MINI-1（4 MB Flash） |
| 显示屏 | 4.0 英寸 480×480 IPS，ST7701S，SPI+RGB |
| 触摸 | CST3240，I2C |
| 无线 | Wi-Fi 2.4 GHz、BT 5 LE（S3）；IEEE 802.15.4、BT 5 LE（H2） |
| IO 扩展 | XL9535，16 位，I2C |
| 现场总线 | RS485 或 CAN FD（可选模块） |
| 输入电压 | 7–24 V |
| 重量 | <!-- g --> |
| 外包装尺寸 | <!-- mm --> |

## 引脚图

<img src="/products/t-panel-series/t-panel-s3/index/image/t-panel-s3-pinout.jpg" alt="pin diagram" width=100%>

### 引脚映射

#### 显示屏

| ST7701S  | BL     | VSYNC  | HSYNC  | PCLK   | R0     | R1     | R2     | R3     | R4     | G0    | G1    | G2    | G3    | G4     | G5     | B0    | B1    | B2    | B3    | B4    | SPI CS | SPI SCLK | SPI MOSI | RESET |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :---: | :---: | :---: | :---: | :----: | :----: | :---: | :---: | :---: | :---: | :---: | :----: | :------: | :------: | :---: |
| ESP32-S3 | GPIO14 | GPIO40 | GPIO39 | GPIO41 | GPIO12 | GPIO13 | GPIO42 | GPIO46 | GPIO45 | GPIO6 | GPIO7 | GPIO8 | GPIO9 | GPIO10 | GPIO11 | GPIO1 | GPIO2 | GPIO3 | GPIO4 | GPIO5 |        |          |          |       |
| XL9535   |        |        |        |        |        |        |        |        |        |       |       |       |       |        |        |       |       |       |       |       | P17    | P15      | P16      | P05   |

ESP32-S3 驱动 RGB 总线和背光，XL9535 控制显示屏复位和 SPI 初始化。

#### 触摸屏

| CST3240  | SDA    | SCL    | INT    | RESET |
| :------: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO17 | GPIO18 | GPIO21 |       |
| XL9535   |        |        |        | P04   |

V1.2 原理图和驱动将触摸复位接到 XL9535 的 P04。上图标为 P03，V1.2 上该脚接 ESP32-H2 的 GPIO5。

#### SD 卡

| SD       | CS     | SCK    | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO38 | GPIO36 | GPIO35 | GPIO37 |

#### I/O 扩展器

| XL9535   | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO17 | GPIO18 |

XL9535 的 I2C 地址为 0x20，与触摸屏共用总线。

#### RS485 / CAN

| RS485 / CAN | TX     | RX     | RS485 CON |
| :---------: | :----: | :----: | :-------: |
| ESP32-S3    | GPIO16 | GPIO15 |           |
| XL9535      |        |        | P07       |

#### ESP32-H2 协处理器

| ESP32-H2 | TX     | RX     | EN     | BOOT   | GPIO12 | GPIO4 | GPIO5 |
| :------: | :----: | :----: | :----: | :----: | :----: | :---: | :---: |
| ESP32-S3 | GPIO48 | GPIO47 | GPIO34 | GPIO33 |        |       |       |
| XL9535   |        |        |        |        | P01    | P02   | P03   |

## 尺寸图

<img src="/products/t-panel-series/t-panel-s3/index/image/t-panel-s3-3.jpg" alt="尺寸图" width=100%>

## 包装清单


> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

[T-Panel V1.2 原理图 (PDF)](/products/t-panel-series/t-panel-s3/index/hardware/T-Panel_V1.2.pdf)

## 数据手册

- [ST7701S 显示控制器](/datasheet/ST7701S_SPEC_V1.4.pdf)
- [YDP395BT001 显示面板](/datasheet/YDP395BT001-V2.pdf)
- [CST3240 触摸控制器](/datasheet/HYNITRON-CST3240_V1.0.pdf)
- [XL9535 IO 扩展芯片](/datasheet/XL9535.pdf)
- [ESP32-H2-MINI-1](/datasheet/esp32-h2-mini-1_mini-1u_datasheet_en.pdf)

## 软件开发

- [T-Panel GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Panel)

## 常见问题

## 版本迭代

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| V1.2 | | 最新硬件版本 |
| V1.0 | | 初版发布 |
