---
title: LILYGO T-Circle
show_source: false
tags: T-Circle, LCD, Touch, SPI, I2C
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-circle-s3?variant=44912874062005" />
<SkuBadge sku="H735" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-circle/index/image/t-circle-1.jpg', alt: 'T-Circle 正面图' },
  { src: '/products/other/t-circle/index/image/t-circle-2.jpg', alt: 'T-Circle 实物图' },
  { src: '/products/other/t-circle/index/image/t-circle-zh.jpg', alt: 'T-Circle 引脚图' }
]" />

## 概述

LILYGO T-Circle是一块圆形屏幕驱动板，不带 SoC 或 MCU，不能独立运行程序。它板载 0.75 英寸 GC9D01N TFT LCD 圆形屏幕和 CST816D 电容式触摸芯片，通过 12 针接口连接外部 ESP32 或其他 MCU。外部主控负责提供电源、SPI 显示驱动和 I2C 触摸通信。

T-Circle与 [T-Circle S3](../t-circle-s3/) 是两个独立产品。T-Circle S3 集成 ESP32-S3，可以直接烧录和运行程序；T-Circle 需要另行准备主控板。

> **重要提示**：T-Circle 不含 ESP32、USB 接口、Flash、PSRAM、Wi-Fi 或蓝牙。请勿按照带主控版本的步骤直接给 T-Circle 烧录程序。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。


1. 准备一个 3.3 V 逻辑电平的 ESP32 或其他 MCU 开发板作为外部主控。
2. 断电后，按照下方引脚表将 T-Circle 的 12 针接口连接到外部主控。显示部分使用 SPI，触摸部分使用 I2C。
3. 为 T-Circle 提供 3V3 和 GND，并确认外部主控与屏幕共地。背光由 `BL_EN` 控制。
4. 在外部主控工程中使用 GC9D01N 显示驱动和 CST816D 触摸驱动。可参考 [T-Circle GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Circle)中的测试工程。

T-Circle 本身没有可选的 Arduino 开发板型号或 USB 烧录流程。使用 ESP32 时，请在外部 ESP32 开发板的文档中完成编译、供电和烧录设置。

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

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- 不带 SoC 或 MCU，需要外接 ESP32 或其他 MCU
- 0.75 英寸 GC9D01N TFT LCD 圆屏，160 × 160 分辨率，262K 色彩
- CST816D 电容式触摸，使用 I2C
- 12 针外部连接器，提供电源、SPI 显示和 I2C 触摸信号
- 2 个 M1.6 安装孔

## 产品参数

| 参数 | 值 |
| :--: | :--: |
| SoC / MCU | 无，需外接主控 |
| 屏幕 | 0.75 英寸 GC9D01N TFT LCD |
| 分辨率 | 160 × 160 |
| 色彩 | 262K |
| 触摸 | CST816D 电容式触摸，I2C |
| 显示接口 | 4 线 SPI |
| 连接器 | 12 针 |
| 逻辑电压 | 3V3 |
| 安装孔 | 2 × M1.6 |
| 尺寸 | 27.5 × 10 mm |

## 引脚图
<img src="/products/other/t-circle/index/image/t-circle-zh.jpg" alt="T-Circle 引脚图" width=100%>




### 接口说明



| 针脚 | 信号 | 说明 |
| :--: | :--: | :-- |
| 1 | 3V3 | 3.3 V 电源输入 |
| 2 | GND | 地 |
| 3 | RS | LCD 数据/命令选择（DC） |
| 4 | MOSI | LCD SPI 数据 |
| 5 | SCK | LCD SPI 时钟 |
| 6 | CS | LCD SPI 片选 |
| 7 | BL_EN | LCD 背光使能 |
| 8 | GND | 地 |
| 9 | INT | 触摸中断 |
| 10 | SDA | 触摸 I2C 数据 |
| 11 | SCL | 触摸 I2C 时钟 |
| 12 | RST | 复位信号 |

> 外部 MCU 的 GPIO 编号由所选主控决定。请在外部主控工程中为 SPI、I2C、背光和复位信号分配合适的 GPIO，并确认电平兼容性。

## 尺寸图

<img src="/products/other/t-circle/index/image/t-circle-dimensions.jpg" alt="T-Circle 尺寸图" width=100%>

## 包装清单

![包装清单图片 2](/products/other/t-circle/index/image/package-contents-2.jpg)

## 原理图

- [T-Circle V1.0 原理图](/products/other/t-circle/index/hardware/T-Circle-V1.0.pdf)

## 数据手册

- [GC9D01N 数据手册](/datasheet/GC9D01N.pdf)
- [CST816D 数据手册](/datasheet/CST816D_Datasheet_V1.0.pdf)
- [CST78XX 驱动调试指南 V2.3（含 CST816D）](/datasheet/CST78XX_Driver_Guide_V2.3.pdf)
- [CST816D 展讯 8910E 平台驱动（ZIP）](/products/other/t-circle/index/firmware/CST816D_8910E_Driver.zip)

## 软件开发

- [T-Circle GitHub 仓库](https://github.com/Xinyuan-LILYGO/T-Circle)

仓库中的示例用于外接主控测试。请根据所使用的 ESP32 或 MCU 平台调整 SPI、I2C、背光和复位 GPIO，T-Circle 本身不提供独立固件。

## 常见问题

* **Q. T-Circle 是否内置 ESP32？**
  A. 否。T-Circle 只有屏幕、触摸和连接电路，需要外接 ESP32 或其他 MCU。

* **Q. T-Circle 可以连接哪些主控？**
  A. 可连接具备 3.3 V SPI 和 I2C 的 ESP32 或其他 MCU。具体 GPIO 分配由外部主控决定。

* **Q. T-Circle 和 T-Circle S3 有什么区别？**
  A. T-Circle 是无主控的屏幕驱动板，T-Circle S3 是集成 ESP32-S3 的完整开发板。两者需要分别购买和分别使用。

## 版本迭代

| 版本 | 日期 | 说明 |
| :--: | :--: | :-- |
| T-Circle V1.0 | 2021-03-14 | 初始版本 |
