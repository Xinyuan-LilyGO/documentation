---
title: LILYGO T-Display K230 Kit
show_source: false
tags: K230, AIoT, LoRa, AMOLED, RISC-V
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-k230-kit" />

<SkuBadge sku="K256-03" />
<SkuBadge sku="K277" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-1.jpg', alt: 'T-Display K230 Kit 带壳实物图' },
  { src: '/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-2.jpg', alt: 'T-Display K230 Kit 带壳正反面图' },
  { src: '/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-3.jpg', alt: 'T-Display K230 Kit 外壳尺寸图' }
]" />

## 概述

T-Display K230 Kit 是基于 K230 AI 芯片的 AIoT 终端套件，集成 4.1 英寸 AMOLED 屏幕、2MP 摄像头、麦克风、扬声器、nRF52840 BLE、以太网、HDMI、USB、TF 卡、QWIIC 和 nRF52840 扩展排针。套件外壳提供结构保护和接口开孔，适合 AI 视觉识别、边缘计算、手持演示和外设扩展测试。与 T-Display-CM0 一样，Kit 支持 [T-Display 键盘拓展](../t-display-keyboard-expansion/)。裸 PCB 版本请参阅 [T-Display K230](../t-display-k230/)。


## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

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

- [K230 SDK 快速入门](https://www.youtube.com/watch?v=lxcQWDoruOI)
- [K230 键盘便携使用演示](https://www.youtube.com/watch?v=lmuDfnzagDg)

## 主要特性

- K230 双 64-bit RISC-V CPU，CPU1 1.6GHz + CPU0 800MHz
- 集成 KPU、DPU、GPU、VPU，支持 AI 推理与多媒体处理
- 4.1 英寸 AMOLED 屏幕，分辨率 568 × 1232
- 板载 2MP 1080P 摄像头、麦克风、扬声器和 3.5mm 耳机接口
- 支持 RTL8189FS SDIO Wi-Fi 和板载 nRF52840 BLE；同时支持 RTL8152B 百兆以太网、HDMI、USB、TF 卡和 QWIIC
- 主板尺寸 104 × 51 × 15.5mm，外壳尺寸约 110 × 58 × 30mm

## 产品参数

<img src="/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-features.jpg" alt="T-Display K230 Kit 规格图" width=100%>

<img src="/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-details.jpg" alt="T-Display K230 Kit 接口详情图" width=100%>

| 组件 | 描述 |
| :--: | :--: |
| 主处理器 | K230 双 64-bit RISC-V CPU |
| CPU | CPU1 1.6GHz + CPU0 800MHz |
| AI / 多媒体 | KPU + DPU + GPU + VPU |
| 屏幕 | 4.1 英寸 AMOLED，RGB 568 × 1232 |
| 摄像头 | 2MP 1080P 摄像头 |
| 内存 | 1 GB LPDDR4 |
| 无线 | RTL8189FS SDIO Wi-Fi；板载 nRF52840 BLE |
| LoRa | 可选 SX1262 或 LR2021 模块 |
| 网络 | RTL8152B 百兆以太网接口 |
| 视频输出 | HDMI 1080P 30FPS |
| 音频 | 麦克风、扬声器、3.5mm 耳机接口 |
| 存储 | TF 卡 |
| 扩展 | QWIIC、nRF52840 GPIO 扩展排针、AHT20 温湿度传感器 |
| 供电 | USB 5V / 500mA |
| 主板尺寸 | 104 × 51 × 15.5mm |
| 外壳尺寸 | 约 110 × 58 × 30mm |

## 引脚图

<img src="/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-pinmap.jpg" alt="T-Display K230 Kit 带壳套件引脚图" width=100%>

### 引脚映射

#### LoRa（可选）

| LR2021 / SX1262 | EN     | IRQ    | RST   | CS     | SCK    | MOSI   | MISO   | BUSY   |
| :-------------: | :----: | :----: | :---: | :----: | :----: | :----: | :----: | :----: |
| K230            | GPIO44 | GPIO20 | GPIO5 | GPIO14 | GPIO15 | GPIO16 | GPIO17 | GPIO19 |

#### AMOLED 显示屏

| AMOLED | EN     | RST    |
| :----: | :----: | :----: |
| K230   | GPIO25 | GPIO22 |

#### 触摸

| Touch | RST    | INT    | SCL    | SDA    |
| :---: | :----: | :----: | :----: | :----: |
| K230  | GPIO24 | GPIO23 | GPIO36 | GPIO37 |

#### HDMI

| HDMI  | RST    | INT    | SCL    | SDA    |
| :---: | :----: | :----: | :----: | :----: |
| K230  | GPIO24 | GPIO23 | GPIO36 | GPIO37 |

触摸和 HDMI 共用 I2C 总线（GPIO36、GPIO37）、复位信号（GPIO24）和中断信号（GPIO23）。

#### SD 卡

| SD    | CMD    | CLK    | D0     | D1     | D2     | D3     |
| :---: | :----: | :----: | :----: | :----: | :----: | :----: |
| K230  | GPIO54 | GPIO55 | GPIO56 | GPIO57 | GPIO58 | GPIO59 |

#### 摄像头 Cam0

| Cam0  | SCL    | SDA    |
| :---: | :----: | :----: |
| K230  | GPIO48 | GPIO49 |

#### nRF52840 串口

| nRF52840 | K230 TX → RX | K230 RX ← TX |
| :------: | :----------: | :----------: |
| K230     | GPIO3        | GPIO4        |

K230 的 TX（GPIO3）连接 nRF52840 的 RX，RX（GPIO4）连接 nRF52840 的 TX。

#### 温湿度传感器

| AHT20 | SDA（图左） | SDA（图右） |
| :---: | :---------: | :---------: |
| K230  | GPIO46      | GPIO47      |

引脚图把 GPIO46、GPIO47 都标为 SDA，未标出 SCL 对应的 GPIO。SDA 和 SCL 的实际分配待核对。

#### 音频功放

| MAX98357A | DOUT   | CLK    | WS     |
| :-------: | :----: | :----: | :----: |
| K230      | GPIO35 | GPIO32 | GPIO33 |

#### nRF52840 扩展排针

按背面图从上到下数排针行号。左列和右列分别对应排针的两列触点。

| 排针行号      | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     | 10    | 11    | 12    | 13    | 14    | 15    | 16    | 17    | 18    | 19    | 20    |
| :-----------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 左列 | GND   | P0_09 | P1_06 | P0_24 | P0_22 | P0_20 | P0_03 | P1_12 | P1_07 | P1_03 | P0_19 | P0_23 | P0_16 | P0_31 | P0_02 | P1_13 | P0_27 | P0_07 | P0_26 | GND   |
| nRF52840 右列 | P0_10 | P1_02 | P1_04 | P0_17 | P0_15 | P0_30 | P0_28 | P1_14 | P1_11 | P1_05 | P1_01 | P0_21 | P0_25 | P0_29 | P1_15 | P1_10 | P0_05 | 5V    | 3.3V  | GND   |

## 尺寸图

<img src="/products/t-display-series/t-display-k230-kit/index/image/t-display-k230-kit-3.jpg" alt="T-Display K230 Kit 外壳尺寸图" width=100%>

## 包装清单

![T-Display K230 Kit 官方包装清单](https://cdn.shopify.com/s/files/1/0617/7190/7253/files/LILYGO_2_82a2cf5e-7afd-45a8-ab6f-43ee2ced5285.jpg?v=1787205617)

> 图片来自 LILYGO 官方商店页面，具体配件以所选 SKU 为准。

## 原理图

* [T-Display K230 V1.0 原理图](/products/t-display-series/t-display-k230/index/hardware/T-Display-K230_V1.0_Schematic.pdf)

## 数据手册

* [K230 数据手册（离线版）](/datasheet/K230_Datasheet.pdf)
* [K230 SDK 用户指南（离线版）](/datasheet/K230_SDK_User_Guide.pdf)

## 软件开发

- [T-Display-K230 CanMV/RT-Smart repository](https://github.com/Xinyuan-LilyGO/T-Display-K230_canmv_rt)
- [T-Display-K230 BSP](https://github.com/Xinyuan-LilyGO/T-Display-K230)
- [K230 SDK](https://github.com/kendryte/k230_sdk)
- [K230 CanMV](https://github.com/kendryte/k230_canmv/)

### 依赖库

- [K230 SDK](https://github.com/kendryte/k230_sdk)
- [K230 CanMV](https://github.com/kendryte/k230_canmv/)

## 常见问题

* **Q. T-Display K230 Kit 与裸 PCB 版本有什么区别？**  
  A. Kit 增加了外壳、nRF52840 BLE、扬声器、QWIIC 和 AHT20 温湿度传感器等配置。裸 PCB 版本请参阅 [T-Display K230](../t-display-k230/)。

## 版本迭代

| 版本 | 日期 | 说明 |
| :--: | :--: | :--- |
| — | — | 待核对 |
