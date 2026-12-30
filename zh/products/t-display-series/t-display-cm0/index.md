---
title: T-Display-CM0
show_source: false
tags: CM0, Cortex-A53, Linux, Raspberry Pi OS, AMOLED, Touch, Camera, LoRa
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-cm0?variant=53783789830325" />
<SkuBadge sku="K280" />

<!-- 官方购买链接公布后添加 ShopLink。 -->

<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-1.jpg', alt: 'T-Display-CM0 正面' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-2.jpg', alt: 'T-Display-CM0 背面' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-3.jpg', alt: 'T-Display-CM0 键盘拓展触点和 TF 卡槽' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-4.jpg', alt: 'T-Display-CM0 以太网、HDMI 接口及控制按键' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-5.jpg', alt: 'T-Display-CM0 摄像头向上翻转后的正面' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-6.jpg', alt: 'T-Display-CM0 摄像头向上翻转后的背面' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-7.jpg', alt: 'T-Display-CM0 正反面斜视图' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-8.jpg', alt: 'T-Display-CM0 安装外置天线后的正面' },
  { src: '/products/t-display-series/t-display-cm0/index/image/t-display-cm0-9.jpg', alt: 'T-Display-CM0 安装外置天线后的背面' },
]" />

## 概述

T-Display-CM0 是一款基于 **Raspberry Pi Compute Module 0 (CM0)** 的手持 Linux 开发终端，核心模块采用 **1 GHz 四核 64 位 Arm Cortex-A53 处理器**和 **512 MB LPDDR2 内存**。设备集成 **4.1 英寸 AMOLED 触摸屏**（568 × 1232，RM69A10 MIPI DSI）和 **GT9895 电容触摸控制器**，支持 **180° 旋转的 IMX219-AF 摄像头**和音频功能，全系标配 **LR2021 LoRa**。设备提供以太网、HDMI、USB 和拓展接口，适用于桌面使用、摄像头应用及联网硬件项目。

操作系统基于 **Raspberry Pi OS**，配备**定制桌面环境**。出厂固件的相关软件统一维护在 [LILYGO-UI](https://github.com/LILYGO-UI)。详细的使用文档和开发文档将陆续更新至 [LILYGO UI 文档站](https://lilygo-ui.github.io/zh/)。内核驱动和设备树叠加层（Device Tree Overlay）维护在 [lilygo-linux-dtoverlays 的 T-DisplayCM0 目录](https://github.com/Xinyuan-LilyGO/lilygo-linux-dtoverlays/tree/master/boards/T-DisplayCM0)。键盘、电池、GNSS 和 LTE-M 功能取决于实际安装的拓展模块。

可拆卸键盘模块的独立说明见 [T-Display 键盘拓展](../t-display-keyboard-expansion/)，其中整理了 CM0 接口定义、键盘控制器、电池管理器件和主板相关注意事项。

## 快速开始

<ProductFirmwareFlasher />

### 天线安装

请手持设备并使屏幕朝向自己，按照下图连接天线：

- Wi-Fi 和蓝牙使用机身内部预装的 FPC 天线，无需额外操作。
- LoRa 天线连接到左侧的 **MMCX** 接口。
- 顶部的 **MMCX** 接口为预留接口，请保持空置，不要连接天线。

<img src="/products/t-display-series/t-display-cm0/index/image/t-display-cm0-antenna-assembly.png" alt="T-Display-CM0 天线安装示意图" width=100%>

### 开机

1. 通过任意一个 Type-C 接口接入 5 V 电源。
2. 按住 **POWER** 按键约 **1 秒**，启动设备。

### 电源指示灯

按下电源键后，红色电源指示灯应亮起；设备关机后指示灯熄灭。若开机后屏幕没有反应，请先查看红色电源指示灯是否亮起，并确认 Type-C 电源连接正常。

<img src="/products/t-display-series/t-display-cm0/index/image/t-display-cm0-power-indicator.png" alt="T-Display-CM0 红色电源指示灯位置和状态" width=100%>

固件烧录、应用使用和开发说明请参阅 [LILYGO UI 文档站](https://lilygo-ui.github.io/zh/)。
### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->


## 相关视频

<!-- 官方产品视频和教程视频公布后补充。 -->

## 主要特性

- Raspberry Pi Compute Module 0 (CM0)：1 GHz 四核 64 位 Arm Cortex-A53，512 MB LPDDR2
- 基于 Raspberry Pi OS 的操作系统，配备定制桌面环境
- LILYGO-UI 出厂固件软件，提供 Linux 内核驱动和设备树叠加层源码
- 2.4 GHz 频段 802.11 b/g/n 无线局域网（Wireless LAN）
- 蓝牙 4.2 标准，支持低功耗模式（Bluetooth Low Energy，BLE）
- 4.1 英寸 AMOLED 屏幕，568 × 1232 分辨率，RM69A10 MIPI DSI 接口
- GT9895 电容式多点触摸
- IMX219-AF 摄像头模块，支持 180° 旋转，采用 MIPI CSI-2 接口
- ES8390 I2S 音频编解码器
- 全系标配 LR2021 LoRa 无线模块，采用 SPI 接口
- QMI8658B IMU 和 RTC 接口，以及通过键盘拓展模块提供的充电和电池接口
- 以太网、最高 1080p 30 FPS 的 HDMI 输出、USB Type-A、Type-C 和 TF 卡槽
- 3 × 8 键盘拓展触点、QWIIC 4 针、Grove 4 针接口及两路 I2C 总线
- 支持键盘、电池、GNSS 和 LTE-M 拓展

## 产品参数

| 参数 | 值 |
| :------: | :------: |
| 平台 | Raspberry Pi Compute Module 0 (CM0) |
| CPU | 1 GHz 四核 64 位 Arm Cortex-A53 |
| 内存 | 512 MB LPDDR2 |
| 存储 | 标配 16 GB TF（microSD）卡，出厂时已装入设备。CM0 Lite 无板载 eMMC。 |
| 操作系统 | 基于 Raspberry Pi OS，配备定制桌面环境；出厂固件相关软件由 LILYGO-UI 维护 |
| 显示屏 | 4.1 英寸 AMOLED，568 × 1232，RM69A10，MIPI DSI |
| 触摸 | Goodix GT9895，I2C，地址 `0x5D` |
| 摄像头 | IMX219-AF，MIPI CSI-2，支持 180° 旋转 |
| 音频 | ES8390，I2S；I2C 控制地址 `0x11` |
| LoRa | LR2021，SPI，全系标配 |
| IMU | QMI8658B，I2C 地址 `0x6A` |
| RTC | RX8130CE，I2C 地址 `0x32` |
| 充电管理 | 键盘拓展模块上的 BQ25896，I2C 地址 `0x6B` |
| 电池电量计 | 键盘拓展模块上的 BQ27220，I2C 地址 `0x55` |
| I/O 扩展器 | XL9555，I2C 地址 `0x26` |
| 键盘拓展 | 键盘拓展模块上的 TCA8418 控制器，7 × 10 矩阵，I2C 地址 `0x34` |
| 视频输出 | HDMI，1080p 30 FPS |
| 有线网络 | 以太网 |
| 无线 | 2.4 GHz 频段，802.11 b/g/n 无线局域网（Wireless LAN） |
| 蓝牙 | 蓝牙 4.2 标准，支持低功耗模式（Bluetooth Low Energy，BLE） |
| USB | Type-A；两个 Type-C 接口均支持 5 V 输入 |
| 拓展接口 | 3 × 8 键盘触点、QWIIC 4 针、Grove 4 针、背部排针接口 |
| 外壳尺寸 | 110 × 58 × 30 mm（长 × 宽 × 高），以所提供的尺寸图为依据 |

<!-- 补充已确认的重量和外包装尺寸。 -->

BQ25896 充电芯片、BQ27220 电池电量计和 TCA8418 键盘控制器由键盘拓展模块提供，CM0 载板上未搭载这些器件。

## 引脚图

<img src="/products/t-display-series/t-display-cm0/index/image/t-display-cm0-pin.jpg" alt="T-Display-CM0 外设引脚图" width=100%>

<img src="/products/t-display-series/t-display-cm0/index/image/t-display-cm0-expansion.jpg" alt="T-Display-CM0 背部接口、键盘触点及拓展信号" width=100%>

### 引脚映射

CM0 的引脚以 GPIO 编号或 CM0 信号名表示。XL9535 扩展器使用 Pxx 端口编号，例如 P11 表示端口 1 的第 1 位。空白单元格表示该信号由另一器件连接。

#### 显示屏

| RM69A10 | DSI Data 0         | DSI Data 1         | DSI Clock        | RESET | Power EN |
| :-----: | :----------------: | :----------------: | :--------------: | :---: | :------: |
| CM0     | CM0_MIPI DSI DATA0 | CM0_MIPI DSI DATA1 | CM0_MIPI DSI CLK |       |          |
| XL9535  |                    |                    |                  | P11   | P07      |

#### 触摸

| GT9895 | SDA      | SCL      | INT    | RESET |
| :----: | :------: | :------: | :----: | :---: |
| CM0    | CM0_SDA0 | CM0_SCL0 | GPIO13 |       |
| XL9535 |          |          |        | P10   |

#### 音频

| ES8390 | PCM_CLK | PCM_FS | PCM_DIN | PCM_DOUT | AUDIO_MCLK | Power EN |
| :----: | :-----: | :----: | :-----: | :------: | :--------: | :------: |
| CM0    | GPIO18  | GPIO19 | GPIO20  | GPIO21   | GPIO6      |          |
| XL9535 |         |        |         |          |            | P12      |

#### LoRa

| LR2021 | SCK    | MOSI   | MISO  | CS    | RESET | INT    | BUSY   | Power EN |
| :----: | :----: | :----: | :---: | :---: | :---: | :----: | :----: | :------: |
| CM0    | GPIO11 | GPIO10 | GPIO9 | GPIO8 | GPIO7 | GPIO25 | GPIO24 |          |
| XL9535 |        |        |       |       |       |        |        | P15      |

#### 摄像头

| IMX219-AF | CSI Lane 0          | CSI Lane 1          | CSI Clock          | SDA     | SCL     | RESET | Power EN |
| :-------: | :-----------------: | :-----------------: | :----------------: | :-----: | :-----: | :---: | :------: |
| CM0       | CM0_MIPI CSI Lane 0 | CM0_MIPI CSI Lane 1 | CM0_MIPI CSI Clock | CM0_SDA | CM0_SCL |       |          |
| XL9535    |                     |                     |                    |         |         | P13   | P14      |

#### I2C1 器件

BQ25896、BQ27220 和 TCA8418 位于键盘拓展模块上，仅在连接该模块后可用。

| 器件                | I2C 地址 |
| :-----------------: | :------: |
| BQ25896 充电管理    | 0x6B     |
| BQ27220 电量计      | 0x55     |
| TCA8418 键盘控制器  | 0x34     |
| IMU                 | 0x68     |
| RX8130CE RTC        | 0x32     |
| XL9535 I/O 扩展器   | 0x27     |
| ES8390 音频编解码器 | 0x11     |

V0.3 主板原理图与引脚图均标出 XL9535（0x27）和 IMU（0x68）。产品参数表列出的是 XL9555（0x26）和 QMI8658B（0x6A）。请按实板型号核对地址。

#### USB 选择

| USB    | USB_SEL |
| :----: | :-----: |
| XL9535 | P06     |

#### 无线控制

| 无线控制 | WIFI_ON | BT_ON |
| :------: | :-----: | :---: |
| XL9535   | P16     | P17   |

#### 拓展接口

QWIIC 和 Grove 共用 SDA1 和 SCL1，但供电电压不同。下表按上方背面接口图从左至右排列。键盘拓展接口的 3 × 8 触点请按图示方向对接。

| 接口         | 1     | 2        | 3     | 4      | 5     |
| :----------: | :---: | :------: | :---: | :----: | :---: |
| QWIIC        | GND   | 3V3      | SDA1  | SCL1   |       |
| Grove        | GND   | 5V       | SDA1  | SCL1   |       |
| 背面排针上排 | TX    | CM0_SDA1 | SCL0  | GPIO27 | GND   |
| 背面排针下排 | RX    | CM0_SCL1 | SDA0  | GPIO4  | 3V3   |

## 尺寸图

<img src="/products/t-display-series/t-display-cm0/index/image/t-display-cm0-dimensions.jpg" alt="T-Display-CM0 外壳尺寸：长 110 mm、宽 58 mm、高 30 mm" width=100%>

## 包装清单

所提供的包装清单图展示 **1 × T-Display-CM0** 和 **1 × 天线**。随附模块和配件请以所选产品配置为准。

<img src="/products/t-display-series/t-display-cm0/index/image/t-display-cm0-packing-zh.jpg" alt="T-Display-CM0 包装清单：一台设备和一根天线" width=100%>

## 原理图

完整原理图包括以下三份 PDF：

- [T-DIsplay-CM0-V0.3-20260818.pdf（主板）](/products/t-display-series/t-display-cm0/index/hardware/T-DIsplay-CM0-V0.3-20260818.pdf)
- [T-DIsplay-CM0_SUB-V0.3-20260818.pdf（SUB 子板）](/products/t-display-series/t-display-cm0/index/hardware/T-DIsplay-CM0_SUB-V0.3-20260818.pdf)
- [T-DIsplay-CM0_FPC-V0.3-20260818.pdf（FPC）](/products/t-display-series/t-display-cm0/index/hardware/T-DIsplay-CM0_FPC-V0.3-20260818.pdf)

## 数据手册

- [CM0 + CM0-KIT 中文规格书](/datasheet/cm0-cm0-kit-specifications-zh.pdf)
- [LR20xx 数据手册（V2.2）](/datasheet/63293790.LR20xxDatasheet_V2_2.pdf)
- [H0410S001AMT001 4.1 英寸 AMOLED 规格书（568 × 1232，MIPI）](</datasheet/H0410S001AMT001 V0规格书4.1寸 568X1232 MIPI AMOLED.pdf>)
- [GT9895 触摸控制器（V1.1）](/datasheet/GT9895_Datasheet_V1.1.pdf)
- [IMX219PQH5 图像传感器](/datasheet/%5BTRULY%5DIMX219PQH5_4.0.0_DataSheet.pdf)
- [ES8390 音频编解码器](/datasheet/ES8390.pdf)
- [QMI8658B IMU](/datasheet/QMI8658B.pdf)
- [RX8130CE 实时时钟](/datasheet/RX8130CE_en.pdf)
- [XL9555 I/O 扩展器](/datasheet/xl9555.pdf)
- [GEK100 开关机控制芯片](/datasheet/GEK100.pdf)
- [BQ25896 充电管理（键盘拓展模块）](/datasheet/bq25896.pdf)
- [BQ27220 电池电量计（键盘拓展模块）](/datasheet/bq27220_en.pdf)
- [TCA8418 键盘控制器（键盘拓展模块）](/datasheet/tca8418.pdf)

## 软件开发

### 出厂固件相关软件

出厂固件的相关软件统一维护在 [LILYGO-UI](https://github.com/LILYGO-UI)，包括定制桌面环境、应用、公共库和构建工具。各项目的构建要求请参阅对应仓库的 README。

### 使用文档与开发文档

详细的使用文档和开发文档将陆续更新至 [LILYGO UI 文档站](https://lilygo-ui.github.io/zh/)。

### 内核驱动与设备树

板级支持、设备树叠加层、构建及安装说明位于 [lilygo-linux-dtoverlays 的 boards/T-DisplayCM0 目录](https://github.com/Xinyuan-LilyGO/lilygo-linux-dtoverlays/tree/master/boards/T-DisplayCM0)。该目录提供板级构建入口，可复用的外部内核驱动源码位于同一仓库的 `modules/` 目录。

编译内核模块时，需使用与目标设备运行内核匹配的源码或头文件及配置。具体构建参数和启动配置请参阅上述板级 README。

## 常见问题

* **Q. 出厂固件的软件和文档在哪里？**<br>
  A. 相关软件维护在 [LILYGO-UI](https://github.com/LILYGO-UI)。详细的使用文档和开发文档将陆续更新至 [LILYGO UI 文档站](https://lilygo-ui.github.io/zh/)。

* **Q. 驱动提示 `Invalid module format` 是什么原因？**<br>
  A. 内核模块与正在运行的内核不匹配。请根据目标内核版本及配置重新编译，并参阅 [T-DisplayCM0 内核驱动说明](https://github.com/Xinyuan-LILYGO/lilygo-linux-dtoverlays/tree/master/boards/T-DisplayCM0)。

* **Q. 每台设备都包含 LoRa、GNSS 和 LTE-M 吗？**<br>
  A. 所有 T-Display-CM0 均标配 LR2021 LoRa。GNSS、LTE-M、键盘和电池功能取决于实际安装的拓展模块。使用对应应用前，请核对所选硬件配置。

## 版本迭代

| 版本 | 日期 | 说明 |
| :------: | :------: | :------: |
| V0.3 硬件版本 | 2026-11-03 | 首次正式发售 |
