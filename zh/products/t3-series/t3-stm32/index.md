---
title: LILYGO T3-STM32
show_source: false
tags: STM32WL55, LoRa, OLED, Low Power, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t3-stm32" />
<SkuBadge sku="Q443" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t3-series/t3-stm32/index/image/t3-stm32-1.jpg', alt: 'T3-STM32 正面图' },
  { src: '/products/t3-series/t3-stm32/index/image/t3-stm32-2.jpg', alt: 'T3-STM32 实物图' },
  { src: '/products/t3-series/t3-stm32/index/image/t3-stm32-3.jpg', alt: 'T3-STM32 引脚图' }
]" />

## 概述

LILYGO T3 STM32 是一款基于 STM32WL55CCU6 低功耗微控制器的多功能物联网开发板，集成 LoRa 远程通信模块，支持 433/868/915MHz 多频段，适配全球物联网应用场景。硬件配置包括 256KB Flash 与 64KB SRAM，搭载 SSD1315 驱动的 OLED 显示屏（I2C 接口）、TF 卡存储扩展（SPI）以及太阳能输入接口（4.4~6V），支持户外能源采集与低功耗运行。预留 QWIIC 生态连接器，便于传感器扩展，适用于远程监测、环境传感、LoRa 网关及太阳能供电设备等物联网终端。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t3-stm32" />

### 示例应用

| 示例 | 描述 |
| :-- | :-- |
| 1_led | 创建简单 LED 项目 |
| 2_jlink_rtt_print | 测试 J-Link 打印输出 |
| 3_sdcard | 测试 TF 卡读写 |
| 4_oled | 测试 OLED 屏幕 |
| 5_RF_test | AT Slave 模式，仅用于 RF 测试 |
| 6_SubGHz_TXRX | 使用 LoRa 调制的收发测试 |
| DeepSleep | 测试深度睡眠功耗 |
| PingPong | 移植 CubeMX SubGHz_Phy_PingPong 程序 |

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台

1. [STM32CubeIDE](https://www.st.com.cn/zh/development-tools/stm32cubeide.html#get-software)
2. [VS Code](https://code.visualstudio.com/)
3. [PlatformIO](https://platformio.org/)

### 下载工具准备

1. **STM32CubeProgrammer** — [ST 官方下载](https://www.st.com.cn/zh/development-tools/stm32cubeprog.html)
2. **J-Link** — [SEGGER 下载](https://www.segger.com/downloads/jlink/#J-LinkSoftwareAndDocumentationPack)
3. **ST-Link** — [ST 官方驱动](https://www.st.com/en/development-tools/stsw-link009.html)

> **注意**：JLink、STLink、STM32CubeProgrammer 三种下载器均需要安装对应驱动程序才能正常使用。


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- STM32WL55CCU6：双核 Cortex-M4 + Cortex-M0+，256KB Flash，64KB SRAM
- 内置无线电：LoRa®, (G)FSK, (G)MSK, BPSK
- SX1262 LoRa（433/868/915MHz 多频段）
- 0.96 英寸 SSD1315 OLED（128×64，I2C）
- 太阳能输入接口（4.4~6V），支持户外供电
- QWIIC 接口 + SWD 调试接口

## 产品参数

| 组件 | 描述 |
| :--: | :--: |
| MCU | STM32WL55CCU6 Dual-core Cortex-M4+M0+ |
| Flash | 256KB |
| SRAM | 64KB |
| 屏幕 | 0.96 英寸 SSD1315 OLED (128×64) |
| LoRa | SX1262 (433/868/915MHz) |
| 内置无线电 | LoRa®, (G)FSK, (G)MSK, BPSK |
| 存储 | TF 卡扩展 (SPI) |
| USB | 1 × USB Type-C |
| 扩展接口 | 2 × QWIIC + 2.54mm 2×13 GPIO |
| 调试接口 | 2.54mm 4 针 SWD 接口 |
| 电源接口 | 太阳能输入（4.4~6V） |
| 天线接口 | LoRa 天线接口 + 五针天线座子 |
| 按键 | RESET + BOOT |
| 安装孔 | 2 × 2mm 定位孔 |
| 尺寸 | 66 × 27 × 13mm |

## 引脚图

<img src="/products/t3-series/t3-stm32/index/image/t3-stm32-3.jpg" alt="T3-STM32 引脚图" width=100%>

### 引脚映射

#### OLED 显示屏

| SSD1315   | CS    | SDA   | SCL   | DC    |
| :-------: | :---: | :---: | :---: | :---: |
| STM32WL55 | PB12  | PA7   | PA5   | PA8   |

图中的 B12、A7、A5、A8 分别对应原理图的 PB12、PA7、PA5、PA8。OLED 与 TF 卡共用 PA7 和 PA5，片选引脚相互独立。

#### TF 卡

| TF        | CS    | MOSI  | SCK   | MISO  |
| :-------: | :---: | :---: | :---: | :---: |
| STM32WL55 | PA4   | PA7   | PA5   | PA6   |

#### 板载 LED

| LED       | LED1  | LED2  |
| :-------: | :---: | :---: |
| STM32WL55 | PA0   | PA1   |

以下为排针复用功能。同一信号对应多个引脚时，请按实际布线选择。

#### SPI1

| SPI1      | SCK       | MISO       | MOSI             | NSS   |
| :-------: | :-------: | :--------: | :--------------: | :---: |
| STM32WL55 | PB3 / PA1 | PB4 / PA11 | PB5 / PA7 / PA12 | PA15  |

#### SPI2

| SPI2      | SCK   |
| :-------: | :---: |
| STM32WL55 | PA8   |

#### I2C1

| I2C1      | SCL       | SMBA      |
| :-------: | :-------: | :-------: |
| STM32WL55 | PB6 / PB8 | PB5 / PA1 |

#### I2C2

| I2C2      | SCL   | SDA         |
| :-------: | :---: | :---------: |
| STM32WL55 | PA12  | PA15 / PA11 |

#### I2C3

| I2C3      | SDA   | SMBA  |
| :-------: | :---: | :---: |
| STM32WL55 | PB4   | PA0   |

#### I2S

| I2S       | I2S_CKIN | I2S2_MCK | I2S2_CK |
| :-------: | :------: | :------: | :-----: |
| STM32WL55 | PA0      | PA3      | PA8     |

#### 定时器 1

| TIM1      | CH1N  | CH2N  | CH1   | ETR   | CH4   |
| :-------: | :---: | :---: | :---: | :---: | :---: |
| STM32WL55 | PA7   | PB8   | PA8   | PA12  | PA11  |

#### 定时器 2

| TIM2      | CH1        | CH2       | CH3   | CH4   |
| :-------: | :--------: | :-------: | :---: | :---: |
| STM32WL55 | PA0 / PA15 | PB3 / PA1 | PA2   | PA3   |

#### 低功耗定时器

| LPTIM1    | IN1   | ETR   |
| :-------: | :---: | :---: |
| STM32WL55 | PB5   | PB6   |

#### UART

| UART      | TXD   | RXD   |
| :-------: | :---: | :---: |
| STM32WL55 | PA9   | PA10  |

#### UART2

| UART2     | TXD   | RXD   |
| :-------: | :---: | :---: |
| STM32WL55 | PA2   | PA3   |

V1.0 原理图中，标为 TXD、RXD 的排针连接 UART_TX、UART_RX。UART2 与 TIM2 的 CH3、CH4 复用 PA2、PA3。

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单

- 1 × T3 STM32
- 1 × 数据线
- 2 × 排针
- 1 × 天线


![包装清单图片 1](/products/t3-series/t3-stm32/index/image/package-contents-1.jpg)

## 原理图

* [T3-STM32 V1.0 原理图](/products/t3-series/t3-stm32/index/hardware/T3_STM32-V1.0-24-07-30.pdf)

## 数据手册

* [SSD1315 Datasheet](/datasheet/SSD1315-15ec98b4.pdf)
* [STM32WL55 Datasheet](/datasheet/stm32wl55cc.pdf)
* [SX1262 Datasheet](/datasheet/DS_SX1261_SX1262.pdf)

## 软件开发

* [T3-STM32 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T3-STM32)

### 依赖库

* [STM32 HAL Library](https://www.st.com/en/embedded-software/stm32cubewl.html)
* [STM32CubeMX](https://www.st.com/en/development-tools/stm32cubemx.html)
* LoRa Radio Driver

## 常见问题

* **Q. 支持哪些调试器？**<br>
  A. 支持 ST-Link、J-Link 等多种调试器，通过 4 针 SWD 接口连接。

* **Q. 太阳能输入有什么要求？**<br>
  A. 支持 4.4~6V 太阳能输入，适合户外能源采集应用。

* **Q. LoRa 频段如何选择？**<br>
  A. 提供 433MHz、868MHz、915MHz 三种频段版本，请根据所在地区的法规要求选择。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T3-STM32_V1.0 | 2024-07-30 | 初始版本 |
