---
title: T-Glass V3
show_source: false
tags: ESP32-S3, Camera, LoRa, Audio, Display, Wearable, Touch
---

# {{ $frontmatter.title }} <ShopLink href="https://www.lilygo.cc/products/t-glass" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-glass-v3/index/image/t-glass-v3-1.jpg', alt: 'T-Glass V3 产品图' },
  { src: '/products/other/t-glass-v3/index/image/t-glass-v3-2.jpg', alt: 'T-Glass V3 佩戴图' }
]" />

## 概述

T-Glass V3 是一款基于 ESP32-S3 FN4R2 的可穿戴设备开发板，集成 JD9613 显示屏、OV2640 摄像头、SX1262 LoRa 无线模块、I2S 音频输入与输出、触摸按键以及电池管理电路。官方仓库提供显示、摄像头推流、音频、LoRa、深度睡眠、电池检测和出厂测试示例，适合智能眼镜和便携式交互设备开发。

## 快速开始

<ProductFirmwareFlasher product-id="T-Glass-V3" />

### PlatformIO

官方推荐使用 PlatformIO 开发。

1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 和 [PlatformIO](https://platformio.org/)。
2. 克隆 [T-Glass-V3 仓库](https://github.com/Xinyuan-LilyGO/T-Glass-V3)，并在 VS Code 中打开。
3. 在 `platformio.ini` 中取消注释一个 `src_dir = ...` 配置，并确保只选择一个示例。
4. 使用 PlatformIO 编译，通过 USB-C 连接设备并上传固件，然后打开串口监视器。

### Arduino IDE

安装 Arduino ESP32 2.0.5 或更高版本，但不要高于 3.0.0。在开发板管理器中添加 `https://espressif.github.io/arduino-esp32/package_esp32_index.json`，然后将仓库 `libdeps` 目录中的文件夹复制到 Arduino 库目录。

Arduino IDE 建议设置如下：

| Arduino IDE 设置 | 值 |
| --- | --- |
| 开发板 | **ESP32S3 Dev Module** |
| USB CDC On Boot | Enable |
| USB DFU On Boot | Disable |
| Flash 模式 | QIO 80 MHz |
| Flash 大小 | **4MB (32Mb)** |
| PSRAM | **QSPI PSRAM** |
| 分区方案 | **Default 4M with spiffs (1.2M APP/1.5MB SPIFFS)** |
| 上传模式 | **UART0/Hardware CDC** |
| 上传速度 | 921600 |
| USB 模式 | **CDC and JTAG** |

打开 `文件 > 示例 > T-GlassV3 > HelloWorld`，选择设备端口后上传。

### 示例程序

官方仓库包含 `BatteryVoltage`、`AstraPort`、`CameraWebServer`、`DeepSleep`、`Factory`、`HelloWorld`、`RecordWAV`、`RadioDemo`、`SX126x_PingPong`、`SX126x_Receive_Interrupt`、`SX126x_Transmit_Interrupt`、`SimplePlayback`、`SimplePlaybackWithTouch` 和 `TouchButton` 示例。

## 主要特点

- ESP32-S3 FN4R2，4MB Flash，2MB QSPI PSRAM
- JD9613 显示屏，分辨率 294 × 126，可视区域 126 × 126
- OV2640 摄像头接口
- 可选 SX1262 LoRa 无线模块，与显示屏共用 SPI 总线
- ES8311 音频编解码器和 ES7210 音频 ADC，通过 I2S 连接扬声器和麦克风
- 触摸按键和 BOOT 按键，配有 RESET 与电源控制
- PCA9570 GPIO 扩展器，可控制音频功放和 LoRa 供电
- USB-C 输入，支持 3.7V 电池充电和电量检测

## 产品参数

| 参数 | 规格 |
| --- | --- |
| SoC | ESP32-S3 FN4R2 |
| Flash | 4MB |
| PSRAM | 2MB QSPI |
| 显示屏 | JD9613，294 × 126 像素，可视区域 126 × 126 |
| 摄像头 | OV2640 |
| LoRa | SX1262，可选模块 |
| 音频 | ES8311 编解码器和 ES7210 ADC |
| USB-C 输入 | 4.8–5.5V |
| 充电电流 | 200mA |
| 电池 | 3.7V，参考容量 500mAh |
| 包装尺寸 | 276 × 180 × 60 mm |
| 电池连接器 | MX 1.2mm |
| 充电温度 | 0–60°C |

## 引脚图

### Display

| JD9613 | MOSI | MISO | SCLK | DC | CS | RST |
| :----: | :--: | :--: | :---: | :-: | :-: | :--: |
| ESP32-S3 | GPIO35 | GPIO34 | GPIO36 | GPIO46 | GPIO37 | GPIO38 |

### LoRa

| SX1262 | CS | RST | BUSY | IRQ |
| :----: | :-: | :--: | :---: | :-: |
| ESP32-S3 | GPIO33 | GPIO47 | GPIO48 | GPIO21 |

LoRa 无线模块与显示屏共用 SPI 总线。

### I2C

| I2C | SDA | SCL |
| :--: | :--: | :--: |
| ESP32-S3 | GPIO3 | GPIO2 |

### Camera

| OV2640 | PWDN | RESET | XCLK | SIOD | SIOC | VSYNC | HREF | PCLK | Y9 | Y8 | Y7 | Y6 | Y5 | Y4 | Y3 | Y2 |
| :----: | :--: | :---: | :---: | :---: | :---: | :---: | :--: | :--: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| ESP32-S3 | NC | GPIO8 | GPIO4 | GPIO10 | GPIO9 | GPIO7 | GPIO6 | GPIO17 | GPIO5 | GPIO16 | GPIO15 | GPIO18 | GPIO13 | GPIO11 | GPIO12 | GPIO14 |

### I2S Audio

| Audio | WS | SCK | MCLK | SDOUT | SDIN |
| :---: | :--: | :--: | :---: | :----: | :---: |
| ESP32-S3 | GPIO42 | GPIO40 | GPIO39 | GPIO45 | GPIO41 |

### Buttons

| Button | BOOT | Touch | RESET | PWR |
| :----: | :--: | :---: | :---: | :--: |
| ESP32-S3 | GPIO0 | GPIO1 | N.A. | N.A. |

RESET 用于复位设备。单击 RESET 会复位开发板，双击 RESET 会进入 DFU 模式。PWR 控制用于退出运输模式。

### GPIO Expander

| PCA9570 | P0 | P1 | P2 | P3 |
| :-----: | :--: | :--: | :--: | :--: |
| Function | Audio power amplifier | LoRa power supply | NC | NC |

P0 和 P1 输出高电平时分别开启音频功放和 LoRa 供电。

### I2C 设备地址

| 设备 | 7 位地址 | 功能 |
| --- | :---: | --- |
| ES8311 | 0x18 | 音频编解码器 |
| ES7210 | 0x40 | 音频 ADC |
| BQ25896 | 0x6B | 电池充电管理 |
| BQ27220 | 0x55 | 电量计 |
| SGM38121 | 0x28 | 摄像头电源管理 |
| PCA9570 | 0x24 | GPIO 扩展器 |

## 尺寸图

<img src="/products/other/t-glass-v3/index/image/t-glass-v3-dimensions.png" alt="T-Glass V3 包装尺寸图" width=100%>

## 原理图

* [T-Glass V3 原理图（PDF）](/products/other/t-glass-v3/index/hardware/T-Glass-V3.pdf)
* [GitHub 中的 T-Glass V3 原理图](https://github.com/Xinyuan-LilyGO/T-Glass-V3/blob/master/schematic/T-Glass-V3.pdf)

## 数据手册

* [JD9613 显示屏数据手册](https://github.com/Xinyuan-LilyGO/T-Track/blob/main/datasheet/JD9613_DS_Preliminary_V0.02_20210325.pdf)
* [ESP32-S3 技术文档](https://www.espressif.com.cn/en/support/documents/technical-documents)
* [BQ25896 产品页面](https://www.ti.com/product/BQ25896)
* [BQ27220 产品页面](https://www.ti.com/product/BQ27220)
* [PCA9570 产品页面](https://www.nxp.com/products/PCA9570)

## 软件开发

* [T-Glass-V3 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Glass-V3)

### 依赖库

* [SensorLib 0.3.3](https://github.com/lewisxhe/SensorsLib)
* [lvgl 8.4.0](https://github.com/lvgl/lvgl/tree/release/v8.4)
* [XPowersLib 0.3.2](https://github.com/lewisxhe/XPowersLib)
* [RadioLib 7.7.1](https://github.com/jgromes/RadioLib)
* [ESP8266Audio 1.9.9](https://github.com/earlephilhower/ESP8266Audio)
* [ESP8266SAM 1.1.0](https://github.com/earlephilhower/ESP8266SAM)
* [arduino-audio-driver 0.2.0](https://github.com/pschatzmann/arduino-audio-driver)

### 出厂固件

* [固件烧录说明](https://github.com/Xinyuan-LilyGO/T-Glass-V3/blob/master/firmware/README.MD)
* [Factory 固件 0.1.0，868MHz](/products/other/t-glass-v3/index/firmware/t-glass-v3-factory-0.1.0-868mhz-20260808_0x0.bin)
* [Factory 固件 0.1.4](/products/other/t-glass-v3/index/firmware/t-glass-v3-factory-0.1.4-20260827_0x0.bin)
* [Factory Astra 固件 V1.0](/products/other/t-glass-v3/index/firmware/T-GlassV3.factory-Astra_V1.0-20260930.bin)

## 常见问题

### 如何手动进入下载模式？

通过 USB-C 连接开发板，按住 **BOOT**，按下 **RST**，松开 **RST**，再松开 **BOOT**，然后上传程序。单击 **RST** 可退出下载模式。

### 上传时找不到串口怎么办？

开发板使用 USB JTAG 上传程序。需要串口输出或手动上传时，请启用 **USB CDC On Boot**。如果仍然找不到端口，请按上面的步骤手动进入下载模式。

### 使用电池或其他外部电源供电时需要注意什么？

请关闭 **USB CDC On Boot**，避免固件等待 USB 访问。PlatformIO 用户可在 `build_flags` 中加入 `-UARDUINO_USB_CDC_ON_BOOT`。

### 充电电流应如何设置？

BQ25896 默认充电电流为 2A，官方库在初始化时会将其设置为 200mA。如果自行初始化充电芯片，请根据所连接电池设置安全的充电电流，建议不超过电池容量数值的一半（以 mA 计）。

## 版本历史

| 版本 | 发布日期 | 更新说明 |
| :-----: | :----------: | :----------------- |
| V1.0 | 2026-09-30 | 根据官方仓库资料创建 T-Glass V3 文档 |
