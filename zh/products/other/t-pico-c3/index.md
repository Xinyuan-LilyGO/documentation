---
title: LILYGO T-Pico C3
show_source: false
tags: RP2040, ESP32-C3, LCD, Wi-Fi, Bluetooth
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-pico?variant=42295946641589" />
<SkuBadge sku="H553" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-pico-c3/index/image/t-pico-c3-1.jpg', alt: 'T-Pico C3' }
]" />

## 概述

T-Pico C3 是 T-Pico 系列的独立硬件版本，采用 RP2040 与 ESP32-C3 双主控，配备 1.14 英寸 ST7789V LCD。它与 T-Pico 2350、T-Pico Pro 的主控、屏幕和存储组合不同，使用 SKU `H553` 的开发板时请按照本页面选择固件和引脚定义。

## 快速开始

<ProductFirmwareFlasher />

### 示例应用

- [T-PicoC3 示例](https://github.com/Xinyuan-LilyGO/T-PicoC3)

### PlatformIO

请克隆 [T-PicoC3](https://github.com/Xinyuan-LilyGO/T-PicoC3)，按仓库中的配置编译并上传。

### Arduino

安装 [Arduino IDE](https://www.arduino.cc/en/software)，分别安装 RP2040 和 ESP32-C3 开发板支持包，然后按仓库说明选择目标端口。

### 开发平台

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c3/)

### 新用户指南

1. 将 USB-C 插入 RP2040 侧或 ESP32-C3 侧，分别对对应主控烧录程序。
2. RP2040 进入下载模式时，按住 BOOT 键再插入 USB-C。
3. ESP32-C3 使用 ESP32 Arduino/ESP-IDF 的对应开发板配置。


## 相关视频

<!-- 待核对：请补充权威产品视频。 -->

## 主要特性

- RP2040 + ESP32-C3 双主控
- 1.14 英寸 ST7789V LCD，分辨率 135 × 240
- 4 MB Flash
- 2.4 GHz Wi-Fi 和 Bluetooth 5 LE
- 可翻转 USB-C，分别连接两个主控

## 产品参数

| 组件 | 参数 |
| :-- | :-- |
| 主控 | RP2040 + ESP32-C3 |
| 屏幕 | 1.14 英寸 ST7789V |
| 分辨率 | 135 × 240 |
| 触摸 | 不支持 |
| Flash | 4 MB |
| 无线 | 2.4 GHz Wi-Fi、Bluetooth 5 LE |
| 尺寸 | 约 36 × 72 × 12 mm |
| 充电输入 | 5 V / 500 mA |

## 引脚图

<img src="/products/other/t-pico-c3/index/image/t-pico-c3-1.jpg" alt="T-Pico C3 板载丝印引脚" width=100%>

### 引脚映射

板边的 ESP32-C3 标签为 GPIO9、GPIO8、GPIO2 和 RST。RP2040 还引出 GPIO29、GPIO28、GPIO27、GPIO24、GPIO23、GPIO21、GPIO12、GPIO13、GPIO14、GPIO15、GPIO16、GPIO17、GPIO18、GPIO19 和 GPIO20。调试接口标有 SWCLK 和 SWDIO，电源引脚标有 3V3、5V 和 GND。

#### 双芯片 UART

| UART     | TX    | RX    | CTS    | RTS    |
| :------: | :---: | :---: | :----: | :----: |
| RP2040   | GPIO8 | GPIO9 | GPIO10 | GPIO11 |
| ESP32-C3 | MTCK  | MTDO  | MTMS   | MTDI   |

信号名按 RP2040 端标注，ESP32-C3 行保留原理图的管脚名称。

#### 屏幕

| ST7789V | MOSI  | SCLK  | CS    | DC    | RST   | BL    |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: |
| RP2040  | GPIO3 | GPIO2 | GPIO5 | GPIO1 | GPIO0 | GPIO4 |

#### 按键

| Button | BTN1  | BTN2  |
| :----: | :---: | :---: |
| RP2040 | GPIO6 | GPIO7 |

#### 红色 LED

| LED    | RED    |
| :----: | :----: |
| RP2040 | GPIO25 |

#### 电源与电池检测

| Power  | PWR_ON | BAT_ADC |
| :----: | :----: | :-----: |
| RP2040 | GPIO22 | GPIO26  |

## 尺寸图

<!-- 待核对：请补充 T-Pico C3 尺寸图。 -->

## 包装清单

![包装清单图片 4](/products/other/t-pico-2350/index/image/package-contents-4.jpg)

## 原理图

- [T-PicoC3 原理图](/products/other/t-pico-c3/index/hardware/T-PicoC3.pdf)

## 数据手册

- [RP2040 Datasheet](/datasheet/rp2040-datasheet.pdf)
- [ESP32-C3 Datasheet](/datasheet/esp32-c3_datasheet_en.pdf)
- [ST7789V Datasheet](/datasheet/ST7789V.pdf)

## 软件开发

- [T-PicoC3 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-PicoC3)

### 依赖库

请以仓库中的 `lib` 和项目配置为准。

## 常见问题

* **Q. T-Pico C3 能否使用 T-Pico 2350 或 T-Pico Pro 的固件？**<br>
  A. 不能。三者的主控、显示器件和存储配置不同，请使用 T-Pico C3 对应仓库和配置。

* **Q. 如何判断当前连接的是哪个主控？**<br>
  A. USB-C 插入方向对应不同主控。RP2040 进入下载模式后通常会显示为 USB 磁盘。

## 版本迭代

| 版本 | 日期 | 说明 |
| :-- | :-- | :-- |
| T-Pico C3 | — | 独立产品版本，RP2040 + ESP32-C3，1.14 英寸屏幕 |
