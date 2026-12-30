---
title: LILYGO T-Echo
show_source: false
tags: nRF52840, LoRa, E-Paper, GPS, NFC, Low Power
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-echo-lilygo" />
<SkuBadge sku="H505" />
<SkuBadge sku="K147" />
<SkuBadge sku="K148" />
<SkuBadge sku="K149" />
<SkuBadge sku="H506" />
<SkuBadge sku="K155" />
<SkuBadge sku="K161" />
<SkuBadge sku="K159" />
<SkuBadge sku="H507" />
<SkuBadge sku="K181" />
<SkuBadge sku="K185" />
<SkuBadge sku="K189" />
<SkuBadge sku="H511" />
<SkuBadge sku="K184" />
<SkuBadge sku="K188" />
<SkuBadge sku="K154" />
<SkuBadge sku="H512" />
<SkuBadge sku="K183" />
<SkuBadge sku="K187" />
<SkuBadge sku="K152" />
<SkuBadge sku="H513" />
<SkuBadge sku="K182" />
<SkuBadge sku="K186" />
<SkuBadge sku="K190" />
<SkuBadge sku="K259-03" />
<SkuBadge sku="K259-02" />
<SkuBadge sku="K259" />
<SkuBadge sku="K259-01" />
<SkuBadge sku="K258-03" />
<SkuBadge sku="K258-02" />
<SkuBadge sku="K258" />
<SkuBadge sku="K258-01" />
<SkuBadge sku="USK147" />
<SkuBadge sku="K148US" />
<SkuBadge sku="USK149" />
<SkuBadge sku="H511US" />
<SkuBadge sku="N148US" />
<SkuBadge sku="N150US" />
<SkuBadge sku="DEK155" />
<SkuBadge sku="DEK161" />
<SkuBadge sku="DEK159" />
<SkuBadge sku="K149CA" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-echo-series/t-echo/index/image/t-echo1.jpg', alt: 'T-Echo 正面图' },
  { src: '/products/t-echo-series/t-echo/index/image/t-echo2.jpg', alt: 'T-Echo 实物图' },
  { src: '/products/t-echo-series/t-echo/index/image/t-echo-info-zh.jpg', alt: 'T-Echo 概述图' }
]" />

## 概述

T-Echo 是一款基于 nRF52840 芯片的多功能 LoRa 通信设备，集成了 E-Paper 屏幕、GPS 定位、NFC 功能和多种传感器。设备支持 Arduino 和 nRF5-SDK 开发环境，是开发 LoRa 通信、物联网节点和低功耗应用的理想平台。

T-Echo 兼容多个开源固件项目，包括 SoftRF 和 Meshtastic，可用于构建去中心化的通信网络。设备采用低功耗设计，支持多种省电模式，适合户外通信、环境监测等应用场景。

兼容开源固件：[SoftRF](https://github.com/lyusupov/SoftRF/wiki/Badge-Edition) / [Meshtastic](https://github.com/meshtastic/Meshtastic-device/tree/v1.2.42.2759c8d)

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher />

### 示例应用

| 示例 | Arduino | nRF5-SDK | 描述 |
| :------ | :----: | :-----: | :---------- |
| [更多示例](https://github.com/Xinyuan-LilyGO/T-Echo/tree/main/examples) | ✓ | ✓ | 参考 GitHub 仓库 |

### PlatformIO
1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 并安装 "PlatformIO IDE" 扩展。
2. 从 GitHub 下载 [T-Echo 项目代码](https://github.com/Xinyuan-LilyGO/T-Echo)，在 VS Code 中打开。
3. 点击左下角 (✔) 编译，点击 (→) 上传。

### Arduino
1. 下载 [Arduino IDE](https://www.arduino.cc/en/software)。
2. 打开首选项，添加 `https://www.adafruit.com/package_adafruit_index.json` 到板安装管理器地址列表。
3. 打开板子安装管理器，选择 "Adafruit nRF52 by Adafruit" 安装。
4. 安装完成后，在板子列表中选择 "Nordic nRF52840 (PCA10056)"。
5. 将 `lib` 目录中的所有文件夹拷贝到 Arduino 库文件夹中。
6. 打开草图，选择正确的端口，然后点击上传。

> **注意：** 使用 USB 下载固件时，需要双击复位按键进入 DFU 模式。

### 开发平台
1. [Arduino IDE](https://www.arduino.cc/en/software)（Adafruit nRF52）
2. [Platform IO](https://platformio.org/)
3. [nRF5-SDK](https://www.nordicsemi.com/Products/Development-software/nrf5-sdk/download)

### nRF5-SDK
1. 下载 [nRF5-SDK](https://www.nordicsemi.com/Products/Development-software/nrf5-sdk/download)。
2. 使用 nRF5-SDK 进行编程，支持 NFC 等高级功能。

> **注意：** 使用 nRF5-SDK 对板子编程将会丢失原先的 Adafruit Bootloader。Adafruit_nRF52_Arduino 中不支持 NFC 功能，如需使用 NFC 请用 nRF5-SDK 开发。


## 相关视频

- [安装 T-Echo 可选电池包](https://www.youtube.com/watch?v=6KkTvHnoo_0)
- [更换 T-Echo 外壳](https://www.youtube.com/watch?v=vcFyTp8kk_c)
- [T-Echo 快速上手与 LoRa、蓝牙和 GPS 功能介绍](https://www.youtube.com/watch?v=Whs9BMJpvaM)
- [在 T-Echo 上安装 Meshtastic](https://www.youtube.com/watch?v=mhN_YwUloM0)

## 主要特性

- nRF52840（ARM Cortex-M4），蓝牙 5.0
- SX1262 LoRa（多频段，-17~22dBm 输出功率）
- E-Paper 低功耗显示屏
- GPS 定位，NFC 近场通信
- 板载多种传感器
- 兼容 SoftRF / Meshtastic 开源固件

## 产品参数

<img src="/products/t-echo-series/t-echo/index/image/t-echo-info-zh.jpg" alt="T-Echo 概述图" width=100%>

| 组件 | 描述 |
| :--: | :--: |
| MCU | nRF52840（ARM Cortex-M4） |
| LoRa | SX1262（多频段） |
| 屏幕 | E-Paper 显示屏 |
| GPS | 支持定位功能 |
| NFC | 支持近场通信 |
| 蓝牙 | 5.0 |
| 开发环境 | Arduino / nRF5-SDK |


## 引脚图

<img src="/products/t-echo-series/t-echo/index/image/t-echo_mesh.jpg" alt="T-Echo 引脚图" width=100%>

### 引脚映射

#### I2C（可选 BME280）

| BME280   | SDA   | SCL   |
| :------: | :---: | :---: |
| nRF52840 | P0.26 | P0.27 |

#### LoRa

| SX1262   | MISO  | MOSI  | SCLK  | CS    | RST   | DIO1  | DIO3  | BUSY  |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 | P0.23 | P0.22 | P0.19 | P0.24 | P0.25 | P0.20 | P0.21 | P0.17 |

#### GPS

| GPS      | TX    | RX    | Wake  | Reset | PPS   |
| :------: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 | P1.08 | P1.09 | P1.02 | P1.05 | P1.04 |

#### 1.54 英寸电子纸

| E-Paper  | MISO  | MOSI  | SCLK  | CS    | DC    | RST   | BUSY  | BL    |
| :------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| nRF52840 | P1.06 | P0.29 | P0.31 | P0.30 | P0.28 | P0.02 | P0.03 | P1.11 |

#### Flash

| Flash    | CS    | MISO  | MOSI  | SCK   |
| :------: | :---: | :---: | :---: | :---: |
| nRF52840 | P1.15 | P1.13 | P1.12 | P1.14 |

#### LED

| LED      | Red   | Green | Blue  |
| :------: | :---: | :---: | :---: |
| nRF52840 | P1.03 | P1.01 | P0.14 |

#### RTC

| RTC      | INT   |
| :------: | :---: |
| nRF52840 | P0.16 |

#### 电池检测

| Battery  | ADC   |
| :------: | :---: |
| nRF52840 | P0.04 |

#### 电源

| Power    | EN    |
| :------: | :---: |
| nRF52840 | P0.12 |

#### 触摸按键

| Touch    | KEY   |
| :------: | :---: |
| nRF52840 | P0.11 |

#### 按键

| Button   | Button1 / RST | Button2 |
| :------: | :-----------: | :-----: |
| nRF52840 |               | P1.10   |

图中未标出 Button1（RST）的 GPIO，空白不表示 NC。P1.05 是 GPS 的复位信号。

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单


> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

* [T-Echo 原理图](/products/t-echo-series/t-echo/index/hardware/T-Echo_Schematic.pdf)

## 数据手册

* [nRF52840 Datasheet](/datasheet/nRF52840_PS_v1.11.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)

## 软件开发

* [T-Echo GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Echo)

### 依赖库

* [RadioLib](https://github.com/jgromes/RadioLib)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
* [GxEPD](https://github.com/ZinggJM/GxEPD)
* [Adafruit_nRF52_Arduino](https://github.com/adafruit/Adafruit_nRF52_Arduino)
* [PCF8563_Library](https://github.com/lewisxhe/PCF8563_Library)
* [arduino-lmic](https://github.com/mcci-catena/arduino-lmic)

## 常见问题

* **Q. 如何进入 DFU 下载模式？**<br>
  A. 使用 USB 下载固件时，需要双击复位按键进入 DFU 模式。

* **Q. 使用 nRF5-SDK 开发后如何恢复 Arduino 支持？**<br>
  A. 使用 nRF5-SDK 编程会丢失 Adafruit Bootloader，需要重新烧录 [Adafruit_nRF52_Bootloader](https://github.com/adafruit/Adafruit_nRF52_Bootloader)。

* **Q. NFC 功能如何使用？**<br>
  A. NFC 功能需使用 nRF5-SDK 进行开发，Adafruit_nRF52_Arduino 不支持 NFC。

* **Q. Flash 供货型号有哪些？**<br>
  A. Flash 根据供货情况选择 MX25R1635FZUIL0 或 ZD25WQ16B，使用时注意区别。

* **Q. 设置 LoRa 输出功率需要注意什么？**<br>
  A. 设置输出功率后需配置电流限制（建议 80mA），可接受范围 -17~22dBm 输出功率，45~240mA 电流限制。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-Echo_V1.0 | — | 多功能 LoRa 通信设备初始版本 |


## 电气参数

| 项目 | 参数 |
| :-- | :-- |
| USB-C 输入电压 | 4.8 V - 5.5 V |
| 充电电流 | 500 mA（固定） |
| 电池电压 | 3.7 V |
| 电池容量 | 850 mAh / 2400 mAh |
| 电池接口 | MX 1.25 mm |
| 充电温度 | 0 - 60°C |

> 接入 USB 后电池会开始充电，此时 ADC 读取的电池电压可能不准确。供电建议使用 USB-A 转 USB-C 线，部分 USB-C 转 USB-C 电源可能不会给设备供电。
