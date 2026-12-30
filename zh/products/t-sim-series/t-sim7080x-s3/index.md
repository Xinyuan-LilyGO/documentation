---
title: T-SIM7080X-S3
show_source: false
tags: ESP32-S3, SIM7080G, NB-IoT, Cat-M1, GNSS, GPS, IoT, LTE
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-sim7080-s3" />
<SkuBadge sku="H606" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-1.jpg', alt: 'T-SIM7080X-S3 正面' },
  { src: '/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-2.jpg', alt: 'T-SIM7080X-S3 背面' },
  { src: '/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-3.jpg', alt: 'T-SIM7080X-S3 尺寸图' },
  { src: '/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-info-1.jpg', alt: 'T-SIM7080X-S3 规格参数 1' },
  { src: '/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-info-2.jpg', alt: 'T-SIM7080X-S3 规格参数 2' },
]" />

## 概述

LILYGO T-SIM7080X-S3 是一款紧凑型物联网开发板，将 **ESP32-S3** 双核 LX7 处理器与 **SIM7080G** 多频 Cat-M / NB-IoT 模块集于一身。板载 Wi-Fi 4、蓝牙 5.0 LE 及可选 GNSS 定位功能，适用于资产追踪、智能抄表、远程传感器节点等低功耗广域网（LPWAN）应用场景。开发板集成了带短路和过载保护的 PMU 电源管理芯片、18650 电池座、太阳能充电输入（4.4 V–6 V）、TF 卡槽和 Nano SIM 卡槽。提供两个 USB 接口：USB-C 用于 ESP32-S3 程序烧录，Micro-USB 专用于 SIM7080G 固件升级。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher />

### 示例应用

| 示例 | PlatformIO/Arduino | ESP-IDF | 说明 |
| :-----: | :----------------: | :-----: | :---------: |
| [LilyGo-T-SIM7080G](https://github.com/Xinyuan-LilyGO/LilyGo-T-SIM7080G) | ✓ | | NB-IoT、Cat-M、GPS、BLE5、深度睡眠示例 |

### PlatformIO

1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 和 [Python](https://www.python.org/)
2. 在 VS Code 中搜索并安装 **PlatformIO IDE** 扩展
3. 打开 `LilyGo-T-SIM7080G` 项目文件夹
4. 在 `platformio.ini` 中选择目标示例
5. 点击 **✓** 编译，通过 USB-C 连接后点击 **→** 上传

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software)
2. 安装 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. 在 **工具** → **开发板** 中配置：

| Arduino IDE 设置 | 值 |
| :-----------------: | :---: |
| Board | **ESP32S3 Dev Module** |
| Port | 对应端口 |
| USB CDC On Boot | Enable |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Mode | **QIO 80 MHz** |
| Flash Size | **16MB (128Mb)** |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |
| Upload Mode | **UART0/Hardware CDC** |
| Upload Speed | 921600 |
| USB Mode | **CDC and JTAG** |

4. 点击 **上传**

### 开发平台

1. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## 相关视频

- [更新 SIM7080G 系列模块固件](https://www.youtube.com/watch?v=lGctqLDGHz4)

## 主要特性

- ESP32-S3 双核 LX7 @ 240 MHz，Wi-Fi 4 + 蓝牙 5.0 LE
- SIM7080G 多频 Cat-M1 / NB-IoT 模块（全球频段）
- GNSS 定位（GPS，注意：Cat-M/NB 数据连接与 GPS 不可同时使用）
- 太阳能充电输入 4.4 V–6 V，支持离网部署
- 18650 电池座，板载 PMU（短路 + 过载保护）
- TF 卡槽 + Nano SIM 卡槽
- USB-C 烧录；Micro-USB 用于 SIM7080G 固件升级
- 16 MB Flash，8 MB PSRAM（Octal SPI，GPIO 35–37 已占用）

## 产品参数

| 参数 | 值 |
| --- | --- |
| SOC | ESP32-S3 双核 LX7 @ 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB（Octal SPI） |
| 无线 | Wi-Fi 4（2.4 GHz 802.11 b/g/n），蓝牙 5.0 LE |
| 蜂窝 | SIM7080G — Cat-M1 / NB-IoT（多频全球） |
| GNSS | GPS（经由 SIM7080G，不可与蜂窝数据同时使用） |
| SIM | Nano SIM |
| 存储 | TF 卡槽 |
| 电源 | USB-C、18650 电池、太阳能输入 4.4 V–6 V |
| USB | USB-C（ESP32-S3）+ Micro-USB（SIM7080G 固件） |
| 重量 | <!-- placeholder --> |
| 外包装尺寸 | <!-- placeholder --> |

![T-SIM7080X-S3 规格参数 1](/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-info-1.jpg)

![T-SIM7080X-S3 规格参数 2](/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-info-2.jpg)

## 引脚图

<img src="/products/t-sim-series/t-sim7080x-s3/index/image/t-sim7080x-s3-pinout.jpg" alt="T-SIM7080G-S3 引脚图" width=100%>

### 引脚映射

#### 蜂窝模块

| SIM7080G | PWR    | DTR    | RI    | RXD   | TXD   |
| :------: | :----: | :----: | :---: | :---: | :---: |
| ESP32-S3 | GPIO41 | GPIO42 | GPIO3 | GPIO4 | GPIO5 |

#### 电源管理

| AXP2101  | SDA    | SCL   | INT   |
| :------: | :----: | :---: | :---: |
| ESP32-S3 | GPIO15 | GPIO7 | GPIO6 |

#### 选配摄像头

| Camera   | RESET  | XCLK  | SIOD  | SIOC  | Y9    | Y8     | Y7     | Y6     | Y5     | Y4     | Y3     | Y2     | VSYNC  | HREF   | PCLK   |
| :------: | :----: | :---: | :---: | :---: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO18 | GPIO8 | GPIO2 | GPIO1 | GPIO9 | GPIO10 | GPIO11 | GPIO13 | GPIO21 | GPIO48 | GPIO47 | GPIO14 | GPIO16 | GPIO17 | GPIO12 |

#### TF 卡

| TF       | CMD    | CLK    | DATA0  |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO38 | GPIO40 |

TF 卡使用 1 位 SD 接口。下列 FSPI 信号是排针的复用功能。

#### UART

| UART     | U0CTS  | U1TXD  | U1RXD  | TXD    | RXD    |
| :------: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO16 | GPIO17 | GPIO18 | GPIO43 | GPIO44 |

#### 时钟输出

| Clock    | CLK_OUT1 | CLK_OUT2 |
| :------: | :------: | :------: |
| ESP32-S3 | GPIO43   | GPIO44   |

#### 电容触摸通道

| Touch    | TOUCH08 | TOUCH03 | TOUCH01 | TOUCH02 |
| :------: | :-----: | :-----: | :-----: | :-----: |
| ESP32-S3 | GPIO8   | GPIO3   | GPIO1   | GPIO2   |

#### FSPI（左侧排针）

| FSPI     | HD    | CS0    | D      | CLK    | Q      | WP     |
| :------: | :---: | :----: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO9 | GPIO10 | GPIO11 | GPIO12 | GPIO13 | GPIO14 |

#### FSPI（右侧排针）

| FSPI     | Q      | CLK    | D      |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO37 | GPIO36 | GPIO35 |

摄像头与左侧 FSPI 排针、部分 UART 和触摸通道共用引脚。使用摄像头时，请勿同时启用这些复用功能。

## 尺寸图

<!-- PCB 和外壳尺寸图。 -->

## 包装清单

- 1 × T-SIM7080-S3
- 1 × LTE 天线
- 1 × GPS 天线
- 1 × 电源线
- 2 × 排针


![包装清单图片 1](/products/t-sim-series/t-sim7080x-s3/index/image/package-contents-1.jpg)

## 原理图

* [T-SIM7080G 原理图](/products/t-sim-series/t-sim7080x-s3/index/hardware/T-SIM7080G_Schematic.pdf)

## 数据手册

<!-- SOC 和外设传感器数据手册链接。 -->

## 软件开发

* [LilyGo-T-SIM7080G GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGo-T-SIM7080G)

## 常见问题

* **Q. 为什么检测不到 SIM 卡？**<br>
  A. 请在上电前插入 SIM 卡。SIM7080G 启动后热插卡将无法识别。

* **Q. 如何关闭设备？**<br>
  A. 长按 `PWRKEY` 6 秒关机，按下 128 ms 开机。

* **Q. GPIO35–37 可以使用吗？**<br>
  A. 不可以。这些引脚已被 Octal SPI PSRAM 内部占用。

## 版本迭代

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| V1.0 | | 初版发布 |
