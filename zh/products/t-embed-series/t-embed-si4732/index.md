---
title: LILYGO T-Embed SI4732
show_source: false
tags: ESP32-S3, SI4732, Radio, TFT, AM/FM
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-embed" />
<SkuBadge sku="K262" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-embed-series/t-embed-si4732/index/image/t-embed-si4732-1.jpg', alt: 'T-Embed SI4732 正面图' },
  { src: '/products/t-embed-series/t-embed-si4732/index/image/t-embed-si4732-2.jpg', alt: 'T-Embed SI4732 实物图' },
  { src: '/products/t-embed-series/t-embed-si4732/index/image/t-embed-si4732.jpg', alt: 'T-Embed SI4732 引脚图' }
]" />

> 点这里切换到 [T-Embed-CC1101](../t-embed-cc1101/) 版本

## 概述

LILYGO T-Embed SI4732 这是基于基础款T-Embed 增加SI4732扩展模块的版本，SI4732一款高性能数字调谐收音机芯片，专为 AM/FM/SW/LW 等广播频段接收设计。它集成了数字信号处理（DSP）技术，具备高灵敏度、低功耗和高度集成化特性，适用于多种收音机及音频设备。T-Embed是一款圆角矩形外观设计，集成灯环编码器和1.9寸 IPS TFT，同时带有Mesh MIC和扬声器，内部TF卡槽和电源管理电路，支持3.7V 锂电池供电，扩展接口有GROVE和2.54间距GPIO扩展口。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-embed-si4732" />

### 示例应用

| 示例 | PlatformIO/Arduino | ESP-IDF | 描述 |
| :------ | :----------------: | :-----: | :---------- |
| [SI473x_Shield](https://github.com/Xinyuan-LilyGO/T-Embed/tree/main/examples/SI473x_Shield) | ✓ | | SI4732收音机示例 |
| [TFT_Rainbow](https://github.com/Xinyuan-LilyGO/T-Embed/tree/main/examples/TFT_Rainbow) | ✓ | | TFT屏幕显示示例 |
| [sound](https://github.com/Xinyuan-LilyGO/T-Embed/tree/main/examples/sound) | ✓ | | 音频播放示例 |
| [led](https://github.com/Xinyuan-LilyGO/T-Embed/tree/main/examples/led) | ✓ | | RGB LED控制示例 |

### PlatformIO
1. 安装[VisualStudioCode](https://code.visualstudio.com/Download)，根据你的系统类型选择安装。
2. 打开VisualStudioCode软件侧边栏的"扩展"（或者使用<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>X</kbd>打开扩展），搜索"PlatformIO IDE"扩展并下载。
3. 在安装扩展的期间，你可以前往GitHub下载程序，你可以通过点击带绿色字样的"<> Code"下载主分支程序，也通过侧边栏下载"Releases"版本程序。
4. 扩展安装完成后，打开侧边栏的资源管理器（或者使用<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>E</kbd>打开），点击"打开文件夹"，找到刚刚你下载的项目代码（整个文件夹），点击"添加"，此时项目文件就添加到你的工作区了。
5. 打开项目文件中的"platformio.ini"（添加文件夹成功后PlatformIO会自动打开对应文件夹的"platformio.ini"）,在"[platformio]"目录下取消注释选择你需要烧录的示例程序（以"default_envs = xxx"为标头），然后点击左下角的"<kbd>√</kbd>"进行编译，如果编译无误，将单片机连接电脑，点击左下角"<kbd>→</kbd>"即可进行烧录。

### Arduino
1. 安装[Arduino](https://www.arduino.cc/en/software)，根据你的系统类型选择安装。
2. 打开项目文件夹的"example"目录，选择示例项目文件夹，打开以".ino"结尾的文件即可打开Arduino IDE项目工作区。
3. 打开右上角"工具"菜单栏->选择"开发板"->"开发板管理器"，找到或者搜索"esp32"，下载作者名为"Espressif Systems"的开发板文件。接着返回"开发板"菜单栏，选择"ESP32 Arduino"开发板下的开发板类型，选择的开发板类型由"platformio.ini"文件中以[env]目录下的"board = xxx"标头为准，如果没有对应的开发板，则需要自己手动添加项目文件夹下"board"目录下的开发板。
4. 打开菜单栏"文件"->"首选项"，找到"项目文件夹位置"这一栏，将项目目录下的"libraries"文件夹里的所有库文件连带文件夹复制粘贴到这个目录下的"libraries"里边。
5. 在"工具"菜单中选择正确的设置，如下表所示。

| Arduino IDE 设置 | 值 |
| :-----: | :---: |
| Board | ESP32S3 Dev Module |
| Upload Speed | 921600 |
| USB Mode | Hardware CDC and JTAG |
| USB CDC On Boot | Enabled |
| USB Firmware MSC On Boot | Disabled |
| USB DFU On Boot | Disabled |
| CPU Frequency | 240MHz (WiFi) |
| Flash Mode | QIO 80MHz |
| Flash Size | 16MB (128Mb) |
| Core Debug Level | None |
| Partition Scheme | 16M Flash (3MB APP/9.9MB FATFS) |
| PSRAM | OPI PSRAM |
| Arduino Runs On | Core 1 |
| Events Run On | Core 1 |

6. 选择正确的端口。
7. 点击右上角"<kbd>√</kbd>"进行编译，如果编译无误，将单片机连接电脑，点击右上角"<kbd>→</kbd>"即可进行烧录。

### 开发平台
1. [Micropython](https://micropython.org/)
2. [Arduino IDE](https://www.arduino.cc/en/software)
3. [Platform IO](https://platformio.org/)


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- ESP32-S3 双核 LX7 @ 240 MHz，16 MB Flash，8 MB PSRAM，Wi-Fi + 蓝牙 5.0
- SI4732-A10 收音机模块，支持 AM/FM/SW/LW/RDS
- 1.9 英寸 ST7789V IPS TFT 屏幕（320×170），旋转编码器，APA102 RGB LED
- ES7210 音频芯片（麦克风 + 扬声器），TF 卡槽
- BQ25896 充电芯片，BQ27220 电量监测，3.7V 900mAh 锂聚合物电池

## 产品参数

| 组件 | 描述 |
| :--: | :--: |
| MCU | ESP32-S3 Dual-core LX7 |
| Flash | 16MB |
| PSRAM | 8MB |
| 屏幕 | 1.9英寸 ST7789V IPS TFT (320×170) |
| 收音机 | SI4732-A10 AM/FM/SW/LW/RDS |
| 音频 | ES7210 麦克风与扬声器 |
| 充电芯片 | BQ25896 |
| 电量监测 | BQ27220 |
| RGB LED | APA102 可编程LED |
| GPS | MIA-M10Q（可选） |
| 存储 | TF 卡 |
| 无线 | 2.4 GHz Wi-Fi & Bluetooth 5 (LE) |
| USB | 1 × USB Port (TYPE-C) |
| 控制 | 旋转编码器 |
| 按键 | RST + BOOT |
| 尺寸 | 98 × 39 × 39mm |

## 引脚图

<img src="/products/t-embed-series/t-embed-si4732/index/image/t-embed-si4732.jpg" alt="T-Embed SI4732 引脚图" width=100%>

### 引脚映射

#### 屏幕

| ST7789V  | BL     | DC     | CS     | CLK    | MOSI   | RES   |
| :------: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO15 | GPIO13 | GPIO10 | GPIO12 | GPIO11 | GPIO9 |

#### 麦克风

| ES7210   | BCLK   | LRCK   | DIN    | MCLK   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO47 | GPIO21 | GPIO14 | GPIO48 |

#### 扬声器

| I2S      | BCLK  | WCLK  | DOUT  |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO7 | GPIO5 | GPIO6 |

#### RGB LED

| APA102   | CLK    | DI     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO45 | GPIO42 |

#### 旋转编码器

| Encoder  | A     | B     | Button |
| :------: | :---: | :---: | :----: |
| ESP32-S3 | GPIO2 | GPIO1 | GPIO0  |

编码器按键兼作 BOOT 键。

#### TF 卡

| TF       | CS     | SCLK   | MOSI   | MISO   |
| :------: | :----: | :----: | :----: | :----: |
| ESP32-S3 | GPIO39 | GPIO40 | GPIO41 | GPIO38 |

#### 收音机

| SI4732   | AUDIO  | SDA    | SCL   |
| :------: | :----: | :----: | :---: |
| ESP32-S3 | GPIO17 | GPIO18 | GPIO8 |

#### I2C（扩展接口）

| I2C      | SDA    | SCL    |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO16 | GPIO17 |

扩展接口还引出 GPIO40、GPIO38、GPIO41，与 TF 卡共用。GPIO17 同时标为 SI4732 的 AUDIO 和扩展接口的 SCL。

#### Grove（UART）

| Grove    | TX     | RX     |
| :------: | :----: | :----: |
| ESP32-S3 | GPIO43 | GPIO44 |

#### 电源控制

| Power    | Power_On |
| :------: | :------: |
| ESP32-S3 | GPIO46   |

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单


> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

* [T-Embed-SI4732_V1.0](/products/t-embed-series/t-embed-si4732/index/hardware/T-Embed-SI4732.pdf)

## 数据手册

* SI4732
* [BQ25896](/datasheet/bq25896.pdf)
* [BQ27220](/datasheet/bq27220_datasheet.pdf)
* ST7789V

## 软件开发

### 依赖库

* [PU2CLR SI4735](https://github.com/pu2clr/SI4735)
* [RadioLib](https://github.com/jgromes/RadioLib)
* [XPowersLib](https://github.com/lewisxhe/XPowersLib)
* [RotaryEncoder](http://www.mathertel.de/Arduino/RotaryEncoderLibrary.aspx)
* [FastLED](https://github.com/FastLED/FastLED)
* [IRremoteESP8266](https://github.com/crankyoldgit/IRremoteESP8266)
* [ESP32-audioI2S](https://github.com/schreibfaul1/ESP32-audioI2S)
* [LVGL](https://github.com/lvgl/lvgl/tree/v8.4.0)

## 常见问题

* **Q. 看了以上教程我还是不会搭建编程环境怎么办？**<br>
  A. 可以参考 [LilyGo-Document](https://github.com/Xinyuan-LilyGO/LilyGo-Document) 文档说明来搭建。

* **Q. 为什么打开Arduino IDE时会提醒升级库文件？**<br>
  A. 选择不升级，不同版本的库可能不兼容，建议保持当前版本。

* **Q. 为什么我的板子一直烧录失败？**<br>
  A. 请按住 BOOT 按键同时按 RST 按键，然后释放 RST，进入下载模式后重新下载程序。

* **Q. SI4732收音机模块支持哪些频段？**<br>
  A. SI4732支持AM/FM/SW/LW等多个广播频段，并具备RDS功能。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :----------------- |
| T-Embed-SI4732_V1.0 | 2024-07-29 | 初始硬件版本 |
| T-Embed-SI4732_V1.1 | 2025-01-09 | 软件更新 |
