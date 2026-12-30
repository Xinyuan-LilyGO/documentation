---
title: LILYGO T-Deck
show_source: false
tags: ESP32-S3, LoRa, GPS, Trackball, Keyboard
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-deck" />
<SkuBadge sku="H666" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-deck-series/t-deck/index/image/t-deck-1.jpg', alt: 'T-Deck 正面图' },
  { src: '/products/t-deck-series/t-deck/index/image/t-deck-2.jpg', alt: 'T-Deck 实物图' },
  { src: '/products/t-deck-series/t-deck/index/image/t-deck-pin-zh.jpg', alt: 'T-Deck 引脚图' }
]" />

## 概述

LILYGO T-Deck 是一款基于 ESP32-S3 的多功能嵌入式开发平台，搭载 2.8 英寸 ST7789 LCD（320×240）、轨迹球导航模块（替代触摸屏）、物理键盘（I²C）、SX1262 LoRa、MIA-M10Q GNSS、ES7210 麦克风阵列和 TF 卡，支持 2000mAh 锂电池供电，适用于物联网终端、便携式通信设备和低功耗无线项目开发。

> **注意：**
> 1. T-Deck 版本无触摸屏，使用轨迹球导航代替。T-Deck-Plus 已将 Grove 接口引脚分配给 GPS 模块，Grove 接口不可使用。
> 2. LoRa 无线电模块与其他外设共享 SPI 总线。一次只能选择一个 SPI 设备，因此请确保在与 SX1262 通信之前，所有其他 SPI 设备的 CS 线都处于高电平（非活动状态）。
> 3. 使用电池供电时，**GPIO10 必须设置为高电平**。如果电路板通过 USB 供电，则可以忽略此要求。

## 快速开始

> 完整开发指南（Arduino 环境配置、PlatformIO 配置、LVGL 教程及外设示例代码）请参阅 [T-Deck 快速上手指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-deck" />

### 示例应用

| 示例 | PlatformIO/Arduino | 描述 |
| :------ | :----------------: | :---------- |
| [UnitTest](https://github.com/Xinyuan-LilyGO/T-Deck/tree/master/examples/UnitTest) | ✓ | 出厂硬件单元测试 |
| [Keyboard_T_Deck_Master](https://github.com/Xinyuan-LilyGO/T-Deck/tree/master/examples/Keyboard_T_Deck_Master) | ✓ | 读取键盘输入 |
| [Keyboard_ESP32C3](https://github.com/Xinyuan-LilyGO/T-Deck/tree/master/examples/Keyboard_ESP32C3) | ✓ | ESP32-C3 键盘 I2C 从机 |
| [Microphone](https://github.com/Xinyuan-LilyGO/T-Deck/tree/master/examples/Microphone) | ✓ | 噪声检测示例 |
| [Touchpad](https://github.com/Xinyuan-LilyGO/T-Deck/tree/master/examples/Touchpad) | ✓ | 读取轨迹球坐标 |
| [GPSShield](https://github.com/Xinyuan-LilyGO/T-Deck/tree/master/examples/GPSShield) | ✓ | GPS 扩展板示例 |

> 如果启用麦克风，板子中间的 BOOT 按键（GPIO0）将不可用。

### PlatformIO

1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 并安装 "PlatformIO IDE" 扩展，安装后重启。
2. 从 GitHub 下载 [T-Deck 项目代码](https://github.com/Xinyuan-LilyGO/T-Deck)，在 VS Code 中打开。
3. 在 `platformio.ini` 中取消注释选择所需示例，点击 (✔) 编译，连接设备后点击 (→) 烧录。

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)。
2. 将 `lib` 目录中的所有文件夹复制到 Arduino 库目录（`~/Documents/Arduino/libraries`）。
3. 在"工具"菜单中选择正确的设置，如下表所示。

| Arduino IDE 设置 | 值 |
| :-----: | :---: |
| Board | ESP32S3 Dev Module |
| Upload Speed | 921600 |
| USB Mode | **Hardware CDC and JTAG** |
| USB CDC On Boot | Enabled |
| USB Firmware MSC On Boot | Disabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240MHz (WiFi) |
| Flash Mode | QIO 80MHz |
| Flash Size | **16MB (128Mb)** |
| Core Debug Level | None |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Upload Mode | **UART0/Hardware CDC** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

4. 选择正确的端口，上传程序。若无法上传，请按住 BOOT（轨迹球中间按键）后插入 USB，再点击上传，上传完成后按 RST 退出下载模式。

> ESP32-C3 的编程接口在 RST 按键一侧的 6Pin 排针，从上到下依次为：3V3、GND、RST、BOOT、RX、TX。

### 开发平台

1. [Platform IO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [VS Code](https://code.visualstudio.com/)
4. [Micropython](https://micropython.org/)


## 相关视频

- [两台 T-Deck 通过 Meshtastic 通信](https://www.youtube.com/watch?v=fd-HwNn1AKc)
- [T-Lora Pager 与 T-Deck 通过 MeshCore 通信](https://www.youtube.com/watch?v=Y05rDxq5ICs)
- [查看 T-Deck 电池电量](https://www.youtube.com/watch?v=WJZbUhbNvUo)

## 主要特性

- ESP32-S3FN16R8：16MB Flash，8MB OPI PSRAM，Wi-Fi + 蓝牙 5.0
- 2.8 英寸 ST7789 LCD（320×240），轨迹球导航
- SX1262 LoRa（433MHz~915MHz 可选），MIA-M10Q GNSS
- ES7210 音频编解码器 + MSM381A3729H9CP 麦克风阵列
- 2000mAh 锂聚合物电池，物理键盘（I²C），TF 卡

## 产品参数

<img src="/products/t-deck-series/t-deck/index/image/t-deck-info-zh.jpg" alt="T-Deck 概述图" width=100%>

| 组件 | 描述 |
| :--: | :--: |
| MCU | ESP32-S3FN16R8 Dual-core LX7 |
| Flash | 16MB |
| PSRAM | 8MB (OPI) |
| LoRa | SX1262（433MHz~915MHz 可选） |
| GNSS | MIA-M10Q |
| 屏幕 | 2.8 英寸 ST7789 LCD (320×240) |
| 控制方式 | 轨迹球导航模块 |
| 输入 | 物理键盘（I²C） |
| 音频 | ES7210 + MSM381A3729H9CP 麦克风阵列 |
| 电池 | 2000mAh 锂聚合物电池 |
| 存储 | TF 卡 |
| 无线 | 2.4GHz Wi-Fi + Bluetooth 5.0 (LE) |
| USB | 1 × USB Type-C |
| IO 扩展 | 2mm 间距 6pin 接口 |
| 扩展接口 | GPS 扩展接口 + 2 × JST GH 1.25mm + 4pin 接口 |
| 按键 | RST + BOOT（轨迹球） |
| 开关 | 电源开关 |
| 定位孔 | 2mm 定位孔 |
| 尺寸 | 100×68×11mm |

## 引脚图

<img src="/products/t-deck-series/t-deck/index/image/t-deck-pin-zh.jpg" alt="T-Deck 引脚图" width=100%>

### 引脚映射

屏幕、TF 卡和 LoRa 模块共用 SPI 总线，各自使用独立的 CS 信号。

#### 屏幕

| ST7789   | CS     | DC     | BL     | SCK    | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO12 | GPIO11 | GPIO42 | GPIO40 | GPIO41 | GPIO38 |

#### TF 卡

| TF       | CS     | SCK    | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO41 | GPIO38 |

#### LoRa

| SX1262   | CS    | SCK    | MOSI   | MISO   | RST    | DIO1 / IRQ | BUSY   |
| :------: | :---: | :----: | :----: | :----: | :----: | :--------: | :----: |
| ESP32-S3 | GPIO9 | GPIO40 | GPIO41 | GPIO38 | GPIO17 | GPIO45     | GPIO13 |

#### 键盘

| Keyboard | SDA    | SCL    | INT    | BL    |
| :------: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO18 | GPIO8  | GPIO46 |       |
| ESP32-C3 | GPIO2  | GPIO10 |        | GPIO9 |

键盘的 ESP32-C3 作为 I2C 从机（`0x55`）控制背光。GPIO46 是 ESP32-S3 的键盘中断输入。

#### 轨迹球

| Trackball | G01 (Down) | G02 (Up) | G03 (Right) | G04 (Left) | Center / BOOT |
| :-------: | :--------: | :------: | :---------: | :--------: | :-----------: |
| ESP32-S3  | GPIO3      | GPIO2    | GPIO15      | GPIO1      | GPIO0         |

启用麦克风后，GPIO0 上的轨迹球中键（BOOT）不可用。

#### 麦克风

| ES7210   | MCLK   | LRCK   | SCK    | DIN    |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO48 | GPIO21 | GPIO47 | GPIO14 |

#### 扬声器

| MAX98357A | WS    | BCK   | DOUT  |
| :-------: | :---: | :---: | :---: |
| ESP32-S3  | GPIO5 | GPIO7 | GPIO6 |

#### GNSS

| MIA-M10Q | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

#### 外设供电

| Power    | POWER_ON   |
| :------: | :--------: |
| ESP32-S3 | **GPIO10** |

使用电池供电时，须将 **GPIO10 置为高电平**，开启外设电源。

#### 电池检测

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO4 |

#### 触摸中断（标准版预留）

| Touch    | INT    |
| :------: | :----: |
| ESP32-S3 | GPIO16 |

## 尺寸图

<img src="https://cdn.shopify.com/s/files/1/0617/7190/7253/files/LILYGO-T-DECK_12_600x600.jpg?v=1685086390" alt="T-Deck 尺寸图" width=100%>

## 包装清单

- **868 MHz 配置**
  - 1 × T-Deck
  - 1 × 电源线
  - 1 × 6 针排针
  - 1 × 868 MHz FPC 天线

  ![868 MHz 配置包装清单](/products/t-deck-series/t-deck/index/image/package-contents-1.jpg)
  ![868 MHz T-Keyboard 配置包装清单](/products/t-deck-series/t-deck/index/image/package-contents-3.jpg)

- **T-Keyboard 配置**
  - 1 × T-Deck
  - 1 × 电源线
  - 1 × 6 针排针

  ![T-Keyboard 配置包装清单](/products/t-deck-series/t-deck/index/image/package-contents-2.jpg)

- **433 MHz 配置**
  - 1 × T-Deck
  - 1 × 电源线
  - 1 × 6 针排针
  - 1 × 433 MHz FPC 天线

  ![433 MHz 配置包装清单](/products/t-deck-series/t-deck/index/image/package-contents-4.jpg)

## 原理图

* [T-Deck 原理图](/products/t-deck-series/t-deck/index/hardware/T-Deck.pdf)

## 数据手册

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [T-Deck ANT 868-915MHz](/datasheet/T-Deck%20ANT%20868-915MHZ.pdf)
* [T-Deck ANT 433MHz](/datasheet/T-Deck%20ANT%20433MHZ.pdf)

## 软件开发

* [T-Deck GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Deck)

### 依赖库

* [AceButton](https://github.com/bxparks/AceButton)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [ESP32-audioI2S](https://github.com/schreibfaul1/ESP32-audioI2S)
* [RadioLib](https://github.com/jgromes/RadioLib)
* [SensorLib](https://github.com/lewisxhe/SensorsLib)
* [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
* [TouchLib](https://github.com/mmMicky/TouchLib)
* [LVGL 8.4.0](https://github.com/lvgl/lvgl/tree/v8.4.0)

## 常见问题

* **Q. T-Deck 是否有触摸屏功能？**
  A. T-Deck 版本没有触摸屏，使用轨迹球导航模块替代触摸操作。

* **Q. 为什么板子一直烧录失败？**
  A. 按住轨迹球中间按键（BOOT），然后插入 USB，此时芯片进入下载模式，再点击上传。上传完成后按 RST 键退出下载模式。

* **Q. TFT 屏幕显示不正确怎么办？**
  A. T-Deck 于 2024-07-26 更新了 TFT_eSPI ST7789 初始化序列，请确保本地库文件与 [GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Deck/commit/6adb8884c689f174c29a6d7172a0daa367a582eb) 中的初始化序列一致。

* **Q. 为什么 Arduino IDE 提示升级库文件？**
  A. 建议不升级，不同版本的库文件可能不兼容。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-Deck V1.0 | — | 初始版本 |
