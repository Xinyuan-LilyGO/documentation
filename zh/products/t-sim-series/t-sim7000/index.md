---
title: T-SIM7000G
show_source: false
tags: ESP32, SIM7000G, NB-IoT, LTE-M, GPRS, GPS, IoT, 蜂窝
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-sim7000g" />
<SkuBadge sku="Q141" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-sim-series/t-sim7000/index/image/t-sim7000-1.jpg', alt: 'T-SIM7000G 正面' },
  { src: '/products/t-sim-series/t-sim7000/index/image/t-sim7000-2.jpg', alt: 'T-SIM7000G 背面' },
]" />

## 概述

LILYGO T-SIM7000G 将 **ESP32** 微控制器与 **SIMCom SIM7000G** 多频段 LTE Cat-M/NB-IoT/GPRS 模块及集成 **GNSS** 接收器相结合。主控为 **ESP32-WROVER-B**（双核 Xtensa LX6，240 MHz，4 MB Flash，8 MB PSRAM），支持 Wi-Fi 和 Bluetooth 4.2。SIM7000G 支持全球 LTE Cat-M1（eMTC）和 NB-IoT（NB1/NB2）频段，并提供 GPRS 回退。集成 GPS/GLONASS/北斗/Galileo GNSS，是资产追踪、远程环境监控、预测性维护和智慧农业应用的完整蜂窝+GPS 解决方案。通过 Micro USB 连接，支持 3.7 V 锂电池。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-sim7000g" />

### 示例应用

| 示例 | PlatformIO/Arduino | ESP-IDF | 描述 |
| :--: | :----------------: | :-----: | :--: |
| [LilyGO-T-SIM7000G](https://github.com/Xinyuan-LilyGO/LilyGO-T-SIM7000G) | ✓ | | NB-IoT、MQTT、HTTP、GPS 示例 |

### PlatformIO

1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 和 [Python](https://www.python.org/)
2. 在 VS Code 中搜索并安装 **PlatformIO IDE** 扩展
3. 打开 `LilyGO-T-SIM7000G` 项目文件夹
4. 打开 `platformio.ini`，选择对应示例
5. 点击 **✓** 编译，通过 Micro USB 连接设备，点击 **→** 上传

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software)
2. 安装 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. 在 **工具** → **开发板** 中配置：

| Arduino IDE 设置 | 值 |
| :--------------: | :-: |
| 开发板 | **ESP32 Wrover Module** |
| CPU 频率 | 240 MHz (WiFi) |
| Flash 大小 | **4MB (32Mb)** |
| 分区方案 | **Huge APP (3MB No OTA/1MB SPIFFS)** |
| PSRAM | **Enabled** |
| 上传速度 | 921600 |

4. 点击 **上传**

### 开发平台

1. [Arduino IDE](https://www.arduino.cc/en/software)
2. [PlatformIO](https://platformio.org/)


## 相关视频

- [测试 T-SIM7000G 的网络注册功能](https://www.youtube.com/watch?v=XlEUWIxdaNU)

## 主要特性

- ESP32-WROVER-B 双核 Xtensa LX6 @ 240 MHz，Wi-Fi + Bluetooth 4.2
- SIMCom SIM7000G：全球 LTE Cat-M1、NB-IoT、GPRS
- 集成 GNSS：GPS、GLONASS、北斗、Galileo
- Nano SIM 卡槽
- Micro USB 供电和编程
- 3.7 V 锂电池接口及充电电路
- 蜂窝 + GPS 天线接口（IPEX/U.FL）
- 4 MB Flash，8 MB PSRAM

## 产品参数

| 参数 | 值 |
| --- | --- |
| 主控 | ESP32-WROVER-B（Xtensa 双核 LX6，240 MHz） |
| Flash | 4 MB |
| PSRAM | 8 MB |
| 无线 | Wi-Fi 802.11 b/g/n，Bluetooth 4.2 |
| 蜂窝 | SIM7000G — LTE Cat-M1、NB-IoT、GPRS（全球多频段） |
| GNSS | GPS、GLONASS、北斗、Galileo |
| SIM | Nano SIM |
| USB | Micro USB |
| 电池 | 3.7 V 锂电接口及充电 |
| 天线 | LTE IPEX + GPS IPEX |

## 引脚图

<img src="/products/t-sim-series/t-sim7000/index/image/t-sim7000-pinout.jpg" alt="T-SIM7000G-S3 Standard 引脚图（ESP32-S3）" width=100%>

### 引脚映射

上图为 **T-SIM7000G-S3 Standard**。下表适用于本页的 **ESP32-WROVER-B** 版本，两者引脚不同。

#### 蜂窝模块

| SIM7000G | TX     | RX     | PWRKEY | DTR    |
| :------: | :----: | :----: | :----: | :----: |
| ESP32    | GPIO27 | GPIO26 | GPIO4  | GPIO25 |

TX、RX 以 ESP32 为准。使用 AT 指令复位模块，RESET 没有分配独立的主控 GPIO。

#### I2C

| I2C   | SDA    | SCL    |
| :---: | :----: | :----: |
| ESP32 | GPIO21 | GPIO22 |

#### TF 卡

| TF    | SCK    | MISO  | MOSI   | CS     |
| :---: | :----: | :---: | :----: | :----: |
| ESP32 | GPIO14 | GPIO2 | GPIO15 | GPIO13 |

#### 板载 LED

| LED   | LED    |
| :---: | :----: |
| ESP32 | GPIO12 |

#### 电压检测

| ADC   | Battery | Solar  |
| :---: | :-----: | :----: |
| ESP32 | GPIO35  | GPIO36 |

## 尺寸图

<!-- PCB 和外壳尺寸图。 -->

## 包装清单


> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

- [T-SIM7000G (2019-12-27) 原理图](/products/t-sim-series/t-sim7000/index/hardware/SIM7000G_20191227.pdf)
- [T-SIM7000G (2020-04-15) 原理图](/products/t-sim-series/t-sim7000/index/hardware/SIM7000G_20200415.pdf)

## 数据手册

- [ESP32 数据手册](/datasheet/esp32_datasheet_en.pdf)
- [SIM7000G 硬件设计手册](/datasheet/SIM7000_Hardware_Design_V1.05.pdf)

## 软件开发

- [LilyGO-T-SIM7000G GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGO-T-SIM7000G)

### 依赖库

- [TinyGSM](https://github.com/vshymanskyy/TinyGSM)
- [TinyGPSPlus](https://github.com/mikalhart/TinyGPSPlus)
- [PubSubClient](https://github.com/knolleary/pubsubclient)
- [ArduinoHttpClient](https://github.com/arduino-libraries/ArduinoHttpClient)

## 常见问题

* **Q. SIM7000G 支持哪些蜂窝网络？**
  A. SIM7000G 在全球多个频段（B1、B2、B3、B4、B5、B8、B12、B13、B18、B19、B20、B26、B28、B85）支持 LTE Cat-M1（eMTC）和 NB-IoT，并提供 GPRS/EDGE 回退。请确认您所在地区的运营商支持情况。

* **Q. 如何开启 SIM7000G 模块？**
  A. 将 GPIO4（PWR KEY）拉低至少 1 秒后释放。如果使用 TinyGSM 库，也可以调用 `modem.powerOn()`。

* **Q. 需要哪些天线？**
  A. 需要蜂窝 LTE 天线（连接 LTE IPEX 接口）和 GPS 天线（连接 GPS IPEX 接口），模块为两者提供了独立接口。

## 版本迭代

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| V1.0 | | 初始版本 |
