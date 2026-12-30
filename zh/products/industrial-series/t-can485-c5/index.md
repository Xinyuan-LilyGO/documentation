---
title: T-CAN485-C5
show_source: false
tags: ESP32-C5, CAN, RS485, 以太网, 工业设备
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-can485-c5" />
<SkuBadge sku="Q331-A" />

<ImageGallery :columns="3" :images="[
  { src: '/products/industrial-series/t-can485-c5/index/image/t-can485-c5-1.jpg', alt: 'T-CAN485-C5 正反面' },
  { src: '/products/industrial-series/t-can485-c5/index/image/t-can485-c5-2.jpg', alt: 'T-CAN485-C5 尺寸图' },
  { src: '/products/industrial-series/t-can485-c5/index/image/t-can485-c5-3.jpg', alt: 'T-CAN485-C5 侧视图' }
]" />

## 概述

T-CAN485-C5 是一款基于 ESP32-C5 的工业与嵌入式通信开发板，集成 CAN 和 RS485 通信接口、基于 W5500 的以太网、microSD 卡槽、USB-C、ADC 输入、光耦隔离数字输入及可编程 RGB LED。

## 快速开始

<ProductFirmwareFlasher />

### ESP-IDF

安装 [ESP-IDF 5.x](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c5/get-started/index.html)，然后连同驱动子模块克隆仓库：

```bash
git clone --recursive https://github.com/Xinyuan-LilyGO/T-CAN485-C5.git
cd T-CAN485-C5
idf.py set-target esp32c5
idf.py menuconfig
idf.py build
idf.py flash monitor
```

在 `menuconfig` 中通过 **Example Configuration > Select the example to build** 选择示例。

### 示例应用

- [板卡综合测试](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/general_test)
- [CAN 与 RS485](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/rs485_can)
- [以太网吞吐测试](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/ethernet_iperf)
- [microSD 卡](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/sd)
- [ADC 与数字输入](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/adc_digital_input)
- [RGB 灯](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/ws2812)

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- ESP32-C5 支持双频 Wi-Fi 6、蓝牙 5 LE 和 IEEE 802.15.4
- SN65HVD251DR CAN 收发器和 MAX13487E RS485 收发器
- W5500 SPI 以太网、microSD 存储、ADC 输入和光耦隔离数字输入
- WS2812B RGB 灯及 USB-C 编程接口

## 产品参数

| 参数 | 规格 |
| :---: | :---: |
| 主控 | ESP32-C5-WROOM-1U-N16R8 |
| Flash / PSRAM | 16 MB / 8 MB |
| 无线连接 | 2.4/5 GHz Wi-Fi 6、蓝牙 5 LE、IEEE 802.15.4 |
| CAN 收发器 | SN65HVD251DR（TWAI，最高 1 Mb/s） |
| RS485 收发器 | MAX13487E（UART） |
| 以太网 | W5500（SPI，不支持 PoE） |
| 存储 | microSD 卡槽（SPI） |
| 输入 | ADC 和光耦隔离数字输入 |
| 供电 | USB 5 V 或 DC 7-24 V（依据产品引脚图） |
| 尺寸 | 128 x 62 x 17 mm |

## 引脚图

<img src="/products/industrial-series/t-can485-c5/index/image/t-can485-c5-pin.jpg" alt="T-CAN485-C5 引脚图" width=100% />

### 引脚映射

#### CAN

| SN65HVD251DR | TX    | RX    |
| :----------: | :---: | :---: |
| ESP32-C5     | GPIO8 | GPIO9 |

#### RS485

| MAX13487E | TX    | RX    |
| :-------: | :---: | :---: |
| ESP32-C5  | GPIO0 | GPIO1 |

#### 以太网

| W5500    | MISO  | MOSI  | SCK   | CS     | INT    | RESET |
| :------: | :---: | :---: | :---: | :----: | :----: | :---: |
| ESP32-C5 | GPIO2 | GPIO7 | GPIO6 | GPIO23 | GPIO27 | GPIO5 |

#### microSD

| microSD  | MISO  | MOSI  | SCK   | CS     |
| :------: | :---: | :---: | :---: | :----: |
| ESP32-C5 | GPIO2 | GPIO7 | GPIO6 | GPIO10 |

W5500 和 microSD 共用 SPI 总线。V1.0 原理图将 W5500 的 CS 接到 GPIO23，microSD 的 CS 接到 **GPIO10**。上图将两者都标为 GPIO23。

#### 模拟输入

| ADC      | IN    |
| :------: | :---: |
| ESP32-C5 | GPIO4 |

#### 光耦隔离输入

| 光耦     | IN     |
| :------: | :----: |
| ESP32-C5 | GPIO24 |

#### RGB LED

| WS2812B  | DATA  |
| :------: | :---: |
| ESP32-C5 | GPIO3 |

#### QWIIC (UART)

| QWIIC    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-C5 | GPIO11 | GPIO12 |

#### 按键

| Button   | BOOT   |
| :------: | :----: |
| ESP32-C5 | GPIO28 |

## 尺寸图

<img src="/products/industrial-series/t-can485-c5/index/image/t-can485-c5-2.jpg" alt="T-CAN485-C5 尺寸图" width=100% />

## 包装清单
- 1 × T-CAN485-C5
- 1 × 天线

![包装清单图片 1](/products/industrial-series/t-can485-c5/index/image/package-contents-1.jpg)

## 原理图

- [T-CAN485-C5 V1.0 原理图（PDF）](/products/industrial-series/t-can485-c5/index/hardware/T-CAN485-C5-V1.0.pdf)

## 数据手册

- [ESP32-C5-WROOM-1/1U](/datasheet/esp32-c5-wroom-1_wroom-1u_datasheet_en.pdf)
- [SN65HVD251](/datasheet/sn65hvd251.pdf)
- [MAX13487E](/datasheet/MAX13487E_Datasheet.pdf)
- [W5500](/datasheet/W5500_Datasheet.pdf)

## 软件开发

- [T-CAN485-C5 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-CAN485-C5)
- [LILYGO 设备驱动](https://github.com/Xinyuan-LilyGO/lilygo_device_driver)
- [预编译综合测试固件](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/firmware)

## 常见问题

* **Q. 烧录失败怎么办？**<br>
  A. 选择 ESP32-C5 目标芯片，开始上传时按住 **BOOT** 按键。

* **Q. 缺少驱动组件怎么办？**<br>
  A. 在仓库中运行 `git submodule update --init --recursive`。

* **Q. W5500 以太网接口支持 PoE 吗？**<br>
  A. 不支持，请勿通过网线供电。

## 版本迭代

| 版本 | 日期 | 说明 |
| :---: | :---: | :--- |
| V1.0 | 2026-06-12 | 初始硬件版本 |
