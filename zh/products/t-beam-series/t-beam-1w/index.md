---
title: LILYGO T-Beam 1W
show_source: false
tags: LoRa, GPS, ESP32-S3, OLED, AXP2101
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-beam-1w" />
<SkuBadge sku="H768-01" />
<SkuBadge sku="H768" />
<SkuBadge sku="H768-04" />
<SkuBadge sku="H768-03" />
<SkuBadge sku="H768-02" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-beam-series/t-beam-1w/index/image/t-beam-1w-1.jpg', alt: 'T-Beam 1W 正面图' },
  { src: '/products/t-beam-series/t-beam-1w/index/image/t-beam-1w-2.jpg', alt: 'T-Beam 1W 实物图' },
  { src: '/products/t-beam-series/t-beam-1w/index/image/t-beam-1w-pin.jpg', alt: 'T-Beam 1W 引脚图' }
]" />

## 概述

T-Beam-1W 是一款集成了 **ESP32-S3** 双核处理器、**LoRa SX1262** 模块、**GPS L76K** 定位模块、**SH1106 OLED 屏幕**和 **AXP2101 电源管理芯片**的高性能物联网开发板。板载 TF 卡槽、QWIIC 接口、外部天线接口，支持 Wi-Fi、蓝牙 5.0 和 LoRa 通信，适用于远距离通信、定位追踪、环境监测等应用场景。

> **使用须知：**
> 1. 本板不对外接 7.4V 电池充电，仅由电池供电。
> 2. 发射前务必连接天线，否则易损坏 RF 模块。
> 3. 引脚表中标有 \* 的 GPIO 已连接内部模块，无法复用。
> 4. 本板上 RF 模块最大输出功率为 32dBm。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。


### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO
1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 并安装 "PlatformIO IDE" 扩展，安装后重启。
2. 从 GitHub 下载 [LilyGo-LoRa-Series 项目代码](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series)，在 VS Code 中打开。
3. 在 `platformio.ini` 中取消注释选择所需示例，点击 (✔) 编译，连接设备后点击 (→) 烧录。

### Arduino
1. 安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)。
2. 将 `lib` 目录中的所有文件夹复制到 Arduino 库目录（`~/Documents/Arduino/libraries`）。
3. 在"工具"菜单中选择正确的设置，如下表所示。

| Arduino IDE 设置 | 值 |
| :-----: | :---: |
| Board | **ESP32S3 Dev Module** |
| Upload Speed | 921600 |
| USB CDC On Boot | Enabled |
| CPU Frequency | 240MHz (WiFi) |
| Flash Mode | QIO 80MHz |
| Flash Size | **16MB (128Mb)** |
| Core Debug Level | None |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

4. 在 `utilities.h` 中取消对应型号（`T_BEAM_1W`）的注释。
5. 选择正确的端口，上传程序。

### 开发平台
1. [Platform IO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [VS Code](https://code.visualstudio.com/)


## 相关视频

- [T-Beam 1W 版本介绍](https://www.youtube.com/watch?v=MM8kIs7dl1o)

## 主要特性

- ESP32-S3FN8：16 MB Flash，8 MB OPI PSRAM，Wi-Fi + 蓝牙 5.0
- SX1262 LoRa（830~945MHz），最大输出功率 32dBm
- L76K 多星座 GPS 定位
- 1.3 英寸 SH1106 OLED（128×64）
- AXP2101 电源管理，7.4V 双节电池供电
- TF 卡扩展，QWIIC 接口，风扇控制

## 产品参数

<img src="/products/t-beam-series/t-beam-1w/index/image/t-beam-1w-info-zh.jpg" alt="T-Beam 1W 概述图" width=100%>

| 组件 | 规格 |
| :--: | :--: |
| MCU | ESP32-S3FN8，双核 LX7，240MHz |
| Flash | 16MB |
| PSRAM | 8MB (OPI) |
| 无线 | Wi-Fi 2.4GHz + 蓝牙 5.0 |
| LoRa | SX1262（830~945MHz），最大 32dBm |
| GPS | L76K 多星座定位 |
| 屏幕 | 1.3 英寸 SH1106 OLED（128×64） |
| 电源管理 | AXP2101 |
| 存储 | TF 卡扩展 |
| 接口 | QWIIC、TF 卡槽、USB Type-C |
| 按键 | BOOT + RESET + 自定义 + 电源键 |
| 尺寸 | 133 × 43 × 27mm |

### 电气参数

| 参数 | 值 |
| :-- | :-- |
| USB-C 输入电压 | 3.9V ~ 6V |
| 充电功能 | 不支持 |
| 电池电压 | 7.4V |

> 建议电池放电能力 ≥ 2A，否则高功率发射时可能触发保护。

## 引脚图

<img src="/products/t-beam-series/t-beam-1w/index/image/t-beam-1w-pin.jpg" alt="T-Beam 1W 引脚图" width=100%>

### 引脚映射

#### QWIIC (UART1)

| QWIIC    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

仅 UART1 的 TX 和 RX 标为可用，其余信号已连接板载外设。

#### OLED 屏幕

| SH1106   | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO8 | GPIO9 |

#### TF 卡

| microSD  | MOSI   | MISO   | SCK    | CS     |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO11 | GPIO12 | GPIO13 | GPIO10 |

#### GNSS

| L76K     | ESP TX | ESP RX | PPS   | WAKE   |
| :------: | :----: | :----: | :---: | :----: |
| ESP32-S3 | GPIO6  | GPIO5  | GPIO7 | GPIO16 |

#### LoRa

| SX1262   | MOSI   | MISO   | SCK    | RST   | DIO1  | CS     | LDO EN | CTRL   | BUSY   |
| :------: | :----: | :----: | :----: | :---: | :---: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO11 | GPIO12 | GPIO13 | GPIO3 | GPIO1 | GPIO15 | GPIO40 | GPIO21 | GPIO38 |

TF 卡和 SX1262 共用 SPI 总线。V1.0、V1.1 原理图和示例均使用 **MISO = GPIO12、SCK = GPIO13**。上图将这两脚标反。

将 LDO EN **拉高**以开启射频模块。CTRL 控制内部 LNA，接收时**拉高**，发送或休眠时**拉低**。

#### 按键

| Button   | BOOT  | User   |
| :------: | :---: | :----: |
| ESP32-S3 | GPIO0 | GPIO17 |

BOOT 用于进入下载模式，也可自定义。RST 用于复位，长按 PWR 6 秒关机。

#### 板载 LED

| LED      | User   |
| :------: | :----: |
| ESP32-S3 | GPIO18 |

PPS 灯随 GPS 脉冲闪烁，USB 灯在接入 USB 时亮起。

#### 温度检测

| NTC      | ADC    |
| :------: | :----: |
| ESP32-S3 | GPIO14 |

#### 电池检测

| Battery  | ADC   |
| :------: | :---: |
| ESP32-S3 | GPIO4 |

V1.0 和 V1.1 原理图将 GPIO4 接到电池采样电路，示例也将其用作 ADC。上图将 GPIO4 标为 AXP2101 IRQ，请按实物版本核对。

#### 风扇

| Fan      | CTRL   |
| :------: | :----: |
| ESP32-S3 | GPIO41 |

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

<img src="/products/t-beam-series/t-beam-1w/index/image/t-beam-1w-dimensions.jpg" alt="T-Beam 1W 尺寸图" width="100%" />

## 包装清单

- 1 × T-Beam 1W
- 1 × 868 MHz 天线
- 2 × 排针


![包装清单图片 1](/products/t-beam-series/t-beam-1w/index/image/package-contents-1.jpg)

![包装清单图片 2](/products/t-beam-series/t-beam-1w/index/image/package-contents-2.jpg)

## 原理图

* [T-Beam-1W V1.0 原理图](/products/t-beam-series/t-beam-1w/index/hardware/T-Beam_1W_V1.0.pdf)

## 数据手册

* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)
* [AXP2101 Datasheet](/datasheet/AXP2101_Datasheet_V1.4_en.pdf)
* [L76K Datasheet](/datasheet/L76KB-A58.pdf)

## 软件开发

* [LilyGo-LoRa-Series GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGo-LoRa-Series)

### 依赖库

* [RadioLib](https://github.com/jgromes/RadioLib)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)

## 常见问题

* **Q. 为什么烧录时 USB 设备不停闪烁？**<br>
  A. 请检查是否选择了正确的开发板型号，并确保 `utilities.h` 中 `T_BEAM_1W` 宏定义已打开。

* **Q. 为什么 LoRa 发送距离很近？**<br>
  A. 请确认天线已连接，且 RF Switch 切换正确，输出功率设置合理。

* **Q. 电池供电时为何无法开机？**<br>
  A. 请检查电池电压是否在 7.4V 左右，电池放电能力是否 ≥ 2A。

* **Q. GPS 定位慢或无信号？**<br>
  A. 请确保在室外空旷环境使用，并检查天线连接。


## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-Beam-1W_V1.0 | 2024-06-15 | 初始版本 |
| T-Beam-1W_V1.1 | 2024-08-22 | 优化电源电路，增加风扇控制 |


## RF 参数说明

| 频段 | 模块型号 | 频率范围 | 最大输出功率 | 调制方式 |
| :-- | :-- | :-- | :-- | :-- |
| 868/915MHz | SX1262 (XY16P35) | 830~950MHz | 32dBm | LoRa/FSK/GMSK |
| 433MHz | SX1262 (XY16P354) | 400~520MHz | 32dBm | LoRa/FSK/GMSK |

> **重要：** 发射前务必连接天线；建议 PA 稳定时间 > 800µs；发射前需提前切换 RF Switch 至 TX 通道，否则可能损坏 PA。
