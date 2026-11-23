---
title: T-CAN485-C5
show_source: false
tags: ESP32-C5, CAN, RS485, 以太网, 工业设备
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-can485-c5" />

<ImageGallery :columns="3" :images="[
  { src: '/products/industrial-series/t-can485-c5/index/image/t-can485-c5-1.jpg', alt: 'T-CAN485-C5 正反面' },
  { src: '/products/industrial-series/t-can485-c5/index/image/t-can485-c5-2.jpg', alt: 'T-CAN485-C5 尺寸图' },
  { src: '/products/industrial-series/t-can485-c5/index/image/t-can485-c5-3.jpg', alt: 'T-CAN485-C5 侧视图' }
]" />

## 概述

T-CAN485-C5 是一款基于 ESP32-C5 的工业与嵌入式通信开发板，集成 CAN 和 RS485 通信接口、基于 W5500 的以太网、microSD 卡槽、USB-C、ADC 输入、光耦隔离数字输入及可编程 RGB LED。

## 快速开始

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

### 示例程序

- [板卡综合测试](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/general_test)
- [CAN 与 RS485](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/rs485_can)
- [以太网吞吐测试](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/ethernet_iperf)
- [microSD 卡](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/sd)
- [ADC 与数字输入](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/adc_digital_input)
- [RGB 灯](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/main/examples/ws2812)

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

<img src="/products/industrial-series/t-can485-c5/index/image/t-can485-c5-pin.jpg" alt="T-CAN485-C5 引脚图" width="100%" />

引脚映射依据板级配置文件 [config.h](https://github.com/Xinyuan-LilyGO/lilygo_device_driver/blob/main/src/device/t_can485_c5/config.h)。

### CAN

| SN65HVD251DR | TX | RX |
| :---: | :---: | :---: |
| ESP32-C5 | GPIO8 | GPIO9 |

### RS485

| MAX13487E | TX | RX |
| :---: | :---: | :---: |
| ESP32-C5 | GPIO0 | GPIO1 |

### 以太网与 microSD

| Device | MISO | MOSI | SCK | CS | INT | RESET |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| W5500 | GPIO2 | GPIO7 | GPIO6 | GPIO23 | GPIO27 | GPIO5 |
| microSD | GPIO2 | GPIO7 | GPIO6 | GPIO10 | | |

### 输入与 RGB 灯

| Device | Signal |
| :---: | :---: |
| ADC 输入 | GPIO4 |
| 光耦输入 | GPIO24 |
| WS2812B | GPIO3 |

## 尺寸图

<img src="/products/industrial-series/t-can485-c5/index/image/t-can485-c5-2.jpg" alt="T-CAN485-C5 尺寸图" width="100%" />

## 原理图

- [T-CAN485-C5 V1.0 原理图（PDF）](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/blob/main/project/T-CAN485-C5-V1.0.pdf)

## 数据手册

- [ESP32-C5-WROOM-1/1U](https://www.espressif.com/en/products/modules/esp32-c5-wroom-1)
- [SN65HVD251](https://www.ti.com/lit/ds/symlink/sn65hvd251.pdf)
- [MAX13487E](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/blob/main/docs/MAX13487E_Datasheet.pdf)
- [W5500](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/blob/main/docs/W5500_Datasheet.pdf)

## 软件开发

- [T-CAN485-C5 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-CAN485-C5)
- [LILYGO 设备驱动](https://github.com/Xinyuan-LilyGO/lilygo_device_driver)
- [预编译综合测试固件](https://github.com/Xinyuan-LilyGO/T-CAN485-C5/tree/main/firmware)

## 常见问题

**烧录失败？** 选择 ESP32-C5 目标芯片，开始上传时按住 **BOOT** 按键。

**缺少驱动组件？** 在仓库中运行 `git submodule update --init --recursive`。

> W5500 以太网接口不支持 PoE，请勿通过网线供电。

## 版本迭代

| 版本 | 日期 | 说明 |
| :---: | :---: | :--- |
| V1.0 | 2026-06-12 | 初始硬件版本 |
