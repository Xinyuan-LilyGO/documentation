---
title: LILYGO T-PICO-2350
show_source: false
tags: RP2350, ESP32-C6, Raspberry Pi, Dual-Core
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-pico?variant=45197490585781" />
<SkuBadge sku="H553-01" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-pico-2350/index/image/t-pico-2350-03.jpg', alt: 'T-PICO-2350 正面图' },
  { src: '/products/other/t-pico-2350/index/image/t-pico-2350-04.jpg', alt: 'T-PICO-2350 实物图' },
  { src: '/products/other/t-pico-2350/index/image/t-pico-2350-01.jpg', alt: 'T-PICO-2350 引脚图' }
]" />

## 概述

T-PICO-2350 是 T-Pico 系列的独立硬件版本，基于树莓派 RP2350 芯片并集成 ESP32-C6 双芯片架构，搭载 2.33 英寸电容触摸 IPS LCD、TF 卡、HDMI 接口、2 × QWIIC 接口和 PMU 电源管理。支持电池供电和 USB 供电，正反插 USB-C 可分别对两颗芯片编程。底部预留 4 个 M1.4 铜螺母用于扩展固定，同时提供 2×13 排母扩展和 13pin 0.3mm 间距 FPC 扩展接口。T-Pico Pro 和 T-Pico C3 使用不同的主控或显示组合，请分别查看 [T-Pico Pro](../t-pico-pro/) 和 [T-Pico C3](../t-pico-c3/) 文档。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。


### 示例应用

| 示例 | PlatformIO/Arduino | C/C++ | 描述 |
| :------ | :----------------: | :-----: | :---------- |
| [Factory](https://github.com/Xinyuan-LilyGO/Lilygo-T-Pico2/tree/master/examples/Factory) | ✓ | ✓ | 出厂示例 |

更多 RP2350 示例请参考 [arduino-pico-libraries](https://github.com/earlephilhower/arduino-pico/tree/master/libraries)，更多 ESP32-C6 示例请参考 [arduino-esp32-libraries](https://github.com/espressif/arduino-esp32/tree/master/libraries)。

### PlatformIO

1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 并安装 "PlatformIO IDE" 扩展，安装后重启。
2. 从 GitHub 下载 [Lilygo-T-Pico2 项目代码](https://github.com/Xinyuan-LilyGO/Lilygo-T-Pico2)，在 VS Code 中打开。
3. 在 `platformio.ini` 中取消注释选择所需示例，点击 (✔) 编译，连接设备后点击 (→) 烧录。

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software) 和 [Arduino Pico](https://arduino-pico.readthedocs.io/en/latest/install.html)。
2. 将 `lib` 目录中的所有文件夹复制到 Arduino 库目录（`~/Documents/Arduino/libraries`）。
3. 按照下图配置 Arduino IDE 设置：

<img src="/products/other/t-pico-2350/index/image/image.png" alt="Arduino IDE 设置" width=100%>

4. 选择正确的端口，上传程序。

### 开发平台

1. [Platform IO](https://platformio.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)（需安装 Arduino Pico）
3. [ESP32-C6 AT 命令集](https://docs.espressif.com/projects/esp-at/en/latest/esp32c6/AT_Command_Set/index.html)

### 新用户指南

- 首次使用时，需要使用 [Zadig](https://zadig.akeo.ie/) 替换驱动以正确识别端口。
- 可逆 Type-C 设计：一侧对应 **RP2350** 端口，另一侧对应 **ESP32-C6** USB 端口。
- 识别 RP2350 端口：按住侧面 **BOOT** 按钮，然后插入 **USB-C**，电脑识别为磁盘即为 RP2350 端口。
- `QWIIC` I2C 端口仅能配置为 I2C 接口（连接到屏幕触摸和 PMU），不能用于其他用途。
- **ESP32-C6** 使用修改过的 AT 固件，已交换 TX/RX 引脚。


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- RP2350：16MB Flash，520KB SRAM，双核处理器
- ESP32-C6-MINI-1U-N4：4MB Flash，Wi-Fi 6（2.4GHz）+ 蓝牙 BLE
- 2.33 英寸 ST7796S IPS LCD，XL9535 I2C 电容触摸
- HDMI 接口，TF 卡，2 × QWIIC，PMU 电源管理
- 可逆 USB-C 分别编程两颗芯片

## 产品参数

| 组件 | 描述 |
| :--: | :--: |
| 主处理器 | RP2350 |
| 无线协处理器 | ESP32-C6-MINI-1U-N4 |
| Flash | 16MB (RP2350) + 4MB (ESP32-C6) |
| SRAM | 520KB (RP2350) |
| 屏幕 | 2.33 英寸 ST7796S IPS LCD |
| 触摸 | XL9535 I2C 电容触摸 |
| 存储 | TF 卡 |
| 视频输出 | 19pin HDMI 接口 |
| 无线 | Wi-Fi 6 + BLE (ESP32-C6) |
| 扩展接口 | 2×13 IO + 2 × QWIIC + 13pin FPC |
| 电源管理 | 集成 PMU |
| 安装孔 | 4 × M1.4mm |

## 引脚图

<img src="/products/other/t-pico-2350/index/image/t-pico-2350-01.jpg" alt="T-PICO-2350 引脚图" width=100%>

### 引脚映射

#### 双芯片 UART（V1.2 原理图）

| UART     | TX     | RX     | CTS    | RTS    | EN    | Reserved |
| :------: | :----: | :----: | :----: | :----: | :---: | :------: |
| RP2350   | GPIO28 | GPIO29 | GPIO26 | GPIO27 |       | GPIO22   |
| ESP32-C6 | GPIO15 | GPIO18 | GPIO14 | GPIO6  | EN    | GPIO7    |
| XL9535   |        |        |        |        | P03   |          |

信号名按 RP2350 端标注，每列表示一组对应引脚。TX 接 ESP32-C6 的 RX，RX 接 TX。ESP32-C6 的 EN 由 XL9535 的 P03 控制。

上图的 ESP32-C6 行将 TX、RX、CTS、RTS、EN 和预留信号分别标为 GPIO7、GPIO6、GPIO5、GPIO4、GPIO8 和 GPIO10，与 V1.2 原理图不同。配置串口前请核对硬件版本。

#### I2C 扩展芯片

| XL9535 | SDA   | SCL   | INT    |
| :----: | :---: | :---: | :----: |
| RP2350 | GPIO0 | GPIO1 | GPIO10 |

#### 屏幕

| ST7796S | MISO  | SCK   | MOSI  | CS    | DC    | BL    | RST   |
| :-----: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| RP2350  | GPIO4 | GPIO6 | GPIO7 | GPIO8 | GPIO9 |       |       |
| XL9535  |       |       |       |       |       | P01   | P00   |

#### 触摸

| Touch  | SDA   | SCL   | RST   | INT   |
| :----: | :---: | :---: | :---: | :---: |
| RP2350 | GPIO0 | GPIO1 |       |       |
| XL9535 |       |       | P02   | P04   |

触摸控制器和 XL9535 共用 RP2350 的 I2C 总线。XL9535 行中的编号指扩展芯片的端口。

#### HDMI

| HDMI   | CK_N   | CK_P   | D0_N   | D0_P   | D1_N   | D1_P   | D2_N   | D2_P   | HOTPLUGDET |
| :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :--------: |
| RP2350 | GPIO12 | GPIO13 | GPIO14 | GPIO15 | GPIO16 | GPIO17 | GPIO18 | GPIO19 |            |
| XL9535 |        |        |        |        |        |        |        |        | P06        |

#### TF 卡

| microSD | MISO  | SCK   | MOSI  | CS    |
| :-----: | :---: | :---: | :---: | :---: |
| RP2350  | GPIO4 | GPIO6 | GPIO7 | GPIO5 |

屏幕和 TF 卡共用 SPI 总线，分别通过 GPIO8 和 GPIO5 片选。

#### QWIIC (I2C)

| QWIIC  | SDA   | SCL   |
| :----: | :---: | :---: |
| RP2350 | GPIO2 | GPIO3 |

#### QWIIC (UART)

| QWIIC  | TX     | RX     |
| :----: | :----: | :----: |
| RP2350 | GPIO20 | GPIO21 |

#### ESP32-C6 扩展排针

| 排针     | E-TX  | E-RX  | E-IO02 | E-IO03 | E-IO04 | E-IO05 | E-IO21 | E-IO20 | E-IO08 | E-IO19 | E-IO09 |
| :------: | :---: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-C6 | TXD0  | RXD0  | GPIO2  | GPIO3  | GPIO4  | GPIO5  | GPIO21 | GPIO20 | GPIO8  | GPIO19 | GPIO9  |

E-IO09 与 C6-Boot 按键共用。

#### 按键

| Button   | BTN1   | BOOT  |
| :------: | :----: | :---: |
| RP2350   | GPIO23 |       |
| ESP32-C6 |        | GPIO9 |

图中右下方的 GPIO23 对应 RP2350 的 BTN1。V1.2 原理图将旁边的 C6-Boot 接到 ESP32-C6 的 GPIO9。

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

<img src="/products/other/t-pico-2350/index/image/t-pico-2350-dimensions.jpg" alt="T-PICO-2350 尺寸图" width="100%" />

## 包装清单

  - 1 × T-Pico2350
  - 2 × 排针
  - 1 × 数据线

![包装清单图片 1](/products/other/t-pico-2350/index/image/package-contents-1.jpg)


## 原理图

* [T-PICO-2350 V1.2 原理图](/products/other/t-pico-2350/index/hardware/T_Pico2350_V1.2.pdf)

## 数据手册

* [RP2350 文档](/datasheet/RP-008373-DS-2-rp2350-datasheet.pdf)
* [ESP32-C6-MINI-1/1U 数据手册](/datasheet/esp32-c6-mini-1_mini-1u_datasheet_en.pdf)
* [ST7796S 数据手册](/datasheet/ST7796S-Sitronix.pdf)
* [LTR-553ALS-01 数据手册](/datasheet/LTR-553ALS-01.pdf)
* [SY6970 数据手册](/datasheet/AN_SY6970.pdf)

## 软件开发

* [Lilygo-T-Pico2 GitHub 仓库](https://github.com/Xinyuan-LilyGO/Lilygo-T-Pico2)
* [ESP32-C6 AT 固件自定义编译](https://github.com/lewisxhe/esp-at)

### 依赖库

* [lvgl 8.3.9](https://github.com/lvgl/lvgl)
* [AceButton](https://github.com/bxparks/AceButton)
* [TFT_eSPI](https://github.com/Bodmer/TFT_eSPI)
* [Arduino_GFX](https://github.com/moononournation/Arduino_GFX)
* [WiFiEspAT](https://github.com/jandrassy/WiFiEspAT)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)
* [SensorLib](https://github.com/lewisxhe/SensorsLib)
* [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)

## 常见问题

* **Q. 如何进入 RP2350 下载模式？**<br>
  A. 按住侧面 BOOT 键的同时按下同侧 RST 键，先释放 RST，再释放 BOOT，即可进入下载模式。

* **Q. 如何烧录 ESP32-C6？**<br>
  A. ESP32-C6 复位引脚由 RP2350 控制，烧录时请勿在 RP2350 程序中包含控制 ESP32-C6 复位引脚的操作。按住 ESP32-C6 模块侧的 BOOT 按钮并插入 "ESP32-C6" 对应 USB-C 侧，即可烧录。

* **Q. 如何验证硬件是否正常？**<br>
  A. 进入 RP2350 下载模式后，将 `firmware` 目录中的 `firmware.uf2` 拖入磁盘。程序包含硬件自检功能。

* **Q. 为什么串口没有输出？**<br>
  A. Arduino IDE 中选择工具栏 "调试端口：串口"，并在串口助手中打开 `DTR` 选项。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-PICO-2350_V1.2 | 2024-01-01 | 初始版本 |
