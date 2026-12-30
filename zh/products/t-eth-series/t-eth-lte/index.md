---
title: LILYGO T-ETH LTE
show_source: false
tags: LTE, 4G, GPS, Ethernet, Shield
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-eth-elite-1?variant=44498205049013" />
<SkuBadge sku="H744-02" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-eth-series/t-eth-lte/index/image/t-eth-lte-1.jpg', alt: 'T-ETH LTE 正面图' },
  { src: '/products/t-eth-series/t-eth-lte/index/image/t-eth-lte-2.jpg', alt: 'T-ETH LTE 实物图' },
  { src: '/products/t-eth-series/t-eth-lte/index/image/t-eth-lte-3.jpg', alt: 'T-ETH LTE 引脚图' }
]" />

## 概述

LILYGO T-ETH ELITE-LTE Shield 是一款专为 T-ETH-Elite 主板设计的 4G 蜂窝网络扩展模块，集成 LTE 通信与 L76K 高精度 GPS 定位功能，支持在无网络覆盖区域实现远程数据传输。兼容 T-PCIE LTE 模块，提供 T-PCIE 模式（4.2V 供电）与官方 PCIE 模式（3.3V 供电），适用于工业设备远程监控、偏远地区数据传输、车载移动终端等场景。

**适用组合：** T-ETH-Elite 主板 + T-ETH-LTE 扩展板

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher />

### 示例应用

更多示例代码请参考 [GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGO-T-ETH-Series/tree/master)。

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台
1. [VS Code](https://code.visualstudio.com/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [Platform IO](https://platformio.org/)


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- 4G LTE 蜂窝通信，覆盖 Wi-Fi/以太网无法部署的区域
- L76K GPS 模块，精准地理位置追踪与时间同步
- 支持 T-PCIE 模式（4.2V）和官方 PCIE 模式（3.3V）
- 40-PIN GPIO 扩展（兼容树莓派）

## 产品参数

| 组件 | 描述 |
| :--: | :--: |
| 无线 | 4G LTE |
| GPS | L76K |
| 供电模式 | T-PCIE 4.2V / 官方 PCIE 3.3V |
| 接口 | 40-PIN GPIO（兼容树莓派） |
| 搭配主板 | T-ETH-Elite |

## 引脚图
<img src="/products/t-eth-series/t-eth-lte/index/image/t-eth-lte-3.jpg" alt="T-ETH LTE 引脚图" width=100%>



### 引脚映射



| 其他 | MODEM_RX | MODEM_TX | 3V3 | 5V | TX | RX | BOOT | DP | DN |
|  :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO4 | GPIO6 | — | — | GPIO2 | GPIO1 | GPIO0 | GPIO4 | GPIO5 |

| 电源/ADC | MODEM_DTR | MODEM_RI | MODEM_PWR |
|  :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO5 | GPIO1 | GPIO3 |

| I2C/Qwiic | QWIIC SDA | QWIIC SCL |
|  :------: | :----: | :----: |
| ESP32-S3 | — | — |

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单


> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

* [T-ETH-ELite-LTE-Shield](/products/t-eth-series/t-eth-lte/index/hardware/T-ETH-ELite-LTE-Shield.pdf)

## 数据手册

* [ESP32-S3 Datasheet](/datasheet/esp32-s3_datasheet_en.pdf)

## 软件开发

* [LilyGO-T-ETH-Series GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGO-T-ETH-Series/tree/master)

### 依赖库

* [AceButton](https://github.com/bxparks/AceButton)
* [Adafruit_NeoPixel](https://github.com/adafruit/Adafruit_NeoPixel)
* [Adafruit_BME280_Library](https://github.com/adafruit/Adafruit_BME280_Library)
* [ESPAsyncWebServer](https://github.com/me-no-dev/ESPAsyncWebServer)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)

## 常见问题

* **Q. T-ETH LTE Shield 必须配合 T-ETH-Elite 使用吗？**<br>
  A. 是的，该扩展板专为 T-ETH-Elite 主板设计，需要与主板组合使用。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :----------------: |
| T-ETH-ELite-LTE-Shield_V1.0 | — | 初始版本 |
