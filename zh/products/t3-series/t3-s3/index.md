---
title: LILYGO T3S3
show_source: false
tags: LoRa, ESP32-S3, OLED, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t3s3-v1-0?_pos=1&_psq=T3&_ss=e&_v=1.0" />
<SkuBadge sku="H594" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t3-series/t3-s3/index/image/t3s3-1.jpg', alt: 'T3S3 正面图' },
  { src: '/products/t3-series/t3-s3/index/image/t3s3-2.jpg', alt: 'T3S3 实物图' },
  { src: '/products/t3-series/t3-s3/index/image/t3s3-pin.jpg', alt: 'T3S3 引脚图' }
]" />

## 概述

T3S3 (LILYGO T3-S3 V1.2) 是一款集成 ESP32-S3 主控与多频段 LoRa 通信能力的紧凑型开发板。该开发板可选配 SX1262/1276（433/868/915MHz）或 SX1280（2.4GHz）LoRa 模块，支持远距离低功耗通信。板载 0.96 英寸 128×64 OLED 显示屏（SSD1306）及 MicroSD（TF）卡槽，提供数据可视化与存储功能。

通过 Type-C USB 实现供电与程序烧录，并扩展了丰富的接口资源，包括 ADC、UART、PSP 总线等。同时保留 BOOT/RST 按键与标注清晰的 GPIO 引脚，适用于物联网传感网络、环境监测等低功耗场景开发。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t3s3-v1-0" />

### 示例应用

| 示例 | PlatformIO/Arduino | ESP-IDF | 描述 |
| :------ | :----------------: | :-----: | :---------- |
| [LoRaSender](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | LoRa 发送（SX1276/SX1278） |
| [LoRaReceiver](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | LoRa 接收（SX1276/SX1278） |
| [RadioLib Examples](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | 支持 SX1262/SX1280 |
| [OLED Display](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | OLED 显示示例 |
| [T3S3Factory](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series) | ✓ | | 出厂测试 |

### PlatformIO
1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 并安装 "PlatformIO IDE" 扩展。
2. 从 GitHub 下载 [LilyGo-LoRa-Series 项目代码](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series)。
3. 在 VS Code 中打开项目文件夹，在 `platformio.ini` 中取消注释选择所需示例环境。
4. 点击 (✔) 编译，连接设备后点击 (→) 烧录。

### Arduino
1. 安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)。
2. 将 `lib` 目录中的所有文件夹复制到 Arduino 库目录（`~/Documents/Arduino/libraries`）。
3. 在"工具"菜单中选择正确的设置，如下表所示。

| Arduino IDE 设置 | 值 |
| :-----: | :---: |
| Board | **LilyGo T3-S3** |
| Upload Speed | 921600 |
| USB Mode | **CDC and JTAG** |
| USB CDC On Boot | Enabled |
| USB Firmware MSC On Boot | Disabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240MHz (WiFi) |
| Core Debug Level | None |
| Partition Scheme | **Default 4MB with spiffs (1.2MB APP/1.5MB SPIFFS)** |
| PSRAM | **QSPI PSRAM** |
| Board Revision | **根据实际型号选择** |
| Upload Mode | **UART0/Hardware CDC** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

4. 选择正确的端口，上传程序。

### 开发平台
1. [Platform IO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [VS Code](https://code.visualstudio.com/)
4. [Micropython](https://micropython.org/)


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- ESP32-S3FH4R2：4 MB Flash，2 MB PSRAM，Wi-Fi + 蓝牙 5.0
- LoRa：SX1262/SX1276（433/868/915MHz）或 SX1280（2.4GHz）可选
- 0.96 英寸 SSD1306 OLED（128×64，I2C）
- MicroSD（TF）卡槽（SPI），2 × QWIIC 接口
- 电池接口，板载 LED，BOOT/RST 按键

## 产品参数

<img src="/products/t3-series/t3-s3/index/image/t3s3-info.jpg" alt="T3S3 概述图" width=100%>

| 组件 | 描述 |
| :--: | :--: |
| MCU | ESP32-S3FH4R2 |
| Flash | 4MB |
| PSRAM | 2MB |
| 屏幕 | 0.96 英寸 SSD1306 OLED (128×64) |
| LoRa | SX1262/SX1276 (433/868/915MHz) / SX1280 (2.4GHz) |
| 存储 | TF 卡 |
| 无线 | 2.4 GHz Wi-Fi + Bluetooth 5.0 |
| USB | 1 × TYPE-C (USB + OTG) |
| 扩展接口 | LoRa 天线 + 电池接口 + 2 × QWIIC |
| IO 接口 | 2.54mm 2×13 扩展 IO |
| 按键 | RESET + BOOT |
| 固定孔 | 2 × 2mm 定位孔 |
| 尺寸 | 66 × 36 × 14mm |

## 引脚图

<img src="/products/t3-series/t3-s3/index/image/t3s3-pin.jpg" alt="T3-S3 引脚图" width=100%>

### 引脚映射

#### OLED 显示屏

| SSD1306  | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO18 | GPIO17 |

#### TF 卡

| TF       | CS     | MOSI   | MISO  | SCK    |
| :------: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO13 | GPIO11 | GPIO2 | GPIO14 |

#### QWIIC（UART）

| QWIIC    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

两个 QWIIC 接口均提供 3V3 和 GND。要在另一个接口上使用 **GPIO10 和 GPIO21**，请先按上图移除对应的两个电阻。SX1276 和 SX1278 版本的这两根线分别连接 DIO4 和 DIO3。

#### LoRa（SX1262）

| SX1262   | SCK   | MISO  | MOSI  | RST   | DIO1   | BUSY   | CS    |
| :------: | :---: | :---: | :---: | :---: | :----: | :----: | :---: |
| ESP32-S3 | GPIO5 | GPIO3 | GPIO6 | GPIO8 | GPIO33 | GPIO34 | GPIO7 |

#### LoRa（SX1276 / SX1278）

| SX1276 / SX1278 | SCK   | MISO  | MOSI  | RST   | DIO0  | DIO1   | DIO2   | DIO3   | DIO4   | DIO5   | CS    |
| :-------------: | :---: | :---: | :---: | :---: | :---: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3        | GPIO5 | GPIO3 | GPIO6 | GPIO8 | GPIO9 | GPIO33 | GPIO34 | GPIO21 | GPIO10 | GPIO36 | GPIO7 |

#### LoRa（SX1280）

| SX1280   | SCK   | MISO  | MOSI  | RST   | DIO1  | BUSY   | CS    |
| :------: | :---: | :---: | :---: | :---: | :---: | :----: | :---: |
| ESP32-S3 | GPIO5 | GPIO3 | GPIO6 | GPIO8 | GPIO9 | GPIO36 | GPIO7 |

#### 按键

| Button   | BOOT  |
| :------: | :---: |
| ESP32-S3 | GPIO0 |

#### 电池检测

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO1 |

#### 板载 LED

| LED      | LED    |
| :------: | :----: |
| ESP32-S3 | GPIO37 |

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单

- 1 × T3-S3
- 2 × 排针
- 1 × 天线


![包装清单图片 1](/products/t3-series/t3-s3/index/image/package-contents-1.jpg)

## 原理图

* [T3S3 V1.3 原理图](/products/t3-series/t3-s3-v1.3/index/hardware/T3_S3_V1.3.pdf)

## 数据手册

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)
* [SSD1306 Datasheet](/datasheet/SSD1306.pdf)

## 软件开发

* [LilyGo-LoRa-Series GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series)

### 依赖库

* [RadioLib](https://github.com/jgromes/RadioLib)
* [U8g2](https://github.com/olikraus/u8g2)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)

## 常见问题

* **Q. 如何选择 LoRa 模块版本？**<br>
  A. SX1262/SX1276 适用于 Sub-1GHz 频段，通信距离更远；SX1280 适用于 2.4GHz 频段，数据速率更高。

* **Q. OLED 屏幕不显示？**<br>
  A. 检查屏幕排线连接，确认 I2C 地址配置正确（SSD1306 通常为 0x3C）。

* **Q. SD 卡无法识别？**<br>
  A. 确保 SD 卡格式正确（FAT32），检查卡片是否插好，尝试不同的 SD 卡。

* **Q. 程序烧录失败？**<br>
  A. 按住 BOOT 按键再点击 RESET 进入下载模式，确保驱动安装正确。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T3S3_V1.2 | — | 初始版本 |
| T3S3_V1.3 | — | 硬件优化更新 |
