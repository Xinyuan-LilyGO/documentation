---
title: LILYGO T-PCIE SIM7600E
show_source: false
tags: SIM7600E, LTE, 4G, mini PCIe, GNSS
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/a-t-pcie?variant=51578309574837" />
<SkuBadge sku="H529" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-sim-series/sim7600e/index/image/sim7600e.jpg', alt: 'T-PCIE SIM7600E 正面图' },
  { src: '/products/t-sim-series/sim7600e/index/image/sim7600e-r.jpg', alt: 'T-PCIE SIM7600E 背面图' }
]" />

## 概述

T-PCIE SIM7600E 是一款基于 **SIM7600E** 芯片的 **mini PCIe 规格 LTE 调制解调器模块**，设计用于插入 [T-PCIE 主板](../index.md) 的 mPCIe 插槽。支持 LTE-FDD/LTE-TDD、HSPA+、GSM/GPRS/EDGE 多模无线通信，最大下行速率 10 Mbps，最大上行速率 5 Mbps。集成多星座 GNSS 定位、内置 TCP/IP/HTTP/HTTPS/FTP 协议栈，AT 命令与 SIM7600 系列兼容。

> 主板硬件细节（拨码开关、引脚映射、电气参数、按键、LED、天线）请参阅 [T-PCIE 主板页面](../index.md)。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher />

### 示例应用

| 示例 | PlatformIO/Arduino | ESP-IDF | 描述 |
| :--: | :----------------: | :-----: | :--: |
| [LilyGo-Modem-Series](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series) | ✓ | | AT 指令、MQTT、HTTP 示例 |

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台

1. [PlatformIO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [ESP-IDF](https://www.espressif.com/zh-hans/products/sdks/esp-idf)


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- SIM7600E LTE Cat-4 调制解调器，mini PCIe 接口
- LTE-FDD B1/B3/B5/B8/B20，GSM 900/1800 MHz
- 最大下行 10 Mbps / 上行 5 Mbps
- 集成多星座 GNSS 定位
- 内置 TCP/IP、HTTP/HTTPS、FTP/FTPS 协议栈
- USB 2.0 接口，支持 Windows/Linux/Android 驱动
- AT 命令与 SIM7600 系列兼容


## 产品参数

<!-- 待核对：请补充权威产品信息。 -->

## 引脚图
<img src="/products/t-sim-series/sim7600e/index/image/sim7600e-1.jpg" alt="SIM7600E 引脚图" width=100%>




### 接口说明

| 针脚 | 信号 | 说明 |
| :--: | :--: | :-- |
| 1 | MICP | 麦克风正极输入 |
| 3 | MICN | 麦克风负极输入 |
| 5 | SPK_P | 扬声器正极输出 |
| 7 | SPK_N | 扬声器负极输出 |
| 9 | GND | 地 |
| 11 | CTS_3.3V | UART 清除发送（3.3 V） |
| 13 | RTS_3.3V | UART 请求发送（3.3 V） |
| 15 | GND | 地 |

> 以上为图中标注的 mini PCIe 连接器局部针脚信号。与主控板的完整连接与 GPIO 分配取决于所搭配的主板，请参阅 [T-PCIE 主板文档](../t-pcie/)。

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单


> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

* [T-PCIE V1.2 原理图](/products/t-sim-series/t-pcie/index/hardware/T-PCIE-V1.2.pdf)
* [SIM7600X mini PCIe 原理图](/products/t-sim-series/sim7600e/index/hardware/T-SIM7600X-PCIE.pdf)

## 数据手册

* [SIM7600X Mini PCIe 规格书（含 SIM7600E-PCIE）](/datasheet/SIM7600X_Mini_PCIE_SPEC_201801.pdf)

## 软件开发

* [LilyGo-Modem-Series GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGo-Modem-Series)

### 依赖库

* [TinyGSM](https://github.com/vshymanskyy/TinyGSM)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)

## 常见问题

* **Q. SIM7600E 支持哪些地区的网络？**
  A. 覆盖欧洲、中东、非洲、韩国及泰国（LTE-FDD B1/B3/B5/B8/B20，GSM 900/1800 MHz）。

* **Q. SIM7600E 支持语音通话吗？**
  A. 仅限带有板载音频解码芯片的版本。发送 `AT+SIMCOMATI` 确认版本；若音频区域为空则不支持语音通话。

* **Q. 支持哪些 GPS 天线？**
  A. 使用 3.3 V 有源 GPS 天线（IPEX 一代接口），支持 2.5–5.5 V 供电的有源天线均可兼容。

* **Q. 主板相关问题（上传失败、SIM 卡检测、电源切换等）。**
  A. 请参阅 [T-PCIE 主板常见问题](../index.md#常见问题)。

## 版本迭代

| 版本 | 日期 | 说明 |
| :--: | :--: | :--- |
| T-PCIE V1.2 | — | 当前版本 |


## 调制解调器参数

| 参数 | 规格 |
| :--: | :--: |
| 模块型号 | SIM7600E |
| 封装规格 | mini PCIe |
| 标准 | LTE Cat-4 |
| LTE-FDD 频段 | B1/B3/B5/B8/B20 |
| GSM 频段 | 900 / 1800 MHz |
| 最大下行速率 | 10 Mbps |
| 最大上行速率 | 5 Mbps |
| 定位 | 多星座 GNSS |
| 接口 | UART、USB 2.0、GPIO |
| AT 命令 | 兼容 SIM7600 系列 |
| SIM 卡 | Nano SIM（通过主板卡槽） |

> **频段覆盖：** SIM7600E 覆盖欧洲、中东、非洲、韩国及泰国。其他地区请参考下方模块差异表或查阅规格书。



## 模块差异

| 型号 | GPS | 语音通话 | 短信 | 频段 |
| :--: | :-: | :------: | :--: | :--- |
| SIM7600E | ✅ | ✅ | ✅ | LTE-FDD: B1/B3/B5/B8/B20；GSM: 900/1800 MHz |

> 语音通话功能需要板载音频解码芯片。发送 `AT+SIMCOMATI` 可确认模块硬件版本。SIM7600 系列仅当 PCB 上音频解码区域（红色标注区）有芯片时才支持语音通话，若该区域为空则不支持。
