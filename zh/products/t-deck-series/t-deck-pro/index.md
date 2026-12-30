---
title: LILYGO T-Deck Pro
show_source: false
tags: ESP32-S3, 4G, LoRa, E-Paper, GPS
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-deck-pro" />
<SkuBadge sku="H693-A" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-deck-series/t-deck-pro/index/image/t-deck-pro1.jpg', alt: 'T-Deck Pro 正面图' },
  { src: '/products/t-deck-series/t-deck-pro/index/image/t-deck-pro2.jpg', alt: 'T-Deck Pro 实物图' },
  { src: '/products/t-deck-series/t-deck-pro/index/image/t-deck-pro3.jpg', alt: 'T-Deck Pro 引脚图' }
]" />

## 概述

LILYGO T-Deck Pro 是一款基于 ESP32-S3 芯片的高度集成多功能开发平台，支持 4G 通信和 LoRa 远距离无线传输，配备电子墨水屏（EPD）及触摸功能，兼顾低功耗显示与交互。其硬件模块涵盖 GPS 定位、陀螺仪传感、麦克风语音输入、SD 卡存储、背光机械键盘以及自学习 AI IMU，适用于物联网、户外设备、智能终端等场景。可以根据需求选择版本：版本一搭载音频模块 PCM512A，版本二搭载 4G 模块 A7682E，提供灵活配置，满足工业控制、环境监测、便携设备等多元化需求。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。


> **MeshCore 用户注意（V1.1）：** 由于 V1.1 版本存在若干硬件配置和触摸芯片变更，使用 MeshCore 固件的用户请加入 [MeshCore Discord](https://meshcore.gg/) 并进入 **#ripple-gui** 频道，MeshCore 团队可在那里直接为您提供支持。

<ProductFirmwareFlasher product-id="t-deck-pro" />

### 示例应用

| 示例 | PlatformIO | Arduino | 描述 |
| :------ | :----: | :-----: | :---------- |
| [A7682E/test_AT](https://github.com/Xinyuan-LilyGO/T-Deck-Pro/tree/master/examples/A7682E/test_AT) | ✓ | | 4G 模块 AT 指令测试 |
| [出厂程序](https://github.com/Xinyuan-LilyGO/T-Deck-Pro/tree/master) | ✓ | ✓ | 出厂固件 |
| [更多示例](https://github.com/Xinyuan-LilyGO/T-Deck-Pro) | ✓ | ✓ | 参考 GitHub 仓库 |

### PlatformIO
1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 和 [Python](https://www.python.org/)，克隆或下载项目。
2. 在 VS Code 扩展中搜索并安装 `PlatformIO` 插件，安装后重启。
3. 打开项目后，PlatformIO 自动下载所需三方库，首次下载时间较长，请耐心等待。
4. 打开 `platformio.ini`，在 `example` 中取消注释选择示例，按 Ctrl+S 保存。
5. 点击 (✔) 编译，连接设备后点击 (→) 烧录。

### Arduino
1. 安装 [Arduino IDE](https://www.arduino.cc/en/software)，安装 Espressif Systems 的 ESP32 开发板支持包。
2. 将项目 `libraries` 目录中的所有库复制到 Arduino 库目录。
3. 在"工具"菜单中选择正确的设置：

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
| PSRAM | OPI PSRAM |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

4. 选择正确端口，编译并烧录。

### 开发平台
1. [Platform IO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [VS Code](https://code.visualstudio.com/)


## 相关视频

- [T-Deck MAX 与 T-Deck Pro 功能对比](https://www.youtube.com/watch?v=QYoC8_AWoQM)
- [在 T-Deck Pro 上运行 MeshCore](https://www.youtube.com/watch?v=z2yCTWdZ-cI)
- [在 T-Deck Pro 上运行 Meshtastic](https://www.youtube.com/watch?v=qfrOp8PxDvA)

## 主要特性

- ESP32-S3FN16R8：16 MB Flash，8 MB PSRAM，Wi-Fi + 蓝牙 5.0
- SX1262 LoRa（433~920MHz），MIA-M10Q GPS，A7682E 4G LTE（可选）
- 3.1 英寸 GDEQ031T10 电子墨水屏（320×240），CST328 触摸
- TCA8418 背光机械键盘控制器（背光 GPIO42），BHI260AP AI IMU 传感器
- LTR-553ALS 环境光传感器，麦克风语音输入
- PCM512A 音频模块（可选版本），BQ25896 + BQ27220 电池管理

## 产品参数

| 组件 | 描述 |
| :--: | :--: |
| MCU | ESP32-S3FN16R8 Dual-core LX7 |
| Flash | 16MB |
| PSRAM | 8MB |
| 屏幕 | 3.1 英寸 GDEQ031T10 EPD (320×240) |
| 触摸 | CST328 (I²C) |
| 键盘 | 背光机械键盘，TCA8418 (I²C)，背光 GPIO42 |
| LoRa | SX1262 (433~920MHz) |
| GPS | MIA-M10Q GNSS |
| 4G | A7682E LTE Cat1（可选） |
| IMU | BHI260AP AI IMU |
| 光线传感器 | LTR-553ALS |
| 电池管理 | BQ25896 + BQ27220 |
| 电池 | 3.7V 1500mAh |
| 存储 | TF 卡 |
| 无线 | 2.4 GHz Wi-Fi + Bluetooth 5.0 |
| USB | 1 × TYPE-C (USB + OTG) |
| 扩展接口 | 1 × QWIIC + 2.54mm 2×20 GPIO |
| 尺寸 | 120 × 66 × 13.5mm |

### A7682E 模块说明（4G 版本）

A7682E 为 LTE Cat1 模块，支持 LTE-FDD/GSM/GPRS/EDGE 无线通信，通过 AT 指令控制：

| 参数 | 值 |
| :-- | :-- |
| 频段 | LTE-FDD B1/B3/B5/B7/B8/B20 |
| GSM/GPRS/EDGE | 900/1800 MHz |
| LTE Cat1 速率 | 上行 5Mbps / 下行 10Mbps |
| 支持协议 | TCP/IP/IPv4/IPv6/HTTP/HTTPS/FTP/DNS |
| 供电电压 | 3.4V ~ 4.2V |

### 电子墨水屏刷新说明

| 刷新类型 | 视觉表现 | 使用建议 |
| :------: | :------: | :------: |
| 全屏刷新 | 伴随多次闪烁 | 基础刷新模式 |
| 快速刷新 | 闪烁一次 | 连续操作 ≤5 次后需全屏刷新 |
| 局部刷新 | 无闪烁 | 连续操作 ≤5 次后需全屏刷新 |

> 快速刷新和局部刷新连续操作 **5 次后**，必须执行一次全屏刷新，以消除残影堆积。

## 引脚图

<img src="/products/t-deck-series/t-deck-pro/index/image/t-deck-pro3.jpg" alt="T-Deck Pro 引脚图" width=100%>

### 引脚映射

以下列出 V1.0 的引脚。键盘、触摸屏和 IMU 共用 I2C。上图中键盘和触摸屏的 SDA、SCL 标注与 [V1.0 示例配置](https://github.com/Xinyuan-LilyGO/T-Deck-Pro/blob/master/examples/factory/utilities.h) 相反，表中按示例列出。

#### 键盘

| TCA8418  | SDA    | SCL    | INT    | LED    |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO13 | GPIO14 | GPIO15 | GPIO42 |

#### 触摸屏

| CST328   | SDA    | SCL    | INT    | RST    |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO13 | GPIO14 | GPIO12 | GPIO45 |

#### IMU

| BHI260AP | SDA    | SCL    | INT    | 1V8 EN |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO13 | GPIO14 | GPIO21 | GPIO38 |

#### 电子纸

| GDEQ031T10 | SCK    | MOSI   | DC     | CS     | BUSY   |
| :--------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3   | GPIO36 | GPIO33 | GPIO35 | GPIO34 | GPIO37 |

#### TF 卡

| TF       | CS     | SCK    | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO48 | GPIO36 | GPIO33 | GPIO47 |

#### LoRa

| SX1262   | CS    | SCK    | MOSI   | MISO   | BUSY  | RST   | INT   | EN     |
| :------: | :---: | :----: | :----: | :----: | :---: | :---: | :---: | :----: |
| ESP32-S3 | GPIO3 | GPIO36 | GPIO33 | GPIO47 | GPIO6 | GPIO4 | GPIO5 | GPIO46 |

电子纸、TF 卡和 LoRa 共享 SPI 总线，片选引脚分别为 GPIO34、GPIO48 和 GPIO3。

#### GNSS

| MIA-M10Q | RXD    | TXD    | PPS   | EN     |
| :------: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO44 | GPIO43 | GPIO1 | GPIO39 |

#### 4G 模块（可选）

| A7682E   | RXD    | TXD    | RI    | ITR   | RST   | PWRKEY | EN     |
| :------: | :----: | :----: | :---: | :---: | :---: | :----: | :----: |
| ESP32-S3 | GPIO10 | GPIO11 | GPIO7 | GPIO8 | GPIO9 | GPIO40 | GPIO41 |

#### 音频（可选）

| PCM5102A | BCLK  | DOUT  | LRC   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO7 | GPIO8 | GPIO9 |

4G 和音频为两种可选配置，GPIO7、GPIO8 和 GPIO9 的用途取决于所装模块。

#### 麦克风

| Microphone | DATA   | CLOCK  |
| :--------: | :----: | :----: |
| ESP32-S3   | GPIO17 | GPIO18 |

#### 振动马达

| Motor    | MOTOR_PIN |
| :------: | :-------: |
| ESP32-S3 | GPIO2     |

#### 按键

| Button   | BOOT  |
| :------: | :---: |
| ESP32-S3 | GPIO0 |

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单


![包装清单图片 1](/products/t-deck-series/t-deck-pro/index/image/package-contents-1.jpg)

![包装清单图片 2](/products/t-deck-series/t-deck-pro/index/image/package-contents-2.jpg)


## 原理图

* [T-Deck Pro V1.0 原理图](/products/t-deck-series/t-deck-pro/index/hardware/T-DeckPro-V1.0-24-05-16.pdf)
* [T-Deck Pro V1.1 原理图](/products/t-deck-series/t-deck-pro/index/hardware/H693-H779-T-DeckPro-V1.1-25-09-15.pdf)

## 数据手册

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)
* [MIA-M10Q Datasheet](/datasheet/MIA-M10Q_DataSheet_UBX-22015849.pdf)
* [BHI260AP Datasheet](/datasheet/bst-bhi260ap-ds000.pdf)

## 软件开发

* [T-Deck-Pro GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Deck-Pro)
* [快速上手指南](quick-start.md)

### 依赖库

* [GxEPD2-1.5.5](https://github.com/ZinggJM/GxEPD2)
* [RadioLib-6.4.2](https://github.com/jgromes/RadioLib)
* [SensorLib](https://github.com/lewisxhe/SensorsLib)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
* [TinyGSM](https://github.com/vshymanskyy/TinyGSM)
* [lvgl-8.3.9](https://github.com/lvgl/lvgl)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)
* [Adafruit TCA8418](https://github.com/adafruit/Adafruit_TCA8418)
* [ESP32-audioI2S](https://github.com/schreibfaul1/ESP32-audioI2S)

## 常见问题

* **Q. 看了教程还是不会搭建编程环境怎么办？**<br>
  A. 参考 [LilyGo-Document](https://github.com/Xinyuan-LilyGO/LilyGo-Document) 文档说明来搭建。

* **Q. Arduino IDE 提示升级库文件，应该升级吗？**<br>
  A. 建议不升级，不同版本的库文件可能不兼容，确认运行正常后再考虑升级。

* **Q. 电子墨水屏出现残影怎么办？**<br>
  A. 连续使用快速刷新或局部刷新 5 次后，必须执行一次全屏刷新来消除残影。

* **Q. 板子一直烧录失败？**<br>
  A. 请按住 "BOOT" 按键重新下载程序。

## 版本迭代

不同硬件版本代码不兼容，请确认硬件版本后进入相应 git 分支。

| Version | 分支 | Update date | Update description |
| :-----: | :--: | :---------: | :---------------- |
| T-Deck-Pro V1.0 | [HD-V1-250326](https://github.com/Xinyuan-LilyGO/T-Deck-Pro/tree/HD-V1-250326) | 2024-05-16 | 初始版本 |
| T-Deck-Pro V1.1 | [HD-V2-250915](https://github.com/Xinyuan-LilyGO/T-Deck-Pro/tree/HD-V2-250915) | 2025-09-15 | 第二版 |
| T-Deck-Pro MAX V1.0 | [HD-V3-250911](https://github.com/Xinyuan-LilyGO/T-Deck-Pro/tree/HD-V3-250911) | 2025-09-11 | MAX 版本（暂未上市） |
