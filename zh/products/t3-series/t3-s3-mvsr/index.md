---
title: LILYGO T3-S3 MVSR Board
show_source: false
tags: ESP32-S3, LoRa, Audio, Voice, Vibration, RTC
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t3-s3-mvsr" />
<SkuBadge sku="H594-01" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t3-series/t3-s3-mvsr/index/image/t3-s3_mvsrboard01.jpg', alt: 'T3-S3 MVSR Board 正面图' },
  { src: '/products/t3-series/t3-s3-mvsr/index/image/t3-s3_mvsrboard02.jpg', alt: 'T3-S3 MVSR Board 实物图' },
  { src: '/products/t3-series/t3-s3-mvsr/index/image/t3-s3_mvsrboard.jpg', alt: 'T3-S3 MVSR Board 引脚图' }
]" />

## 概述

T3-S3 MVSR 版本是基于 T3-S3 主板设计了带有震动马达、麦克风、扬声器、RTC 功能扩展模块的版本，主要应用于 LoRa 语音收发功能。该扩展版本目前支持 T3S3 的 SX1262 和 SX1280 两个型号主板：SX1262 版本使用 FSK 制式，SX1280 使用 LoRa 制式。此外，该扩展版本还可用于 AI 语音交互功能或 MP3 播放等场景。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t3-s3-mvsr" />

### 示例应用

| 示例 | PlatformIO/Arduino | ESP-IDF | 描述 |
| :------ | :----------------: | :-----: | :---------- |
| [DMIC_ReadData](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/DMIC_ReadData) | ✓ | | 麦克风数据读取 |
| [DMIC_SD](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/DMIC_SD) | ✓ | | 麦克风录音存储 |
| [SD_Music](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/SD_Music) | ✓ | | SD 卡音乐播放 |
| [SX126x_Walkie_Talkie](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/SX126x_Walkie_Talkie) | ✓ | | LoRa 语音对讲 |
| [SX126x_PingPong](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/SX126x_PingPong) | ✓ | | SX126x 收发测试 |
| [SX128x_PingPong_2](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/SX128x_PingPong_2) | ✓ | | SX128x 收发测试 |
| [PCF85063](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/PCF85063) | ✓ | | RTC 功能示例 |
| [Vibration_Motor](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/Vibration_Motor) | ✓ | | 振动马达控制 |
| [Sleep_Wake_Up](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/Sleep_Wake_Up) | ✓ | | 低功耗睡眠唤醒 |
| [Original_Test](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/examples/Original_Test) | ✓ | | 出厂程序 |

### PlatformIO
1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 并安装 "PlatformIO IDE" 扩展，安装后重启。
2. 从 GitHub 下载 [T3-S3-MVSRBoard 项目代码](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard)，在 VS Code 中打开。
3. 在 `platformio.ini` 中取消注释选择所需示例，点击 (✔) 编译，连接设备后点击 (→) 烧录。

### Arduino
1. 安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)。
2. 将项目 `libraries` 目录中的所有库复制到 Arduino 库目录。
3. 在"工具"菜单中选择正确的设置，如下表所示。

| Arduino IDE 设置 | 值 |
| :-----: | :---: |
| Board | **ESP32S3 Dev Module** |
| Upload Speed | 921600 |
| USB Mode | Hardware CDC and JTAG |
| USB CDC On Boot | Enabled |
| USB Firmware MSC On Boot | Disabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240MHz (WiFi) |
| Flash Mode | QIO 80MHz |
| Flash Size | **4MB (32Mb)** |
| Core Debug Level | None |
| Partition Scheme | Default 4MB with spiffs (1.2MB APP/1.5MB SPIFFS) |
| PSRAM | **QSPI PSRAM** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

4. 选择正确的端口，上传程序。

### 开发平台
1. [Platform IO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [VS Code](https://code.visualstudio.com/)
4. [Micropython](https://micropython.org/)


## 相关视频

- [T3-S3 MVSR 硬件连接与软件配置](https://www.youtube.com/watch?v=cMuTLZzbknk)

## 主要特性

- ESP32-S3FH4R2：4 MB Flash，2 MB PSRAM，Wi-Fi + 蓝牙 5.0
- MAX98357A I2S 音频功放 + MP34DT05-A PDM 麦克风（V1.1）
- LoRa：SX1262（868/915MHz，FSK）/ SX1280（2.4GHz，LoRa）可选
- PCF85063ATL 实时时钟（I2C），振动马达触觉反馈
- TF 卡扩展，RESET + BOOT 按键
- 静态电流低至 2.77µA（深度睡眠模式）

## 产品参数

| 组件 | 描述 |
| :--: | :--: |
| MCU | ESP32-S3FH4R2 Dual-core LX7 |
| Flash | 4MB |
| PSRAM | 2MB |
| 音频输入 | MP34DT05-A PDM 麦克风（V1.1）/ MSM261S4030H0R（V1.0） |
| 音频输出 | MAX98357A I2S 扬声器 |
| LoRa | SX1262 (868/915MHz) / SX1280 (2.4GHz) |
| RTC | PCF85063ATL 实时时钟 (I2C) |
| 振动 | 触觉振动马达 |
| 存储 | TF 卡扩展 |
| 无线 | 2.4GHz Wi-Fi + Bluetooth 5.0 |
| USB | 1 × USB Type-C |
| IO 接口 | 2.54mm 2×20 扩展 IO |
| 按键 | RESET + BOOT |
| 安装孔 | 2 × 2mm 定位孔 |
| 尺寸 | 66 × 27 × 15mm |

## 引脚图

<img src="/products/t3-series/t3-s3-mvsr/index/image/t3-s3_mvsrboard.jpg" alt="T3-S3 MVSR Board 引脚图" width=100%>

### 引脚映射

#### 扬声器

| MAX98357A | BCLK   | LRCLK  | DATA   | SD_MODE |
| :-------: | :----: | :----: | :----: | :-----: |
| ESP32-S3  | GPIO40 | GPIO41 | GPIO39 | GPIO38  |

#### 麦克风（V1.0，I2S）

| MSM261S4030H0R | BCLK   | WS     | DATA   | EN     |
| :------------: | :----: | :----: | :----: | :----: |
| ESP32-S3       | GPIO47 | GPIO15 | GPIO48 | GPIO35 |

#### 麦克风（V1.1，PDM）

| MP34DT05-A | LRCLK  | DATA   | EN     |
| :--------: | :----: | :----: | :----: |
| ESP32-S3   | GPIO15 | GPIO48 | GPIO35 |

#### 振动马达

| Motor    | DATA   |
| :------: | :----: |
| ESP32-S3 | GPIO46 |

#### RTC

| PCF85063ATL | SDA    | SCL    | INT    |
| :---------: | :----: | :----: | :----: |
| ESP32-S3    | GPIO42 | GPIO45 | GPIO16 |

#### LoRa（SX126x）

| SX1262   | CS    | RST   | SCLK  | MOSI  | MISO  | DIO1   | BUSY   |
| :------: | :---: | :---: | :---: | :---: | :---: | :----: | :----: |
| ESP32-S3 | GPIO7 | GPIO8 | GPIO5 | GPIO6 | GPIO3 | GPIO33 | GPIO34 |

#### LoRa（SX127x）

| SX127x   | CS    | RST   | SCLK  | MOSI  | MISO  | DIO0  | DIO1   | DIO2   | DIO3   | DIO4   | DIO5   |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO7 | GPIO8 | GPIO5 | GPIO6 | GPIO3 | GPIO9 | GPIO33 | GPIO34 | GPIO21 | GPIO10 | GPIO36 |

#### LoRa（SX128x）

| SX1280   | CS    | RST   | SCLK  | MOSI  | MISO  | DIO1  | BUSY   | TX     | RX     |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :----: | :----: | :----: |
| ESP32-S3 | GPIO7 | GPIO8 | GPIO5 | GPIO6 | GPIO3 | GPIO9 | GPIO36 | GPIO10 | GPIO21 |

按所装射频模块选择对应表格。TX 和 RX 用于带功放的 SX1280 版本。

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单

- 1 × T3-S3 V1.2
- 1 × 天线
- 1 × 数据线


![包装清单图片 1](/products/t3-series/t3-s3-mvsr/index/image/package-contents-1.jpg)

## 原理图

* [T3-S3-MVSRBoard V1.0 原理图](/products/t3-series/t3-s3-mvsr/index/hardware/T3-S3-MVSRBoard_V1.0.pdf)

## 数据手册

* [MAX98357A Datasheet](/datasheet/MAX98357AETE+T.pdf)
* [MP34DT05-A Datasheet](/datasheet/mp34dt05-a.pdf)
* [PCF85063ATL Datasheet](/datasheet/PCF85063ATL-1,118.pdf)
* [MSM261S4030H0R Datasheet](/datasheet/MEMSensing-MSM261S4030H0R.pdf)
* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## 软件开发

* [T3-S3-MVSRBoard GitHub 仓库](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard)

### 依赖库

* [Arduino_DriveBus](https://github.com/Llgok/Arduino_DriveBus)
* [RadioLib](https://github.com/jgromes/RadioLib)
* [ESP8266Audio](https://github.com/earlephilhower/ESP8266Audio)

## 常见问题

* **Q. 如何调节外接天线电阻？**<br>
  A. 参考下图箭头指向处可更换电阻实现调整外接天线的电阻：
  <img src="/products/t3-series/t3-s3-mvsr/index/image/t3-s3_mvsrboard04.jpg" alt="天线电阻调节" width=100%>

* **Q. SX1262 和 SX1280 版本有什么区别？**<br>
  A. SX1262 支持 868/915MHz 频段，使用 FSK 调制；SX1280 支持 2.4GHz 频段，使用 LoRa 调制。

* **Q. V1.0 和 V1.1 的麦克风有何不同？**<br>
  A. V1.0 使用 MSM261S4030H0R（I2S 接口），V1.1 更换为 MP34DT05-A（PDM 接口），音频性能更优。

* **Q. 支持哪些音频格式？**<br>
  A. 支持 WAV、MP3 等常见音频格式，可通过软件解码库扩展支持。

* **Q. LoRa 语音通信距离是多少？**<br>
  A. 在理想条件下，语音通信距离可达数公里，具体取决于环境因素和天线配置。


## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T3-S3-MVSRBoard_V1.0 | 2024-11-06 | 初始版本 |
| T3-S3-MVSRBoard_V1.1 | 2025-03-18 | 更换麦克风型号（MSM261→MP34DT05-A） |


## 功耗测试

深度睡眠模式静态电流：**2.77µA**（[详细测试日志](https://github.com/Xinyuan-LilyGO/T3-S3-MVSRBoard/blob/main/relevant_test/PowerConsumptionTestLog_%5BT3-S3-MVSRBoard_V1.0%5D_20241104.pdf)）
