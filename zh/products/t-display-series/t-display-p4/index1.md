---
title: LILYGO T-Display-P4
show_source: false
tags: ESP32-P4, MIPI, AMOLED, LoRa, GPS, ESP32-C6
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-p4" />
<SkuBadge sku="H753" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-p4/index/image/t-display-p4-1.jpg', alt: 'T-Display-P4 正面图' },
  { src: '/products/t-display-series/t-display-p4/index/image/t-display-p4-2.jpg', alt: 'T-Display-P4 实物图' },
  { src: '/products/t-display-series/t-display-p4/index/image/t-display-p4-amoled.jpg', alt: 'T-Display-P4 引脚图' }
]" />

## 概述

T-Display-P4 是一款基于 **ESP32-P4** 高性能核心的多功能开发板，专为复杂图形处理、多媒体交互与物联网应用设计。主要特点包括：

1. **高性能处理**：搭载 ESP32-P4 处理器，支持复杂图形与视频任务处理。
2. **高清显示**：配备 4.05 英寸 MIPI 接口屏幕（TFT 或 AMOLED 两个版本），支持触控。
3. **双核协同**：板载 ESP32-C6 辅助处理器，支持 Wi-Fi 6 与蓝牙 5.3。
4. **丰富外设**：集成扬声器、麦克风、线性振动马达、可选 SX1262 或 LR2021 LoRa 模块、GPS、摄像头、电池监测等模块。
5. **扩展性强**：提供丰富 GPIO 接口，支持键盘扩展板（T-Display-P4-Keyboard）。

## 硬件注意事项

T-Display-P4 的 **RST** 按键复位的是 ESP32-P4 主控，并不是整板电源复位。板上的部分外设电源由 XL9535 等 IO 扩展器控制，单独复位 ESP32-P4 后，这些外设不一定会重新完成一次完整的断电上电流程。

如果设备开机后进入下载模式、无法正常启动，或按下 **RST** 后仍不能恢复，请先将电源开关关闭，等待板上电容放电后再重新开机。开机过程中不要按住 **BOOT**；**BOOT** 可能会让 ESP32-P4 进入下载模式，设备看起来会像没有正常启动。

### USB-C 端口使用限制

T-Display-P4 底部有两个 USB-C 端口，但功能不同：

| 端口 | 用途 | 注意事项 |
| :--: | :-- | :-- |
| 右侧 `P4.U` | ESP32-P4 数据传输、固件烧录、串口终端 | 使用串口终端程序时请关闭 RTS / 硬件流控。RTS 线会触发 P4 复位，可能导致设备复位后卡死或无法正常运行。 |
| 左侧 USB-C | 充电 / 供电 | 不用于数据传输或固件烧录。 |

### LoRa 外置天线切换警告

在软件中将 LoRa 从内置天线切换到外置天线前，必须先连接适用于所选频段的天线。**MMCX 1** 用于 400–520 MHz 或 830–945 MHz；LR2021 版本新增 **MMCX 2**，用于 2.4 GHz LoRa。不要在未连接对应天线的情况下发射，否则可能损坏 LoRa 射频模块。

天线接口位于主板顶边的 LoRa 射频模块旁，靠近 `RF Switch` 区域。请参考下方实物图找到位置后再连接天线，不要将天线接到摄像头或其他同尺寸接口。

<img src="/products/t-display-series/t-display-p4/index/image/t-display-p4-antenna-ports.png" alt="T-Display P4 天线接口" width=70%>

<img src="/products/t-display-series/t-display-p4/index/image/t-display-p4-antenna-settings.png" alt="T-Display P4 天线设置" width=70%>

### 键盘扩展板安装注意事项

T-Display-P4-Keyboard 通过小尺寸子板和 Pogo Pin 与 P4 主机连接。安装前请先断电，并使用镊子、放大镜等工具辅助对位。安装时重点检查子板针脚是否垂直、是否弯曲、是否真正进入插座孔内，避免针脚滑到插座外侧。

如果屏幕出现 `xl9555 init fail` 或大量 `init fail` 初始化失败提示，通常应先检查键盘子板和侧边 QWIIC / 扩展接口是否对准并完全接触，再重新上电测试。

## 快速开始

### 示例应用

#### T-Display-P4 示例

| 示例 | ESP-IDF | 描述 |
| :------ | :-----: | :---------- |
| [afe](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/main/examples/afe) | ✓ | 音频前端 |
| [AW86224 数据手册](https://github.com/Xinyuan-LilyGO/T-Display-P4/blob/main/docs/AW86224AFCR.pdf) | — | 当前仓库没有旧版 `main/examples/aw86224` 路径 |
| [bq27220](https://github.com/Xinyuan-LilyGO/T-Display-P4/blob/main/docs/bq27220_en.pdf) | ✓ | 电量监测 |
| [深度睡眠固件](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/firmware/sleep) | ✓ | 当前仓库的深度睡眠固件目录，旧版 `main/examples/deep_sleep` 路径已不存在 |
| [es8311_sd_wav](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/main/examples/es8311_sd_wav) | ✓ | 音频编解码与 SD 卡 WAV 播放 |
| [L76K 数据手册](https://github.com/Xinyuan-LilyGO/T-Display-P4/blob/main/docs/L76KB-A58.pdf) | — | 当前仓库没有旧版 `main/examples/l76k` 路径 |
| [lvgl_9_ui 固件](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/firmware/deprecated/%5BT-Display-P4%5D%5Blvgl_9_ui%5D) | ✓ | 当前仓库标记为 deprecated 的出厂固件目录 |
| 旧版 `screen_camera` 引用 | — | [当前固件目录](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/firmware)；旧版 `main/examples/screen_camera` 路径在当前仓库中不存在 |
| [sx1262_lora_send_receive](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/main/examples/sx1262_lora_send_receive) | ✓ | LoRa 收发 |
| [ICM20948 数据手册](https://github.com/Xinyuan-LilyGO/T-Display-P4/blob/main/docs/ICM20948.pdf) | — | 当前仓库没有旧版 `main/examples/icm20948` 路径 |
| [xiaozhi](https://github.com/78/xiaozhi-esp32) | ✓ | 小智 AI |

> 当前 GitHub 仓库没有旧版产品资料中列出的部分示例路径。上表保留了路径差异，并改为指向当前可访问的官方固件或数据手册。请后续核对这些示例是否迁移到其他分支或仓库。

#### T-Display-P4-Keyboard 扩展板示例

| 示例 | ESP-IDF | 描述 |
| :------ | :-----: | :---------- |
| [radiolib_cc1101_send_receive](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/main/keyboard_examples/radiolib_cc1101_send_receive) | ✓ | CC1101 收发 |
| [radiolib_nrf24l01_send_receive](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/main/keyboard_examples/radiolib_nrf24l01_send_receive) | ✓ | NRF24L01 收发 |
| [st25r3916](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/main/keyboard_examples/nfc-rfal_st25r3916) | ✓ | NFC 测试 |
| [tca8418](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/main/keyboard_examples/screen_tca8418_lvgl_touch_draw) | ✓ | 键盘测试 |

### ESP-IDF（VS Code）
1. 安装 [Visual Studio Code](https://code.visualstudio.com/Download)，在扩展中搜索并安装 "ESP-IDF"。
2. 克隆仓库：
   ```bash
   git clone --recursive https://github.com/Xinyuan-LilyGO/T-Display-P4.git
   git submodule update --init --recursive
   ```
3. 下载安装 [ESP-IDF v5.4.1](https://dl.espressif.cn/dl/esp-idf/?idf=4.4)，在扩展中选择 "USE EXISTING SETUP" 配置路径。
4. 在 "SDK 配置编辑器" 中搜索 "Select the example to build" 选择要编译的示例。
5. 选择设备目标 **ESP32P4**，构建并烧录。

### 开发平台
1. [VS Code + ESP-IDF](https://code.visualstudio.com/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [Platform IO](https://platformio.org/)

## 相关视频

- [T-Display P4 固件烧录与键盘使用指南](https://www.youtube.com/watch?v=QB8p1ywy5ks)
- [T-Display P4 键盘扩展板组装与设置](https://www.youtube.com/watch?v=bvEHRLypjYw)
- [T-Display P4 功能演示（AI 语音、摄像头、LoRa Mesh 和键盘）](https://www.youtube.com/watch?v=TFWhoT9B1XU)
- [在 T-Display P4 上体验 MeshOS](https://www.youtube.com/watch?v=Whhc6ferQ7o)

## 主要特性

**T-Display-P4 主板：**
- ESP32-P4：16 MB Flash，高性能处理器
- ESP32-C6-MINI-1U：4 MB PSRAM，Wi-Fi 6 + 蓝牙 5.3（SDIO 接口）
- 4.05" MIPI TFT（540×1168，HI8561）或 4.1" MIPI AMOLED（568×1232，RM69A10），10 点电容触控
- OV2710 MIPI 摄像头，ICM20948 六轴 IMU
- ES8311 音频编解码器 + NS4150B 功放 + 麦克风
- 可选 SX1262（HPD16A）或 LR2021 LoRa 模块，L76K GPS，PCF8563 RTC
- AW86224AFCR 线性振动马达，BQ27220 电量监测，LGS4056H 充电管理
- XL9535 IO 扩展器

**T-Display-P4-Keyboard 扩展板（可选）：**
- TCA8418 键盘驱动，XL9555 IO 扩展
- T-MixRF 无线模块：CC1101 + NRF24L01 + ST25R3916 NFC

## 产品参数

| 组件 | 描述 |
| :--: | :--: |
| MCU | ESP32-P4 |
| Flash | 16MB |
| 协处理器 | ESP32-C6-MINI-1U（4MB PSRAM） |
| 屏幕（TFT版） | 4.05 英寸 MIPI TFT (540×1168)，HI8561 |
| 屏幕（AMOLED版） | 4.1 英寸 MIPI AMOLED (568×1232)，RM69A10 |
| 触摸 | GT9895 / 兼容触控芯片，10 点电容触控 |
| 摄像头 | OV2710 (MIPI) |
| IMU | ICM20948 (I²C) |
| LoRa | SX1262（HPD16A）或 LR2021 可选模块（SPI） |
| GPS | L76K (UART) |
| RTC | PCF8563 (I²C) |
| 音频 | ES8311 + NS4150B + 麦克风 |
| 振动 | AW86224AFCR (I²C) |
| 充电 | LGS4056H（支持 NTC 温度检测） |
| 电量监测 | BQ27220 (I²C) |
| IO 扩展 | XL9535 (I²C) |
| 无线 | Wi-Fi 6 + 蓝牙 5.3（通过 ESP32-C6） |
| USB | 2 × USB-C（右侧 `P4.U` 用于数据 / 烧录，左侧用于充电 / 供电） |

## 引脚图

**AMOLED 版本**

<img src="/products/t-display-series/t-display-p4/index/image/t-display-p4-amoled.jpg" alt="T-Display-P4 AMOLED 引脚图" width=100%>

**TFT 版本**

<img src="/products/t-display-series/t-display-p4/index/image/t-display-p4-tft.jpg" alt="T-Display-P4 TFT 引脚图" width=100%>

### 引脚映射

以下映射适用于搭载 ESP32-C6 的 V1 主板。V2 改用 ESP32-C5，I2C 和 XL9535 的引脚分配也有变化。空白单元格表示该信号由另一器件连接。

#### I/O 扩展器

| XL9535   | SDA   | SCL   | INT   |
| :------: | :---: | :---: | :---: |
| ESP32-P4 | GPIO7 | GPIO8 | GPIO5 |

#### ESP32-C6 协处理器（SDIO）

| ESP32-C6 | D0     | D1     | D2     | D3     | CLK    | CMD    | WAKE        | EN          |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :---------: | :---------: |
| ESP32-P4 | GPIO14 | GPIO15 | GPIO16 | GPIO17 | GPIO18 | GPIO19 |             |             |
| XL9535   |        |        |        |        |        |        | XL9535-IO13 | XL9535-IO14 |

#### 显示屏

| Display  | BL     | RST         |
| :------: | :----: | :---------: |
| ESP32-P4 | GPIO51 |             |
| XL9535   |        | XL9535-IO02 |

仅 TFT 版本使用 GPIO51 控制背光。

#### 触摸

| Touch    | SDA   | SCL   | RST         | INT         |
| :------: | :---: | :---: | :---------: | :---------: |
| ESP32-P4 | GPIO7 | GPIO8 |             |             |
| XL9535   |       |       | XL9535-IO03 | XL9535-IO04 |

#### 摄像头

| OV2710   | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-P4 | GPIO20 | GPIO21 |

#### LoRa

| SX1262 / LR2021 | CS     | BUSY  | SCLK  | MOSI  | MISO  | RST         | DIO1        |
| :-------------: | :----: | :---: | :---: | :---: | :---: | :---------: | :---------: |
| ESP32-P4        | GPIO24 | GPIO6 | GPIO2 | GPIO3 | GPIO4 |             |             |
| XL9535          |        |       |       |       |       | XL9535-IO16 | XL9535-IO17 |

#### GNSS

| L76K     | TX     | RX     | WAKE        |
| :------: | :----: | :----: | :---------: |
| ESP32-P4 | GPIO22 | GPIO23 |             |
| XL9535   |        |        | XL9535-IO11 |

#### 音频

| ES8311   | SDA    | SCL    | ADC    | DAC    | BCLK   | MCLK   | LRCK  | Power EN    |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :---: | :---------: |
| ESP32-P4 | GPIO20 | GPIO21 | GPIO11 | GPIO10 | GPIO12 | GPIO13 | GPIO9 |             |
| XL9535   |        |        |        |        |        |        |       | XL9535-IO06 |

#### 惯性传感器

| ICM20948 | SDA    | SCL    | INT         |
| :------: | :----: | :----: | :---------: |
| ESP32-P4 | GPIO20 | GPIO21 |             |
| XL9535   |        |        | XL9535-IO07 |

#### 振动马达驱动器

| AW86224  | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-P4 | GPIO20 | GPIO21 |

#### 实时时钟

| PCF8563  | SDA   | SCL   | INT         |
| :------: | :---: | :---: | :---------: |
| ESP32-P4 | GPIO7 | GPIO8 |             |
| XL9535   |       |       | XL9535-IO12 |

#### 电量计

| BQ27220  | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-P4 | GPIO7 | GPIO8 |

XL9535、触摸控制器、RTC 和电量计共用 GPIO7（SDA）和 GPIO8（SCL）。摄像头、ES8311、ICM20948 和 AW86224 共用 GPIO20（SDA）和 GPIO21（SCL）。

#### TF 卡（SDIO）

| TF       | D0     | D1     | D2     | D3     | CLK    | CMD    | Power EN    |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :---------: |
| ESP32-P4 | GPIO39 | GPIO40 | GPIO41 | GPIO42 | GPIO43 | GPIO44 |             |
| XL9535   |        |        |        |        |        |        | XL9535-IO15 |

TF 卡的电源使能信号为**低电平有效**。

#### 以太网（RMII）

| IP101    | REF_CLK | MDC    | MDIO   | TX_EN  | TXD0   | TXD1   | CRS_DV | RXD0   | RXD1   | ETH_RST     |
| :------: | :-----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :---------: |
| ESP32-P4 | GPIO50  | GPIO31 | GPIO52 | GPIO49 | GPIO34 | GPIO35 | GPIO28 | GPIO29 | GPIO30 |             |
| XL9535   |         |        |        |        |        |        |        |        |        | XL9535-IO05 |

T-Display-P4 有 AMOLED、TFT 两个版本。LR2021 版本新增 `MMCX 2` 用于 2.4 GHz LoRa，`MMCX 1` 用于 400–520 MHz 和 830–945 MHz 频段。引脚定义还请参考 [t_display_p4_config.h](https://github.com/Xinyuan-LilyGO/lilygo_device_driver/blob/main/src/device/t_display_p4/config.h) 与 [t_display_p4_keyboard_config.h](https://github.com/Xinyuan-LilyGO/lilygo_device_driver/blob/main/src/device/t_display_p4/keyboard_expansion_config.h)。

## 尺寸图

## 包装清单

> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

* [T-Display P4 V1.0 原理图（4.05 英寸 TFT）](/products/t-display-series/t-display-p4/index/hardware/T-Display-P4_V1.0-H0405S002T002-V0_202601061148.pdf)
* [T-Display P4 V1.0 原理图（4.1 英寸 AMOLED）](/products/t-display-series/t-display-p4/index/hardware/T-Display-P4_V1.0-H0410S001AMT001-V0_202601061148.pdf)

## 数据手册

* [ESP32-P4 数据手册](/datasheet/esp32-p4_datasheet_en.pdf)
* [ESP32-C6-MINI-1U 数据手册](/datasheet/esp32-c6-mini-1_mini-1u_datasheet_en.pdf)
* [SX1261/SX1262 数据手册](/datasheet/DS_SX1261-2_V2_1.pdf)
* [ES8311 数据手册](/datasheet/ES8311.pdf)
* [ICM20948 数据手册](/datasheet/ICM20948.pdf)
* [BQ27220 数据手册](/datasheet/bq27220_en.pdf)
* [L76K 数据手册](/datasheet/L76KB-A58.pdf)
* [PCF8563 数据手册](/datasheet/PCF8563.pdf)

## 软件开发

* [T-Display-P4 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Display-P4)

### 依赖库

* [lvgl 8.3.9](https://github.com/lvgl/lvgl)
* [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)
* [SensorLib](https://github.com/lewisxhe/SensorsLib)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)

## 常见问题

* **Q. 看了教程还是不会搭建编程环境怎么办？**  
  A. 参考 [LilyGo-Document](https://github.com/Xinyuan-LilyGO/LilyGo-Document) 文档说明来搭建。

* **Q. 为什么板子一直烧录失败？**  
  A. 请按住 "BOOT" 按键重新下载程序。

* **Q. 使用出厂固件时找不到 GPS 定位？**  
  A. 确保设备在室外或信号良好处测试，并烧录最新固件。

* **Q. 关机无法充电或续航严重缩水？**  
  A. 出厂固件最多使用 3-5 小时，未加入睡眠功能。可参考[当前深度睡眠固件目录](https://github.com/Xinyuan-LilyGO/T-Display-P4/tree/main/firmware/sleep)进行核对。

* **Q. OLED 屏幕出现波浪纹？**  
  A. 若低电量时波纹更明显，基本与电池相关；若电量充足仍出现，需检查屏幕供电回路。

* **Q. 屏幕上出现很多 `init fail` 初始化失败提示？**  
  A. 通常是侧边 QWIIC / 扩展接口连接器或键盘子板没有插好导致外设初始化失败。请先断电，检查连接器是否完全插入、是否偏斜、Pogo Pin 是否对准插座孔、针脚是否弯曲或松动，再重新上电测试。

  <img src="/products/t-display-series/t-display-p4/index/image/t-display-p4-qwiic-connector.png" alt="T-Display P4 QWIIC 连接器检查位置" width=100%>

* **Q. 使用外置 LoRa 天线时需要注意什么？**  
  A. 切换到外置天线前，必须先连接适用于所选频段的天线。**MMCX 1** 用于 400–520 MHz 或 830–945 MHz；LR2021 版本的 **MMCX 2** 用于 2.4 GHz LoRa。不要在未连接天线的情况下发射，否则可能损坏 LoRa 射频模块。

* **Q. 两个 USB-C 端口都能烧录固件吗？**  
  A. 不能。右侧 `P4.U` 端口用于数据传输和固件烧录；左侧 USB-C 仅用于充电 / 供电。使用串口终端程序连接 `P4.U` 时，请关闭 RTS / 硬件流控。

* **Q. 键盘测试应用中按键输出不对？**  
  A. 已知反馈：`Shift + h` 应输出逗号 `,`，但部分键盘测试应用版本会输出撇号 `'`，且 `'` 键位置异常。请更新到后续修正版本的键盘测试固件或应用。

* **Q. ESP32-C6 无法连接 Wi-Fi？**  
  A. 请先按照快速开始中的 C6 烧录流程更新 ESP32-C6 协处理器固件，再将 ESP32-P4 主控刷回出厂固件或正常应用固件。如果最新固件仍无法连接 Wi-Fi，请记录 C6 固件版本、P4 固件版本和连接日志反馈。

* **Q. 电量显示不准？**  
  A. 在固件中设置 `set_design_capacity` 参数为 1000mAh，然后完成满电→自然放电至关机→再充满电的循环，电量芯片会自动校准。

* **Q. ESP-IDF 构建时报 `LimitOverrunError`？**  
  A. 这是 ESP-IDF v5.4~v5.5 的已知 bug，修改 `esp-idf-v5.x\tools\idf_py_actions\tools.py` 第 351 行，将 `limit=1024 * 256` 改为 `limit=1024 * 512`。

## 功耗测试

| 模式 | 电流 |
| :-- | :-- |
| Deep Sleep | 平均 1.2mA |

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-Display-P4_V1.0 | 2025-06-13 | 初始版本 |
| T-Display-P4-Keyboard_V1.0 | 2025-09-12 | 键盘扩展板初始版本 |
