---
title: LILYGO T-Display S3 Pro LR1121
show_source: false
tags: ESP32-S3, AMOLED, LoRa, LR1121
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/" />
<SkuBadge sku="K252-01" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-s3-pro-lr1121/index/image/t-display-s3-pro-lr1121-1.jpg', alt: 'T-Display S3 Pro LR1121 正面图' },
  { src: '/products/t-display-series/t-display-s3-pro-lr1121/index/image/t-display-s3-pro-lr1121-2.jpg', alt: 'T-Display S3 Pro LR1121 实物图' },
  { src: '/products/t-display-series/t-display-s3-pro-lr1121/index/image/t-display-s3-pro-lr1121-3.jpg', alt: 'T-Display S3 Pro LR1121 引脚图' }
]" />

## 概述

T-Display S3 Pro LR1121 是一款基于 ESP32-S3 微控制器的高集成度开发板，搭载 16MB Flash 和 8MB PSRAM，支持复杂应用运行。配备 1.91 英寸 AMOLED 显示屏，触摸功能可选，内置 PMU 和 RTC，结合 VBUS 电源管理优化低功耗设计。提供 STEMMA QT/QWIIC 双接口、SD 卡存储，以及丰富的 GPIO、ADC 通道和 UART 接口。板载 LR1121 LoRa 模块，支持多频段通信，适用于智能穿戴、物联网终端等需要显示交互与多传感器集成的场景。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-display-s3-pro-lr1121" />

### 示例应用

| 示例 | PlatformIO/Arduino | ESP-IDF | 描述 |
| :------ | :----------------: | :-----: | :---------- |
| [Factory](https://github.com/Xinyuan-LilyGO/LilyGo-AMOLED-Series/blob/master/examples/Factory/Factory.ino) | ✓ | | 出厂示例 |

### PlatformIO

1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 并安装 "PlatformIO IDE" 扩展，安装后重启。
2. 从 GitHub 下载 [LilyGo-AMOLED-Series 项目代码](https://github.com/Xinyuan-LilyGO/LilyGo-AMOLED-Series)，在 VS Code 中打开。
3. 在 `platformio.ini` 中取消注释选择所需示例，点击 (✔) 编译，连接设备后点击 (→) 烧录。

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)。
2. 将 `libraries` 目录中的所有文件夹复制到 Arduino 库目录（`~/Documents/Arduino/libraries`）。
3. 在"工具"菜单中选择正确的设置，如下表所示。

| Arduino IDE 设置 | 值 |
| :-----: | :---: |
| Board | ESP32S3 Dev Module |
| Upload Speed | 921600 |
| USB Mode | Hardware CDC and JTAG |
| USB CDC On Boot | Enabled |
| USB Firmware MSC On Boot | Disabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240MHz (WiFi) |
| Flash Mode | QIO 80MHz |
| Flash Size | **16MB (128Mb)** |
| Core Debug Level | None |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

4. 选择正确的端口，上传程序。

### 开发平台

1. [Platform IO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [Micropython](https://micropython.org/)


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- ESP32-S3R8：16MB Flash，8MB OPI PSRAM，Wi-Fi + 蓝牙 5.0
- 1.91 英寸 RM67162 IPS AMOLED，可选电容触摸
- LR1121 LoRa（多频段）
- PCF85063ATL/1 RTC，AXPM65611 + BQ25896 电源管理
- STEMMA QT/QWIIC 接口，TF 卡，丰富 GPIO

## 产品参数

| 组件 | 描述 |
| :--: | :--: |
| MCU | ESP32-S3R8 Dual-core LX7 |
| Flash | 16MB |
| PSRAM | 8MB (Octal SPI) |
| 屏幕 | 1.91 英寸 RM67162 IPS AMOLED |
| 触摸 | 可选电容触摸 |
| LoRa | LR1121 (多频段) |
| 存储 | TF 卡 |
| RTC | PCF85063ATL/1 |
| 电源管理 | AXPM65611 + BQ25896 |
| 无线 | 2.4GHz Wi-Fi + Bluetooth 5 (LE) |
| USB | 1 × USB OTG (Type-C) |
| IO 接口 | 图示排针引出 3V3、GPIO1、GPIO2、GPIO46、GPIO45、GPIO42、BAT、VBUS、GND |
| 扩展接口 | FPC 天线 + TF 卡 + STEMMA QT/QWIIC + JST-GH 1.25mm |
| 按键 | RESET、BOOT、GPIO12、GPIO16 |
| 安装孔 | 4 × 2mm 定位孔 |
| 尺寸 | 60 × 32 × 12mm |

## 引脚图

<img src="/products/t-display-series/t-display-s3-pro-lr1121/index/image/t-display-s3-pro-lr1121-3.jpg" alt="T-Display S3 Pro LR1121 引脚图" width=100%>

### 引脚映射

以下引脚适用于图中的 LR1121 Shield。

#### LoRa

| LR1121   | BUSY   | INT    | SCLK   | MOSI   | MISO  | CS / NSS | RST    |
| :------: | :----: | :----: | :----: | :----: | :---: | :------: | :----: |
| ESP32-S3 | GPIO46 | GPIO40 | GPIO18 | GPIO17 | GPIO8 | GPIO7    | GPIO10 |

#### 音频功放

| MAX98357A | BCLK  | LRCLK  | DATA   | SD_MODE |
| :-------: | :---: | :----: | :----: | :-----: |
| ESP32-S3  | GPIO4 | GPIO15 | GPIO11 | GPIO41  |

#### 麦克风

| Microphone | LRCLK | DATA  | EN    |
| :--------: | :---: | :---: | :---: |
| ESP32-S3   | GPIO1 | GPIO2 | GPIO3 |

#### 实时时钟

| PCF85063ATL | SDA   | SCL   | INT    |
| :---------: | :---: | :---: | :----: |
| ESP32-S3    | GPIO5 | GPIO6 | GPIO21 |

#### 电源使能

| RT9080   | EN     |
| :------: | :----: |
| ESP32-S3 | GPIO42 |

#### 振动马达

| Motor    | DATA   |
| :------: | :----: |
| ESP32-S3 | GPIO45 |

#### 按键

| Button   | 右上   | 右下   |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO12 | GPIO16 |

图中左侧按键为 RESET 和 BOOT。排针从图示左至右依次为：**3V3、GPIO1、GPIO2、GPIO46、GPIO45、GPIO42、BAT、VBUS、GND**。两个 QWIIC 接口位于 USB-C 接口两侧。

排针上的 GPIO1、GPIO2、GPIO46、GPIO45、GPIO42 分别与麦克风、LR1121 BUSY、振动马达或电源使能共用，连接外设前请确认不会与板载功能冲突。GPIO46 仅支持输入。

**天线旋转方向：** 天线只能朝屏幕方向旋转，最大 180°，请勿向背面反向旋转。

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单


> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

* [T-Display S3 AMOLED Plus 原理图](/products/t-display-series/t-display-s3-amoled-plus/index/hardware/T-Display-S3-AMOLED-Plus.pdf)

## 数据手册

* [ESP32-S3 数据手册](/datasheet/esp32-s3_datasheet_en.pdf)
* [LR1121 数据手册](/datasheet/LR1121_V2_1_data_sheet.pdf)

## 软件开发

* [LilyGo-AMOLED-Series GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGo-AMOLED-Series)

### 依赖库

* [lvgl 8.3.9](https://github.com/lvgl/lvgl)
* [AceButton](https://github.com/bxparks/AceButton)
* [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)
* [SensorLib](https://github.com/lewisxhe/SensorsLib)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
* [Adafruit_NeoPixel](https://github.com/adafruit/Adafruit_NeoPixel)
* [OneWire](https://github.com/PaulStoffregen/OneWire)
* [SparkFun MAX3010x](https://github.com/sparkfun/SparkFun_MAX3010x_Sensor_Library)

## 常见问题

* **Q. 看了教程还是不会搭建编程环境怎么办？**<br>
  A. 参考 [LilyGo-Document](https://github.com/Xinyuan-LilyGO/LilyGo-Document) 文档说明来搭建。

* **Q. 为什么板子一直烧录失败？**<br>
  A. 请按住 "BOOT" 按键，再按 "RST" 按键，然后点击烧录进入下载模式。

* **Q. LR1121 LoRa 模块支持哪些频段？**<br>
  A. LR1121 模块支持 1276MHz、868MHz 和 915MHz 等多个频段，请根据所在地区的法规选择合适频段。

* **Q. 如何连接外部传感器？**<br>
  A. 可通过板载 STEMMA QT/QWIIC 接口连接兼容传感器；使用排针时请按上方引脚表接线，并注意与板载外设共用的 GPIO。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-Display-S3-Pro-LR1121_V1.0 | 2024-01-01 | 初始版本 |
