---
title: T5 V2.4
show_source: false
tags: ESP32, E-Paper, 2.13inch, T5 V2.4, DEPG0213BN, GDEM0213B74, CH9102, Wi-Fi, Bluetooth, Ultra-Low-Power, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t5-v2-4?variant=42366871666869" />
<SkuBadge sku="Q299-A" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t5-series/t5-epaper-2.13inch/index/image/t5-epaper-2.13inch-1.jpg', alt: 'T5 V2.4 正反面' },
  { src: '/products/t5-series/t5-epaper-2.13inch/index/image/t5-epaper-2.13inch-2.jpg', alt: 'T5 V2.4 斜视图' },
]" />

## 概述

LILYGO T5 V2.4 是一款小巧的超低功耗开发板，搭载 **ESP32** 双核处理器与 **2.13 英寸 SPI 电子墨水屏**（122 × 250 像素）。产品支持 DEPG0213BN（2 级灰度）和 GDEM0213B74（4 级灰度）两种屏幕版本。电子墨水屏仅在刷新时消耗电能，断电后可保持画面，适合电池供电的电子名牌、电子价签、物联网传感器和家居自动化显示。板载 Wi-Fi、蓝牙 4.2/BLE、CH9102 USB-UART 编程接口以及 TF 卡槽。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher />

### 示例应用

| 示例 | PlatformIO/Arduino | ESP-IDF | 说明 |
| :--: | :----------------: | :-----: | :--: |
| [LilyGo-T5-Epaper-Series](https://github.com/Xinyuan-LilyGO/LilyGo-T5-Epaper-Series) | ✓ | | 电子墨水屏显示演示、局部刷新、GxEPD2 示例 |

### PlatformIO

1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 和 [Python](https://www.python.org/)
2. 在 VS Code 中搜索并安装 **PlatformIO IDE** 扩展
3. 打开 `LilyGo-T5-Epaper-Series` 项目文件夹
4. 打开 `platformio.ini` 并选择示例
5. 点击 **✓** 编译，连接 USB 后点击 **→** 上传

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software)
2. 安装 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. 在 **工具** → **开发板** 中配置：

| Arduino IDE 设置 | 值 |
| :--------------: | :-: |
| 开发板 | **ESP32 Dev Module** |
| 端口 | 你的端口 |
| Flash Size | **4MB (32Mb)** |
| Partition Scheme | **Default 4MB with spiffs** |
| PSRAM | **Disabled** |
| Upload Speed | 921600 |

4. 点击 **上传**

### 开发平台

1. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## 相关视频

<!-- 产品宣传视频和使用教程视频。 -->

## 主要特性

- ESP32 双核 Xtensa LX6 @ 240 MHz，支持 Wi-Fi + 蓝牙
- 2.13 英寸电子墨水屏，122 × 250 像素
- 支持 DEPG0213BN（2 级灰度）和 GDEM0213B74（4 级灰度）
- 断电后可无限期保持画面（双稳态 / 零待机功耗）
- 支持局部刷新，全局刷新时间约 2 秒
- 超低功耗深度睡眠模式
- CH9102 USB-UART 编程接口
- TF 卡槽提供本地存储
- GPIO12 控制显示屏电源
- 工作电压 3.3 V
- 工作温度：0 °C 至 50 °C

## 产品参数

<img src="/products/t5-series/t5-epaper-2.13inch/index/image/t5-v2.4-specifications.jpg" alt="T5 V2.4 规格图" width=100%>

| 参数 | 值 |
| --- | --- |
| SOC | ESP32（Xtensa 双核 LX6，240 MHz） |
| Flash | 4 MB |
| PSRAM | — |
| 无线 | Wi-Fi 802.11 b/g/n，蓝牙 4.2 |
| 显示屏 | 2.13 英寸电子墨水屏，122 × 250；DEPG0213BN（2 级灰度）或 GDEM0213B74（4 级灰度） |
| 显示接口 | SPI |
| 存储 | TF 卡槽 |
| USB | CH9102 USB-UART |
| 刷新 | 支持局部刷新，全局刷新约 2 秒 |
| 功耗 | 约 300 µA |
| 显示屏电源控制 | GPIO12 |
| 工作电压 | 3.3 V |
| 工作温度 | 0 °C 至 50 °C |

## 引脚图

<img src="/products/t5-series/t5-epaper-2.13inch/index/image/t5-v2.4-pinmap.jpg" alt="T5 V2.4 引脚图" width=100%>

### 引脚映射

#### 电子墨水屏

| EPD   | MOSI   | DC     | CLK    | CS    | RST    | BUSY  | Power EN |
| :---: | :----: | :----: | :----: | :---: | :----: | :---: | :------: |
| ESP32 | GPIO23 | GPIO17 | GPIO18 | GPIO5 | GPIO16 | GPIO4 | GPIO12   |

上图将 GPIO17 标为 MISO，官方示例将其用作 DC，显示屏未连接 MISO。仅 V2.4 使用 GPIO12 控制显示屏电源。

#### TF 卡

| TF    | MOSI   | SCLK   | CS     | MISO  |
| :---: | :----: | :----: | :----: | :---: |
| ESP32 | GPIO15 | GPIO14 | GPIO13 | GPIO2 |

#### I2C

| I2C   | SDA    | SCL    |
| :---: | :----: | :----: |
| ESP32 | GPIO21 | GPIO22 |

#### UART

| UART  | TXD   | RXD   |
| :---: | :---: | :---: |
| ESP32 | GPIO1 | GPIO3 |

#### 排针复用功能

| Header | Available | TOUCH9 / ADC04 | TOUCH8 / ADC05 | DAC1   | DAC2   | TOUCH7 / ADC17 | TOUCH1 / ADC11 |
| :----: | :-------: | :------------: | :------------: | :----: | :----: | :------------: | :------------: |
| ESP32  | GPIO19    | GPIO32         | GPIO33         | GPIO25 | GPIO26 | GPIO27         | GPIO0          |

GPIO0 同时用作 BOOT 按键。

## 尺寸图

<img src="/products/t5-series/t5-epaper-2.13inch/index/image/t5-epaper-2.13inch-3.jpg" alt="T5 V2.4 尺寸图" width=100%>

## 包装清单


> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

- [T5 V2.4 原理图](/products/t5-series/t5-epaper-2.13inch/index/hardware/T5_V2.4.pdf)

## 数据手册

<!-- SOC 和外设传感器数据手册链接。 -->

## 软件开发

- [LilyGo-T5-Epaper-Series GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGo-T5-Epaper-Series)

### 依赖库

- [GxEPD2](https://github.com/ZinggJM/GxEPD2)

## 常见问题

## 版本迭代

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| V2.4 | | 更新产品图片、屏幕版本与 USB-UART 芯片 |
| V2.3.1 | | 更新 PCB 布局 |
| V2.3 | | 初版发布 |
