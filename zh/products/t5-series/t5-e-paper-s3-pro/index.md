---
title: LILYGO T5 E-Paper S3 Pro
show_source: false
tags: E-Paper, ESP32-S3, LoRa, GPS, Magsafe
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t5-e-paper-s3-pro?variant=52458433740981" />
<SkuBadge sku="H752-02" />
<SkuBadge sku="H752-01" />
<SkuBadge sku="H752-04" />
<SkuBadge sku="H752-03" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t5-series/t5-e-paper-s3-pro/index/image/t5-e-paper-s3-pro1.jpg', alt: 'T5 E-Paper S3 Pro 正面图' },
  { src: '/products/t5-series/t5-e-paper-s3-pro/index/image/t5-e-paper-s3-pro2.jpg', alt: 'T5 E-Paper S3 Pro 实物图' },
  { src: '/products/t5-series/t5-e-paper-s3-pro/index/image/t5-e-paper-s3-pro-zh.jpg', alt: 'T5 E-Paper S3 Pro 引脚图' }
]" />

## 概述

T5-4.7-S3 E-Paper Pro 是带 MIA-M10Q GPS 模块的独立硬件版本，基于 ESP32-S3-WROOM-1，搭载 4.7 英寸 ED047TC1 电子墨水屏（960×540，16 级灰度）、GT911 电容触摸、SX1262 LoRa、PCF85063 RTC 和 TPS65185 电子墨水屏电源管理。支持 MagSafe 磁吸充电和 USB 充电，配备 QWIIC 接口和 TF 卡，适用于电子标签、远程监测和户外导航场景。无 GPS 的 H752-A/B/C/D 版本请查看[无 GPS 文档](../t5-e-paper-s3-pro-no-gps/)。

带 GPS 版本仅按 LoRa 频段区分：

| 射频版本 | SKU |
| :-- | :-- |
| 915 MHz | `H752-02` |
| 868 MHz | `H752-01` |
| 433 MHz | `H752-04` |
| 920 MHz | `H752-03` |

> **版本说明：** H752-01（V1.0-241224）新增 TPS65185 电子墨水屏电源管理、支持局部刷新、可调 Vcom 电压，并支持 epdiy v7 直接驱动。H752-A/B/C/D 是无 GPS 独立硬件版本，详见无 GPS 文档。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t5-e-paper-s3-pro" />

### 示例应用

| 示例 | PlatformIO/Arduino | 描述 |
| :------ | :----------------: | :---------- |
| [factory](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01/examples/factory) | ✓ | 出厂综合测试 |
| [display_test](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01/examples/display_test) | ✓ | 墨水屏显示测试 |
| [touch](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01/examples/touch) | ✓ | GT911 触摸测试 |
| [lora_send](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01/examples/lora_send) | ✓ | SX1262 LoRa 发送 |
| [lora_recv](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01/examples/lora_recv) | ✓ | SX1262 LoRa 接收 |
| [GPS](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01/examples/GPS) | ✓ | GPS 测试（需户外） |
| [rtc_pcf8563](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01/examples/rtc_pcf8563) | ✓ | RTC 时钟测试 |
| [sd_card](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01/examples/sd_card) | ✓ | SD 卡读写测试 |
| [io_extend](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01/examples/io_extend) | ✓ | IO 扩展芯片测试 |
| [bq25896](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01/examples/bq25896) | ✓ | 充电芯片测试 |
| [bq27220](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01/examples/bq27220) | ✓ | 电量计测试 |
| [lvgl_test](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO/tree/H752-01/examples/lvgl_test) | ✓ | LVGL 图形界面测试 |

### PlatformIO

1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 并安装 "PlatformIO IDE" 扩展，安装后重启。
2. 从 GitHub 下载 [T5S3-4.7-e-paper-PRO 项目代码](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO)，在 VS Code 中打开。
3. 在 `platformio.ini` 中取消注释选择所需示例，点击 (✔) 编译，连接设备后点击 (→) 烧录。

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)。
2. 将 `libraries` 目录中的所有文件夹复制到 Arduino 库目录（`~/Documents/Arduino/libraries`）。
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
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

4. 选择正确的端口，上传程序。

### 开发平台

1. [Platform IO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [VS Code](https://code.visualstudio.com/)


## 相关视频

- [在 T5 E-Paper S3 Pro 上快速体验 FastEPD](https://www.youtube.com/watch?v=63ZgNKNFXTc)
- [使用 SquareLine Studio 为 T5 E-Paper S3 Pro 设计界面](https://www.youtube.com/watch?v=RpUFOx4JTtY)
- [T5 E-Paper S3 Pro 运行 FastEPD 固件演示](https://www.youtube.com/watch?v=hT0OE63OYAk)

## 主要特性

- ESP32-S3-WROOM-1：16MB Flash，8MB OPI PSRAM，Wi-Fi + 蓝牙 5.0
- 4.7 英寸 ED047TC1 电子墨水屏（960×540，16 级灰度），GT911 电容触摸
- SX1262 LoRa（433~915MHz），MIA-M10Q GPS
- TPS65185 电子墨水屏电源驱动，支持局部刷新和 Vcom 调节
- MagSafe 磁吸充电 + USB 充电，PCF85063 RTC，QWIIC 接口，TF 卡

## 产品参数

| 组件 | 描述 |
| :--: | :--: |
| MCU | ESP32-S3-WROOM-1 |
| Flash | 16MB |
| PSRAM | 8MB (OPI) |
| 屏幕 | 4.7 英寸 ED047TC1 电子墨水屏 (960×540, 16 级灰度) |
| 触摸 | GT911 电容触摸（两点触控） |
| 电源驱动 | TPS65185（电子墨水屏） |
| 充电 | BQ25896 + BQ27220 |
| 电池 | 3.7V 1500mAh 锂聚合物电池 |
| 充电方式 | MagSafe 磁吸充电 + USB 充电 |
| LoRa | SX1262（433~915MHz 可选） |
| GNSS | MIA-M10Q |
| RTC | PCF85063 (I2C 0x51) |
| IO 扩展 | PCA9535PW (I2C 0x20) |
| 存储 | TF 卡 |
| 无线 | 2.4GHz Wi-Fi + Bluetooth 5.0 (LE) |
| USB | 1 × USB Type-C |
| 扩展接口 | 2 × QWIIC |
| 按键 | RST + BOOT + GPIO48 + PWR |
| 安装孔 | 2 × M4mm |
| 尺寸 | 129×69×11mm |

## 引脚图

<img src="/products/t5-series/t5-e-paper-s3-pro/index/image/t5-e-paper-s3-pro-zh.jpg" alt="T5 E-Paper S3 Pro 引脚图" width=100%>

### 引脚映射

**V1.0-241224（H752-01）** 的屏幕和 LoRa 接线与上方引脚图不同。请根据主板版本选择对应的映射。

#### 电子墨水屏（V1.0-241224）

| ED047TC1 | D7    | D6     | D5     | D4     | D3     | D2    | D1    | D0    | BL     | STH    | CKH   | CKV    | STV    | LE     | OE    | MODE  |
| :------: | :---: | :----: | :----: | :----: | :----: | :---: | :---: | :---: | :----: | :----: | :---: | :----: | :----: | :----: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO18 | GPIO17 | GPIO16 | GPIO15 | GPIO7 | GPIO6 | GPIO5 | GPIO11 | GPIO41 | GPIO4 | GPIO48 | GPIO45 | GPIO42 |       |       |
| PCA9535  |       |        |        |        |        |       |       |       |        |        |       |        |        |        | P10   | P11   |

#### LoRa（V1.0-241224）

| SX1262   | MISO   | MOSI   | SCLK   | CS     | IRQ    | RST   | BUSY   | Power EN |
| :------: | :----: | :----: | :----: | :----: | :----: | :---: | :----: | :------: |
| ESP32-S3 | GPIO21 | GPIO13 | GPIO14 | GPIO46 | GPIO10 | GPIO1 | GPIO47 |          |
| PCA9535  |        |        |        |        |        |       |        | P00      |

该版本的 LoRa 和 TF 卡共用 SPI。PCA9535 的 P00 控制 LoRa 和 GPS 共用的 3.3 V 电源。

#### I/O 扩展器（V1.0-241224）

| PCA9535  | SDA    | SCL    | INT    |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO38 |

#### 电子墨水屏（引脚图）

| ED047TC1 | D7     | D6     | D5     | D4     | D3     | D2     | D1     | D0     | BL              | STH   | CKH    | CKV    | CFG_CLK | CFG_STR | CFG_DATA |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :-------------: | :---: | :----: | :----: | :-----: | :-----: | :------: |
| ESP32-S3 | GPIO38 | GPIO45 | GPIO47 | GPIO21 | GPIO14 | GPIO13 | GPIO12 | GPIO11 | GPIO40 / GPIO11 | GPIO9 | GPIO10 | GPIO39 | GPIO42  | GPIO1   | GPIO2    |

中文图将 BL 标为 GPIO40，英文图标为 GPIO11。图中部分显示信号与触摸屏、LoRa 和 TF 卡的引脚标注重叠，接线前请核对实物版本。

#### LoRa（引脚图）

| SX1262   | MISO  | MOSI   | SCLK   | CS     | IRQ    | RST   | BUSY   |
| :------: | :---: | :----: | :----: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO8 | GPIO17 | GPIO18 | GPIO46 | GPIO10 | GPIO1 | GPIO47 |

#### GPS

| MIA-M10Q | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

#### 触摸屏

| GT911    | RST   | INT   | SCL    | SDA    |
| :------: | :---: | :---: | :----: | :----: |
| ESP32-S3 | GPIO9 | GPIO3 | GPIO40 | GPIO39 |

#### 实时时钟

| PCF85063 | SDA    | SCL    | INT   |
| :------: | :----: | :----: | :---: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO2 |

触摸屏和 RTC 共用 I2C。

#### TF 卡

| TF       | CS     | SCLK   | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO12 | GPIO14 | GPIO13 | GPIO21 |

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单

- 1 × T5S3 4.7 E-Paper PRO
- 2 × 螺钉


![包装清单图片 1](/products/t5-series/t5-e-paper-s3-pro/index/image/package-contents-1.jpg)

## 原理图

* [T5 E-paper S3 Pro V1.0 原理图](/products/t5-series/t5-e-paper-s3-pro/index/hardware/T5-E-paper-S3-Pro-V1.0-24-12-24.pdf)

## 数据手册

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)
* [ED047TC1 Screen Datasheet](/datasheet/ED047TC1.pdf)
* [MIA-M10Q GPS Datasheet](/datasheet/MIA-M10Q-00B.pdf)
* [TPS65185 Datasheet](/datasheet/tps65185.pdf)

## 软件开发

* [T5S3-4.7-e-paper-PRO GitHub 仓库](https://github.com/Xinyuan-LilyGO/T5S3-4.7-e-paper-PRO)
* [epdiy 驱动](https://github.com/vroland/epdiy)

### 依赖库

* [epdiy](https://github.com/vroland/epdiy)
* [RadioLib 6.5.0](https://github.com/jgromes/RadioLib)
* [XPowersLib 0.2.3](https://github.com/lewisxhe/XPowersLib)
* [TinyGPSPlus 1.1.0](https://github.com/mikalhart/TinyGPSPlus)
* [SensorLib 0.2.2](https://github.com/lewisxhe/SensorsLib)
* [lvgl 8.3.11](https://github.com/lvgl/lvgl/tree/v8.3.11)

## 常见问题

* **Q. MagSafe 充电和 USB 充电有什么区别？**<br>
  A. MagSafe 提供便捷的磁吸无线充电体验，USB 是传统有线充电方式，两者可同时使用。

* **Q. GPS 示例无法获取定位？**<br>
  A. GPS 测试需要在户外进行，室内可能无法获取 GPS 信号。

* **Q. 为什么板子一直烧录失败？**<br>
  A. 请按住 "BOOT" 按键重新下载程序。

* **Q. 为什么 Arduino IDE 提示升级库文件？**<br>
  A. 建议不升级，不同版本的库文件可能不兼容。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| H752-01 (V1.0-241224) | 2024-12-24 | 新增 TPS65185、GPS 模块，支持局部刷新和 epdiy v7 |
| H752 (V1.0-240810) | 2024-08-10 | 初始版本 |
