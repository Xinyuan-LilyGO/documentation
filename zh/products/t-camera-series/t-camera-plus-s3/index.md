---
title: LILYGO T-Camera Plus S3
show_source: false
tags: ESP32-S3, Camera, TFT, Audio, Vision
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-camera-plus-s3" />
<SkuBadge sku="H703" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-camera-series/t-camera-plus-s3/index/image/t-cameraplus-s3-1.jpg', alt: 'T-Camera Plus S3 正面图' },
  { src: '/products/t-camera-series/t-camera-plus-s3/index/image/t-cameraplus-s3-2.jpg', alt: 'T-Camera Plus S3 实物图' },
  { src: '/products/t-camera-series/t-camera-plus-s3/index/image/t-cameraplus-s3-pin-zh.jpg', alt: 'T-Camera Plus S3 引脚图' }
]" />

## 概述

T-CameraPlus-S3是一款基于ESP32-S3主控芯片的多功能智能硬件开发板，集成高性能摄像头模块（支持OV2640/OV5640可选）、LCD显示屏（含触摸功能）和MAX98357A音频芯片，具备16MB Flash与8MB PSRAM，可高效处理图像、视频及音频数据。支持双模音频输入输出（麦克风与数字音频接口），配备TF卡扩展存储、QWIIC接口（兼容I²C设备扩展）以及电池管理模块。硬件设计兼容多种传感器与外围设备，通过SPI、I²C等协议实现摄像头、显示屏、音频模块的协同工作，满足开发者在AIoT、边缘计算等领域的灵活开发需求。出厂自带基于LVGL的UI系统，支持文件管理、音乐播放、录音、摄像头投影等功能。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-camera-plus-s3" />

### 示例应用

| 示例 | PlatformIO/Arduino | ESP-IDF | 描述 |
| :------ | :----------------: | :-----: | :---------- |
| [Wifi_Scan](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3) | ✓ | | Wi-Fi 扫描 |
| [Lvgl_UI](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3) | ✓ | | 出厂固件 |
| [Wifi_Music](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3) | ✓ | | Wi-Fi 音乐播放 |
| [SD_Music](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3) | ✓ | | SD 卡音乐播放 |
| [Camera_WebServer](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3) | ✓ | | 摄像头 Web 服务器 |
| [Camera_Screen](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3) | ✓ | | 摄像头屏幕显示 |
| [DMIC_ReadData](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3) | ✓ | | 数字麦克风读取 |
| [TFT](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3) | ✓ | | TFT 显示测试 |
| [iic_scan](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3) | | ✓ | I²C 扫描 |
| [afe](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3) | | ✓ | 音频前端 |

### PlatformIO
1. 安装 [Visual Studio Code](https://code.visualstudio.com/Download)。
2. 在扩展中搜索并安装 "PlatformIO IDE"。
3. 从 GitHub 下载 [T-CameraPlus-S3 项目代码](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3)。
4. 在 VS Code 中打开项目文件夹，编辑 `platformio.ini` 文件选择所需环境。
5. 连接设备，编译并烧录程序。

### Arduino
1. 安装 [Arduino IDE](https://www.arduino.cc/en/software)。
2. 打开右上角"工具"菜单栏，选择"开发板"->"开发板管理器"，搜索"esp32"，安装 Espressif Systems 的开发板支持包。
3. 将项目目录下的 `libraries` 文件夹中的所有库文件复制到 Arduino IDE 的 `libraries` 目录。
4. 在"工具"菜单中选择正确的设置，如下表所示。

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
| Flash Size | 16MB (128Mb) |
| Core Debug Level | None |
| Partition Scheme | 16M Flash (3MB APP/9.9MB FATFS) |
| PSRAM | QSPI PSRAM |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

5. 选择正确的端口，编译并烧录。

### 开发平台
1. [Platform IO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [VS Code](https://code.visualstudio.com/)
4. [Micropython](https://micropython.org/)


## 相关视频

- [T-Camera Plus S3 开发板展示](https://www.youtube.com/watch?v=kRAh_cy3LJs)

## 主要特性

- ESP32-S3R8：16 MB Flash，8 MB PSRAM，Wi-Fi + 蓝牙 5.0
- 1.3 英寸 ST7789V TFT LCD（240×240），CST816S 电容触摸
- OV2640/OV5640 摄像头模块（可选），AP1511B 红外滤镜驱动
- MAX98357A 音频放大器 + MP34DT05-A PDM 数字麦克风（V1.2）
- SY6970 电源管理芯片，TF 卡扩展存储
- 2 × STEMMA QT/QWIIC 接口，2×13 双排扩展接口

## 产品参数

<img src="/products/t-camera-series/t-camera-plus-s3/index/image/t-cameraplus-s3-info-zh.jpg" alt="T-Camera Plus S3 概述图" width=100%>

| 组件 | 描述 |
| :--: | :--: |
| MCU | ESP32-S3R8 Dual-core Xtensa LX7 CPU |
| Flash | 16MB |
| PSRAM | 8MB |
| 屏幕 | 1.3 英寸 ST7789V TFT LCD (240×240) |
| 触摸 | CST816S 电容触摸 |
| 摄像头 | OV2640/OV5640 (可选) |
| 存储 | TF 卡 |
| 音频输出 | MAX98357A 扬声器 |
| 音频输入 | MP34DT05-A 麦克风 (V1.2) |
| 电源管理 | SY6970 |
| 无线 | 2.4 GHz Wi-Fi & Bluetooth 5 (LE) |
| USB | 1 × TYPE-C (USB + OTG) |
| IO 接口 | 2×13 双排扩展接口 |
| 扩展接口 | TF 卡 + 2 × STEMMA QT/QWIIC + JST-GH 1.25MM |
| 按键 | RESET + BOOT + GPIO17 功能按键 |
| 固定孔 | 4 × 2mm 定位孔 |
| 尺寸 | 60 × 32 × 12mm |


## 引脚图

<img src="/products/t-camera-series/t-camera-plus-s3/index/image/t-cameraplus-s3-pin-zh.jpg" alt="T-Camera Plus S3 引脚图" width=100%>

### 引脚映射

V1.0–V1.1 与 V1.2 的接线不同。各版本的屏幕和 TF 卡共用 SPI 总线，触摸控制器和 SY6970 共用 I2C 总线。

#### 屏幕（V1.0–V1.1）

| ST7789V  | MOSI   | SCLK   | RST    | BL     | CS     | DC     |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO35 | GPIO36 | GPIO33 | GPIO46 | GPIO34 | GPIO45 |

#### I2S 麦克风（V1.0–V1.1）

| MSM261S4030H0R | BCLK   | WS     | DATA   |
| :------------: | :----: | :----: | :----: |
| ESP32-S3       | GPIO18 | GPIO39 | GPIO40 |

#### 功放（V1.0–V1.1）

| MAX98357A | BCLK   | LRCLK  | DATA   |
| :-------: | :----: | :----: | :----: |
| ESP32-S3  | GPIO41 | GPIO42 | GPIO38 |

#### TF 卡（V1.0–V1.1）

| microSD  | CS     | SCLK   | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO21 | GPIO36 | GPIO35 | GPIO37 |

#### 电源管理（V1.0–V1.1）

| SY6970   | SDA   | SCL   | INT    |
| :------: | :---: | :---: | :----: |
| ESP32-S3 | GPIO1 | GPIO2 | GPIO47 |

#### 摄像头（V1.0–V1.1）

| OV2640   | RESET | XCLK  | SIDO  | SIOC  | D7    | D6    | D5    | D4     | D3     | D2     | D1     | D0     | VSYNC | HREF  | PCLK   |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :----: | :----: | :----: | :----: | :----: | :---: | :---: | :----: |
| ESP32-S3 | GPIO3 | GPIO7 | GPIO1 | GPIO2 | GPIO6 | GPIO8 | GPIO9 | GPIO11 | GPIO13 | GPIO15 | GPIO14 | GPIO12 | GPIO4 | GPIO5 | GPIO10 |

#### 触摸（V1.0–V1.1）

| CST816S  | SDA   | SCL   | RST    | INT    |
| :------: | :---: | :---: | :----: | :----: |
| ESP32-S3 | GPIO1 | GPIO2 | GPIO48 | GPIO47 |

GPIO47 同时连接触摸控制器和 SY6970 的中断引脚。

#### 屏幕（V1.2）

| ST7789V  | MOSI   | SCLK   | BL     | CS     | DC     |
| :------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO34 | GPIO35 | GPIO46 | GPIO36 | GPIO45 |

#### PDM 麦克风（V1.2）

| MP34DT05TR | LRCLK  | DATA   |
| :--------: | :----: | :----: |
| ESP32-S3   | GPIO40 | GPIO38 |

#### 功放（V1.2）

| MAX98357A | BCLK   | LRCLK  | DATA   |
| :-------: | :----: | :----: | :----: |
| ESP32-S3  | GPIO41 | GPIO42 | GPIO39 |

#### TF 卡（V1.2）

| microSD  | CS     | SCLK   | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO21 | GPIO35 | GPIO34 | GPIO48 |

#### 电源管理（V1.2）

| SY6970   | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO33 | GPIO37 |

#### 摄像头（V1.2）

| OV2640   | XCLK  | SIDO  | SIOC  | D7    | D6    | D5    | D4     | D3     | D2     | D1     | D0     | VSYNC | HREF  | PCLK   | PWDN  |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :----: | :----: | :----: | :----: | :----: | :---: | :---: | :----: | :---: |
| ESP32-S3 | GPIO7 | GPIO1 | GPIO2 | GPIO6 | GPIO8 | GPIO9 | GPIO11 | GPIO13 | GPIO15 | GPIO14 | GPIO12 | GPIO3 | GPIO5 | GPIO10 | GPIO4 |

#### 触摸（V1.2）

| CST816S  | SDA    | SCL    | INT    |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO33 | GPIO37 | GPIO47 |

#### OV2640 红外滤镜（V1.2）

| AP1511B  | FBC    |
| :------: | :----: |
| ESP32-S3 | GPIO16 |

#### 按键（V1.2）

| Button   | KEY1   |
| :------: | :----: |
| ESP32-S3 | GPIO17 |

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单

- 1 × T-Camera Plus-S3
- 1 × 扬声器 [FUET 2112]
- 1 × 电源线 [JST 2P 1.25]
- 1 × Wi-Fi/Bluetooth 天线 [第三代 IPEX 接头]


![包装清单图片 1](/products/t-camera-series/t-camera-plus-s3/index/image/package-contents-1.jpg)

## 原理图

* [T-CameraPlus-S3_V1.0-V1.1](/products/t-camera-series/t-camera-plus-s3/index/hardware/T-CameraPlus-S3_V1.0-V1.1_20241109.pdf)
* [T-CameraPlus-S3_V1.2](/products/t-camera-series/t-camera-plus-s3/index/hardware/T-CameraPlus-S3_V1.2_20240417.pdf)

## 数据手册

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [MAX98357A Datasheet](/datasheet/MAX98357AETE+T.pdf)
* [MP34DT05-A Datasheet](/datasheet/mp34dt05-a.pdf)
* [SY6970 Datasheet](/datasheet/EVB_SY6970.pdf)

## 软件开发

* [T-CameraPlus-S3 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3)

### 依赖库

* [Arduino_GFX-1.3.7](https://github.com/moononournation/Arduino_GFX)
* [lvgl-8.3.5](https://github.com/lvgl/lvgl)
* [JPEGDEC-1.2.8](https://github.com/bitbank2/JPEGDEC)
* [MiniTV](https://github.com/moononournation/MiniTV)
* [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI)
* [XPowersLib-0.2.1](https://github.com/lewisxhe/XPowersLib)
* [Arduino_DriveBus-1.1.16](https://github.com/Llgok/Arduino_DriveBus)
* [cst816t-1.5.0](https://github.com/koendv/cst816t)
* [arduino-libhelix-0.8.1](https://github.com/pschatzmann/arduino-libhelix)
* [ESP32-audioI2S-3.0.6](https://github.com/schreibfaul1/ESP32-audioI2S)
* [DFRobot_MSM261](https://github.com/DFRobot/DFrobot_MSM261)

## 常见问题

* **Q. T-Camera Plus S3 的主要应用场景是什么？**<br>
  A. 适用于智能监控、视频门铃、物联网视觉交互、多媒体终端、AI 图像识别等需要摄像头和显示功能的场景。

* **Q. 出厂是否预装程序？**<br>
  A. 出厂自带基于 LVGL 的 UI 程序，支持文件管理、音乐播放、录音、摄像头投影等功能。

* **Q. 支持哪些摄像头模块？**<br>
  A. 支持 OV2640 和 OV5640 两种摄像头模块，用户可以根据需求选择不同分辨率的摄像头。

* **Q. 如何扩展外部设备？**<br>
  A. 可以通过 2 个 STEMMA QT/QWIIC 接口快速连接兼容的传感器，也可以通过 2×13 的双排扩展接口连接其他外设。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-CameraPlus-S3_V1.0-V1.1 | 2023-10-23 | 初始版本 |
| T-CameraPlus-S3_V1.2 | 2025-04-17 | 提升 Wi-Fi 性能，修改麦克风型号，修改引脚号优化走线 |


## 功耗参考

| 硬件版本 | 模式 / 测试固件 | 电流 |
| :-- | :-- | :-- |
| T-CameraPlus-S3 V1.2 | 深度睡眠 / `Deep_Sleep_Wake_Up` | 平均 1.7 mA |

> 该结果仅适用于官方测试条件下的 V1.2，详见[功耗测试报告](https://github.com/Xinyuan-LilyGO/T-CameraPlus-S3/blob/arduino-esp32-libs_V2.0.14/relevant_test/PowerConsumptionTestLog_%5BT-CameraPlus-S3_V1.2%5D_20250408.pdf)。其他硬件版本、摄像头模组及固件配置的结果可能不同。
