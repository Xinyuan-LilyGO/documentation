---
title: LILYGO T-Pico Pro
show_source: false
tags: RP2040, ESP32-C6, LCD, 触摸屏, Wi-Fi 6, Bluetooth
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-pico?variant=43398803292341" />
<SkuBadge sku="K243" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-pico-pro/index/image/t-pico-pro-1.jpg', alt: 'T-Pico Pro' }
]" />

## 概述

T-Pico Pro 是 T-Pico 系列的独立硬件版本，采用 RP2040 与 ESP32-C6 双主控，配备 2.33 英寸 ST7796 LCD 电容触摸屏。板载 16 MB Flash（RP2040）和 4 MB Flash（ESP32-C6），采用可翻转 USB-C 设计，可分别连接 RP2040 和 ESP32-C6 的 USB 端口。它与 T-Pico 2350、T-Pico C3 的主控和显示组合不同，请按 SKU 选择对应文档和示例。

## 快速开始

<ProductFirmwareFlasher />

### 示例应用

- [LilyGo-T-PicoPro 示例](https://github.com/Xinyuan-LilyGO/LilyGo-T-PicoPro)

### PlatformIO

请克隆 [LilyGo-T-PicoPro](https://github.com/Xinyuan-LilyGO/LilyGo-T-PicoPro)，按仓库中的 `platformio.ini` 选择示例并上传。

### Arduino

安装 [Arduino IDE](https://www.arduino.cc/en/software)，分别安装 RP2040 和 ESP32-C6 开发板支持包，然后按仓库说明选择目标端口。

### 开发平台

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/)

### 新用户指南

1. 将 USB-C 插入 RP2040 侧或 ESP32-C6 侧，分别对对应主控烧录程序。
2. RP2040 进入下载模式时，按住 BOOT 键再插入 USB-C。
3. ESP32-C6 使用 ESP32 Arduino/ESP-IDF 的对应开发板配置。


## 相关视频

<!-- 待核对：请补充权威产品视频。 -->

## 主要特性

- RP2040 + ESP32-C6 双主控
- 2.33 英寸 ST7796 LCD，分辨率 222 × 480，电容触摸
- RP2040 16 MB Flash，ESP32-C6 4 MB Flash
- 2.4 GHz Wi-Fi 6、Bluetooth 5 LE 和 IEEE 802.15.4
- 可翻转 USB-C，分别连接两个主控

## 产品参数

| 组件 | 参数 |
| :-- | :-- |
| 主控 | RP2040 + ESP32-C6 |
| 屏幕 | 2.33 英寸 ST7796 |
| 分辨率 | 222 × 480 |
| 触摸 | 支持 |
| Flash | RP2040 16 MB + ESP32-C6 4 MB |
| 无线 | Wi-Fi 6、Bluetooth 5 LE、IEEE 802.15.4 |
| 尺寸 | 约 36 × 72 × 12 mm |
| 充电输入 | 5 V / 500 mA |

## 引脚图

<img src="/products/other/t-pico-pro/index/image/t-pico-pro-1.jpg" alt="T-Pico Pro 接口和引脚标签" width=100%>

### 引脚映射

#### 双芯片 UART

| UART     | TX     | RX     | CTS    | RTS    | EN     | Reserved |
| :------: | :----: | :----: | :----: | :----: | :----: | :------: |
| RP2040   | GPIO12 | GPIO13 | GPIO14 | GPIO15 | GPIO25 | GPIO22   |
| ESP32-C6 | GPIO15 | GPIO18 | GPIO14 | GPIO6  | EN     | GPIO7    |

信号名按 RP2040 端标注，每列表示一组对应引脚。TX 接 ESP32-C6 的 RX，RX 接 TX。GPIO25 控制 ESP32-C6 的 EN。

#### 屏幕

| ST7796 | MISO  | SCK   | MOSI  | CS    | DC    | BL     | RST    |
| :----: | :---: | :---: | :---: | :---: | :---: | :----: | :----: |
| RP2040 | GPIO4 | GPIO6 | GPIO7 | GPIO8 | GPIO9 | GPIO10 | GPIO16 |

#### 触摸

| Touch  | SDA   | SCL   | RST    | INT    |
| :----: | :---: | :---: | :----: | :----: |
| RP2040 | GPIO0 | GPIO1 | GPIO17 | GPIO18 |

#### TF 卡

| microSD | MISO  | SCK   | MOSI  | CS    |
| :-----: | :---: | :---: | :---: | :---: |
| RP2040  | GPIO4 | GPIO6 | GPIO7 | GPIO5 |

屏幕和 TF 卡共用 SPI 总线，分别通过 GPIO8 和 GPIO5 片选。

#### QWIIC (I2C)

| QWIIC  | SDA   | SCL   |
| :----: | :---: | :---: |
| RP2040 | GPIO2 | GPIO3 |

#### QWIIC (UART)

| QWIIC  | TX     | RX     |
| :----: | :----: | :----: |
| RP2040 | GPIO20 | GPIO21 |

#### 按键

| Button   | BTN1   | BTN2   | BOOT  |
| :------: | :----: | :----: | :---: |
| RP2040   | GPIO23 | GPIO24 |       |
| ESP32-C6 |        |        | GPIO9 |

BTN1、BTN2 是外壳侧面的两个用户按键。图中的 Boot 和 Run 分别用于 RP2040 的启动和复位。

## 尺寸图

<!-- 待核对：请补充 T-Pico Pro 尺寸图。 -->

## 包装清单

- 1 × T-Pico Pro
- 2 × 2.54 mm 13 针排针
- 2 × 2.54 mm 13 针排母


![包装清单图片 2](/products/other/t-pico-2350/index/image/package-contents-2.jpg)

## 原理图

- [T-Pico Pro 原理图](/products/other/t-pico-pro/index/hardware/T-Pico-Pro.pdf)

## 数据手册

- [RP2040 Datasheet](/datasheet/rp2040-datasheet.pdf)
- [ESP32-C6 Datasheet](/datasheet/esp32-c6-mini-1_mini-1u_datasheet_en.pdf)
- [ST7796 Datasheet](/datasheet/ST7796S-Sitronix.pdf)

## 软件开发

- [LilyGo-T-PicoPro GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGo-T-PicoPro)

### 依赖库

请以仓库中的 `lib` 和 `platformio.ini` 为准。

## 常见问题

* **Q. T-Pico Pro 能否使用 T-Pico 2350 的固件？**<br>
  A. 不能。两者的主控和显示器件不同，请使用 T-Pico Pro 对应仓库和配置。

* **Q. 如何判断当前连接的是哪个主控？**<br>
  A. USB-C 插入方向对应不同主控。RP2040 进入下载模式后通常会显示为 USB 磁盘。

## 版本迭代

| 版本 | 日期 | 说明 |
| :-- | :-- | :-- |
| T-Pico Pro | — | 独立产品版本，RP2040 + ESP32-C6，2.33 英寸触摸屏 |
