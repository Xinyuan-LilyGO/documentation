---
title: LILYGO T-Lora-Dual
show_source: false
tags: ESP32, LR1121, ExpressLRS, LoRa
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-lora-dual" />
<SkuBadge sku="H757-03" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-lora-series/t-lora-dual/index/image/t-lora-dual-1.jpg', alt: 'T-Lora-Dual 正面图' },
  { src: '/products/t-lora-series/t-lora-dual/index/image/t-lora-dual-2.jpg', alt: 'T-Lora-Dual 实物图' },
  { src: '/products/t-lora-series/t-lora-dual/index/image/t-lora-dual-pin.jpg', alt: 'T-Lora-Dual 引脚图' }
]" />

## 概述

T-Lora-Dual 是一款基于 **ESP32-PICO-D4** 微控制器的双频无线通信模块，集成了两个 **LR1121** 多频段无线芯片，专为 **ExpressLRS** 飞控协议设计。该模块支持 Sub-GHz/1.9GHz/2.4GHz 多频段通信，适用于遥控器高频头、无人机数据链路、物联网远距离通信等场景。

两个 LR1121 模块共享 SPI 总线，独立 CS 信号实现双频段并发通信；AT2401 射频开关控制天线切换，支持双路发射/接收模式。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-lora-dual" />

### ExpressLRS 编译（PlatformIO）
1. 用 VS Code 打开 `ExpressLRS/src` 目录。
2. 选择设备型号（T-ELRS LR1121 True Diversity）。
3. 点击编译上传（首次编译需下载依赖，可能较慢）。

### T-ELRS 编译

#### PlatformIO
1. 用 VS Code 打开 `T-ELRS` 目录，打开 `platformio.ini`，取消注释要编译的例程。
2. 点击编译上传。

#### Arduino IDE
1. 将 `T-ELRS/lib` 目录下的所有库复制到 Arduino IDE 库目录。
2. 用 Arduino IDE 打开 `examples` 目录下的例程。
3. 选择开发板 **ESP32 PICO-D4**（默认配置），编译上传。

### 烧录指南
1. 烧录前确保 ESP32 进入下载模式（持续按住 BOOT 按钮，再按 RESET 后松开 RESET）。
2. 如遇烧录失败，尝试降低波特率或更换 USB 线缆。
3. 烧录完成后按 RESET 按钮重启设备。

### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台
1. [Platform IO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ExpressLRS](https://www.expresslrs.org/quick-start/getting-started/)


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- ESP32-PICO-D4：双核，240MHz，Wi-Fi + 蓝牙
- 双 LR1121 多频段无线芯片（Sub-GHz + 1.9GHz/2.4GHz）
- 支持 ExpressLRS 协议（遥控器高频头/无人机数据链路）
- AT2401 射频开关，双路天线切换
- 共享 SPI 总线设计，硬件隔离双模块

## 产品参数

<img src="/products/t-lora-series/t-lora-dual/index/image/t-lora-dual-info.jpg" alt="T-Lora-Dual 硬件配置" width=100%>

| 模块 | 型号 | 主要特性 |
| :-- | :-- | :-- |
| 主控 MCU | ESP32-PICO-D4 | 双核 240MHz，Wi-Fi/蓝牙，34个 GPIO |
| 无线模块 | LR1121 ×2 | Sub-GHz + 1.9GHz/2.4GHz，LoRa/FSK 调制 |
| 状态指示 | LED | GPIO5 控制 |
| 射频开关 | AT2401 | 双路天线切换 |

## 引脚图

<img src="/products/t-lora-series/t-lora-dual/index/image/t-lora-dual-pin.jpg" alt="T-Lora-Dual 引脚图" width=100%>

### 引脚映射

两颗 LR1121 共用 SPI 的 MISO、MOSI 和 SCK，各自使用独立的 CS、DIO9、RST 和 BUSY。

#### LoRa 1

| LR1121-1      | MISO   | MOSI   | SCK    | CS     | DIO9   | RST    | BUSY   |
| :-----------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-PICO-D4 | GPIO33 | GPIO32 | GPIO25 | GPIO27 | GPIO37 | GPIO26 | GPIO36 |

#### LoRa 2

| LR1121-2      | MISO   | MOSI   | SCK    | CS     | DIO9   | RST    | BUSY   |
| :-----------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-PICO-D4 | GPIO33 | GPIO32 | GPIO25 | GPIO13 | GPIO34 | GPIO21 | GPIO39 |

#### 射频开关（V1.4）

| AT2401C  | TXEN-1 | RXEN-1 | TXEN-2 | RXEN-2 |
| :------: | :----: | :----: | :----: | :----: |
| LR1121-1 | DIO8   | DIO7   |        |        |
| LR1121-2 |        |        | DIO8   | DIO7   |

V1.4 的两组收发使能信号由各自的 LR1121 驱动。

#### 板载 LED

| LED           | DATA  |
| :-----------: | :---: |
| ESP32-PICO-D4 | GPIO5 |

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单

- 1 × T-LoraDual-LR
- 1 × 排针
- 2 × 天线


![包装清单图片 1](/products/t-lora-series/t-lora-dual/index/image/package-contents-1.jpg)

## 原理图

* [T-LoRa Dual V1.4 原理图](/products/t-lora-series/t-lora-dual/index/hardware/T-LoRa-Dual_V1.4.pdf)

## 数据手册

* [LR1121 数据手册](/datasheet/LR1121_V2_1_data_sheet.pdf)
* [ESP32-PICO-D4 数据手册](/datasheet/esp32-pico-d4_datasheet_en.pdf)

## 软件开发

* [T-Lora-Dual GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series)
* [ExpressLRS 官网](https://www.expresslrs.org/quick-start/getting-started/)

### 依赖库

* [RadioLib](https://github.com/jgromes/RadioLib)
* [ExpressLRS](https://github.com/ExpressLRS/ExpressLRS)

## 常见问题

* **Q. 如何进入下载模式？**<br>
  A. 持续按住 BOOT 按钮，再按 RESET 按钮后松开 RESET，设备即进入下载模式。

* **Q. 两个 LR1121 如何区分使用？**<br>
  A. 两个模块共享 SPI 总线（SCK/MOSI/MISO），通过独立的 CS 引脚（GPIO27 和 GPIO13）分别选择。

* **Q. 如何配置 ExpressLRS？**<br>
  A. 请参考 [ExpressLRS 官方文档](https://www.expresslrs.org/quick-start/getting-started/)，选择 "T-ELRS LR1121 True Diversity" 硬件配置。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-ELRS_V1.0 | 2025-03-15 | 初始版本，支持 ExpressLRS 协议 |
| T-ELRS_V1.1 | 2025-06-20 | 优化 SPI 时序，增加稳定性 |
