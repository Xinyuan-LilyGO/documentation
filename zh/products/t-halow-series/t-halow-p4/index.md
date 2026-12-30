---
title: LILYGO T-Halow-P4
show_source: false
tags: ESP32-P4, ESP32-C6, WiFi-HaLow, 802.11ah, MIPI, Camera, IoT, LongRange
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-halow-p4" />
<SkuBadge sku="H777" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-halow-series/t-halow-p4/index/image/t-halow-p4-1.jpg', alt: 'T-Halow-P4 正面图' },
  { src: '/products/t-halow-series/t-halow-p4/index/image/t-halow-p4-2.jpg', alt: 'T-Halow-P4 实物图' },
  { src: '/products/t-halow-series/t-halow-p4/index/image/t-halow-p4-pin.jpg', alt: 'T-Halow-P4 引脚图' }
]" />

## 概述

LILYGO T-Halow-P4 是 T-Halow 系列的高性能升级版本，基于 ESP32-P4 主控，集成 ESP32-C6 辅助处理器和泰芯 TX-AH Wi-Fi HaLow（802.11ah）模块。ESP32-P4 支持 MIPI-DSI 显示接口、MIPI-CSI 摄像头接口、JPEG 解码（1080P@30fps）和 H264 视频编码；ESP32-C6 通过 SDIO 与 P4 通信，提供 Wi-Fi 6 和蓝牙 5.3；Wi-Fi HaLow 支持 730~950MHz 频段、传输距离可达数公里，适用于智能安防、工业监控和远程巡检场景。

> T-Halow-P4 与 T-Halow 使用相同的 [AT 指令集](https://github.com/Xinyuan-LilyGO/T-Halow/blob/master/docs/AT_cmd.md)。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher />

### 开发环境搭建

T-Halow-P4 主要使用 ESP-IDF v5.4.1+ 进行开发。

1. 安装 [ESP-IDF v5.4.1+](https://docs.espressif.com/projects/esp-idf/en/v5.5.2/esp32/get-started/index.html)。
2. 克隆 [T-Halow-P4 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Halow-P4)。
3. 进入 examples 目录选择示例程序。

### 编译与烧录

```bash
cd ~/examples/xxx
idf.py set-target esp32p4
idf.py build
idf.py -p PORT flash
```

**进入下载模式：** 插入 USB 后，按住 BOOT 键不松手，按下 RST 键后立即松开，串口输出 "wait for download" 即表示进入下载模式，松开 BOOT 键后关闭串口。

### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 并安装 "PlatformIO IDE" 扩展，安装后重启。
2. 从 GitHub 下载 [T-Halow-P4 项目代码](https://github.com/Xinyuan-LilyGO/T-Halow-P4)，在 VS Code 中打开。
3. 在 `platformio.ini` 中取消注释选择所需示例，点击 (✔) 编译，连接设备后点击 (→) 烧录。

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台

1. [ESP-IDF v5.4.1+](https://docs.espressif.com/projects/esp-idf/en/latest/)（主要开发平台）
2. [Platform IO](https://platformio.org/)
3. [VS Code](https://code.visualstudio.com/)

### Halow 模块使用

Halow 模块通过 SPI + UART 与 ESP32-P4 连接：
- **SPI**：数据传输，使用泰芯官方驱动程序
- **UART**：AT 命令收发和运行信息输出

数据传输链路：`ESP32P4 → SPI → Halow → RF → Halow → SPI → ESP32P4`

TX-AH 模块非 OS 驱动：[T-Halow SDK](https://github.com/Xinyuan-LilyGO/T-Halow/tree/master/SDK)


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- ESP32-P4：32MB PSRAM，MIPI-DSI + MIPI-CSI，JPEG 解码 1080P@30fps，H264 编码
- ESP32-C6-MINI：16MB Flash，Wi-Fi 6 (802.11ax) + 蓝牙 5.3，通过 SDIO 与 P4 通信
- TX-AH Wi-Fi HaLow 模块：730~950MHz，150Kbps~32.5Mbps，传输距离可达数公里
- SPI / I2S / I2C / LED PWM / 以太网等丰富外设

## 产品参数

<img src="/products/t-halow-series/t-halow-p4/index/image/t-halow-p4-info.jpg" alt="T-Halow-P4 规格图" width=100%>

| 项目 | 参数 |
| :-- | :-- |
| 主控芯片 | ESP32-P4 |
| 辅助处理器 | ESP32-C6-MINI（Wi-Fi 6 + 蓝牙 5.3） |
| Flash | 16MB Nor Flash（QSPI） |
| PSRAM | 32MB（封装内叠封） |
| 无线协议 | Wi-Fi 6 + 蓝牙 5.3（ESP32-C6） |
| Wi-Fi HaLow | 802.11ah（730~950MHz） |
| 显示接口 | MIPI-DSI（支持触控） |
| 摄像头接口 | MIPI-CSI（支持 1080P） |
| 图像处理 | JPEG 解码（1080P@30fps），PPA，2D DMA |
| 视频编码 | H264，JPEG |
| 编程平台 | ESP-IDF v5.4.1+ |

### Wi-Fi HaLow 频段

| 频段 | 频率范围 |
| :---: | :---: |
| 868MHz | 859~894MHz |
| 915MHz | 902~928MHz |

> 请根据所在地区法规选择相应频段。

## 引脚图

<img src="/products/t-halow-series/t-halow-p4/index/image/t-halow-p4-pin.jpg" alt="T-Halow-P4 引脚图" width=100%>

### 引脚映射

#### HaLow 模块

| HaLow    | AH_CMD | AH_CLK | AH_D3  | AH_D2  | AH_D1  | AH_D0  | AH_TX  | AH_RX  |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-P4 | GPIO44 | GPIO43 | GPIO42 | GPIO41 | GPIO40 | GPIO39 | GPIO12 | GPIO13 |

#### ESP32-C6 协处理器（SDIO）

| ESP32-C6 | CMD    | CLK    | D3     | D2     | D1     | D0     | WAKEUP |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-P4 | GPIO19 | GPIO18 | GPIO17 | GPIO16 | GPIO15 | GPIO14 | GPIO6  |

表中为 ESP32-P4 侧引脚。GPIO14 在引脚图中标为 C6_SD2_D6，在官方 SDIO 配置中为 D0。

#### I2C

| I2C      | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-P4 | GPIO7 | GPIO8 |

#### 触摸屏

| Touch    | SDA   | SCL   | INT    | RST    |
| :------: | :---: | :---: | :----: | :----: |
| ESP32-P4 | GPIO7 | GPIO8 | GPIO11 | GPIO10 |

#### 显示屏（MIPI-DSI）

| MIPI-DSI | RST   |
| :------: | :---: |
| ESP32-P4 | GPIO9 |

#### 摄像头（MIPI-CSI）

| OV2710   | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-P4 | GPIO20 | GPIO21 |

选配触摸屏共用主 I2C 总线。摄像头使用另一组 SDA、SCL 引脚。

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单

- 1 × T-Halow-P4
- 1 × 天线
- 1 × 排针
- 1 × FPC 2.4G 天线


![包装清单图片 1](/products/t-halow-series/t-halow-p4/index/image/package-contents-1.jpg)

## 原理图

* [T-Halow P4 V0.2 原理图](/products/t-halow-series/t-halow-p4/index/hardware/T-Halow-P4-V0.2.pdf)

## 数据手册

* [ESP32-P4 文档](/datasheet/esp32-p4_datasheet_en.pdf)
* [TX-AH 模块规格书](/datasheet/%E6%B3%B0%E8%8A%AF802.11ah%C2%A0TX-AH-Rx00P%20Series%20module%20technical%20specification_20231116174457.pdf)
* [AT 指令开发指南](/datasheet/%E6%B3%B0%E8%8A%AFAH%20Module%20AT%20instruction%20development%20guide_20230524100503.pdf)
* [频率设置说明](/datasheet/%E6%B3%B0%E8%8A%AF802.11AH%20Frequency%20setting%20description_20231130110312.pdf)
* [硬件设计指南](/datasheet/%E6%B3%B0%E8%8A%AFAH%20Module%20hardware%20Design%20Guide_20230621170639.pdf)
* [泰芯官方文档](/datasheet/泰芯802.11ah%20TX-AH-Rx00P系列模组技术规格书_V6.9.pdf)

## 软件开发

* [T-Halow-P4 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Halow-P4)
* [T-Halow AT 指令集](https://github.com/Xinyuan-LilyGO/T-Halow/blob/master/docs/AT_cmd.md)
* [泰芯驱动程序下载](https://github.com/Xinyuan-LilyGO/T-Halow/tree/master/SDK)

### 依赖库

* `espressif/esp_hosted ^1.4.1`
* `espressif/esp_wifi_remote ^0.8.5`
* `espressif/esp_lcd_ek79007 ^1.0.2`
* `lvgl/lvgl`

## 常见问题

* **Q. T-Halow-P4 与 T-Halow 有什么区别？**<br>
  A. T-Halow-P4 使用 ESP32-P4 主控（支持 MIPI 摄像头/显示、H264 视频编码），而 T-Halow 使用 ESP32-S3。两者使用相同的 TX-AH HaLow 模块和 AT 指令集。

* **Q. 如何进入下载模式？**<br>
  A. 按住 BOOT 键后按下 RST 键并立即松开，串口输出 "wait for download" 后松开 BOOT 键。

* **Q. Wi-Fi HaLow 频段如何选择？**<br>
  A. 请根据所在地区的无线电法规选择 868MHz 或 915MHz 频段，不同频段天线设计可能不同。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-Halow-P4_V1.0 | 2025-12-04 | ESP32-P4 + ESP32-C6 + T-Halow 模块初始版本 |
