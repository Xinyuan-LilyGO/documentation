---
title: T-Camera-S3
show_source: false
tags: ESP32-S3, Camera, OV2640, OLED, PIR, IoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-camera-s3" />
<SkuBadge sku="H591" />
<SkuBadge sku="H644" />
<SkuBadge sku="H626" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-camera-series/t-camera-s3/index/image/t-camera-s3-1.jpg', alt: 'T-Camera-S3 尺寸图' },
  { src: '/products/t-camera-series/t-camera-s3/index/image/t-camera-s3-2.jpg', alt: 'T-Camera-S3 正反面斜视图' },
  { src: '/products/t-camera-series/t-camera-s3/index/image/t-camera-s3-3.jpg', alt: 'T-Camera-S3 正反面图' },
  { src: '/products/t-camera-series/t-camera-s3/index/image/t-camera-s3-info.jpg', alt: 'T-Camera-S3 规格参数' },
]" />

## 概述

LILYGO T-Camera-S3 是一款基于 **ESP32-S3FN16R8**（双核 LX7 @ 240 MHz）的紧凑型摄像头开发板，提供 **OV2640（200 万像素）**、**鱼眼 OV2640（200 万像素）** 和 **OV5640（500 万像素）** 三种摄像头版本。板载 **0.96 英寸 SSD1306 OLED** 显示屏（128 × 64）、**AS312 PIR** 人体红外传感器、麦克风及电池管理电路。内置 Wi-Fi 802.11 b/g/n 与蓝牙 5.0，适用于 TinyML 计算机视觉、智能门铃、运动检测及边缘 AI 原型开发等场景。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-camera-s3" />

### 示例应用

| 示例 | PlatformIO/Arduino | ESP-IDF | 描述 |
| :--: | :----------------: | :-----: | :--: |
| [LilyGo-Camera-Series](https://github.com/Xinyuan-LilyGO/LilyGo-Camera-Series) | ✓ | | 摄像头、OLED、PIR、麦克风示例 |

### PlatformIO

1. 安装 [Visual Studio Code](https://code.visualstudio.com/) 和 [Python](https://www.python.org/)
2. 在 VS Code 中搜索并安装 **PlatformIO IDE** 插件
3. 打开 `LilyGo-Camera-Series` 项目文件夹
4. 打开 `platformio.ini`，选择 T-Camera-S3 环境
5. 点击 **✓** 编译，通过 USB-C 连接设备后点击 **→** 上传

### Arduino

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software)
2. 安装 [Arduino ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/)
3. 在 **工具** → **开发板** 中进行如下配置：

| Arduino IDE 设置 | 值 |
| :--------------: | :-: |
| Board | **ESP32S3 Dev Module** |
| Port | 对应串口 |
| USB CDC On Boot | Enable |
| CPU Frequency | 240 MHz (WiFi) |
| Flash Mode | **QIO 80 MHz** |
| Flash Size | **16MB (128Mb)** |
| PSRAM | **OPI PSRAM** |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| Upload Mode | **UART0/Hardware CDC** |
| Upload Speed | 921600 |

4. 点击 **上传**

### 开发平台

1. [ESP-IDF](https://www.espressif.com/en/products/sdks/esp-idf)
2. [Arduino IDE](https://www.arduino.cc/en/software)


## 相关视频

<!-- 产品宣传视频和使用教程视频。 -->

## 主要特性

- ESP32-S3FN16R8 双核 LX7 @ 240 MHz，Wi-Fi + 蓝牙 5.0
- OV2640 或鱼眼 OV2640 摄像头（200 万像素，最高 1600 × 1200），以及 OV5640 摄像头（500 万像素，最高 2592 × 1944）
- 0.96 英寸 SSD1306 OLED 显示屏（128 × 64，I2C）
- AS312 PIR 人体红外传感器
- 板载麦克风
- JST 电池接口及充电电路
- 小巧外形，可选外壳
- USB Type-C 供电与编程

## 产品参数

| 参数 | 值 |
| --- | --- |
| SOC | ESP32-S3FN16R8，双核 LX7 @ 240 MHz |
| Flash | 16 MB |
| PSRAM | 8 MB（OPI） |
| 无线 | Wi-Fi 802.11 b/g/n，蓝牙 5.0 LE |
| 摄像头 | OV2640/鱼眼 OV2640（200 万像素，最高 1600 × 1200）或 OV5640（500 万像素，最高 2592 × 1944） |
| 显示屏 | 0.96 英寸 SSD1306 OLED，128 × 64 |
| PIR 传感器 | AS312 |
| 麦克风 | 板载 I2S 麦克风 |
| 电源管理 | AXP2101 |
| 按钮 | BOOT、RESET、POWER |
| USB | 1 × Type-C |
| 电池 | JST 接口，支持锂电池 |

![T-Camera-S3 规格参数](/products/t-camera-series/t-camera-s3/index/image/t-camera-s3-info.jpg)

## 引脚图

<img src="/products/t-camera-series/t-camera-s3/index/image/t-camera-s3-pinout.jpg" alt="T-Camera-S3 引脚图" width=100%>

### 引脚映射

#### 摄像头

| OV2640   | XCLK   | SIOD  | SIOC  | VSYNC | HREF   | PCLK   | RESET  | Y2     | Y3     | Y4     | Y5     | Y6     | Y7     | Y8     | Y9    |
| :------: | :----: | :---: | :---: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :---: |
| ESP32-S3 | GPIO38 | GPIO5 | GPIO4 | GPIO8 | GPIO18 | GPIO12 | GPIO39 | GPIO14 | GPIO47 | GPIO48 | GPIO21 | GPIO13 | GPIO11 | GPIO10 | GPIO9 |

Y2 至 Y9 分别对应引脚图中的 Data2 至 Data9。

#### OLED 屏幕

| SSD1306  | SDA   | SCL   |
| :------: | :---: | :---: |
| ESP32-S3 | GPIO7 | GPIO6 |

#### PIR 传感器

| AS312    | OUT    |
| :------: | :----: |
| ESP32-S3 | GPIO17 |

#### 麦克风

| 麦克风   | DOUT   | SCLK   | WS     |
| :------: | :----: | :----: | :----: |
| ESP32-S3 | GPIO41 | GPIO40 | GPIO42 |

#### 电源管理

| AXP2101  | SDA   | SCL   | PMU_IRQ |
| :------: | :---: | :---: | :-----: |
| ESP32-S3 | GPIO7 | GPIO6 | GPIO2   |

SSD1306 和 AXP2101 共用 I2C 总线。

#### 按键

| Button   | BOOT  |
| :------: | :---: |
| ESP32-S3 | GPIO0 |

## 尺寸图

<!-- PCB 和外壳尺寸图。 -->

## 包装清单

![T-Camera-S3 包装清单](/products/t-camera-series/t-camera-s3/index/image/package-contents-1.jpg)

## 原理图

<!-- 可公开的原理图链接或图片。 -->

## 数据手册

<!-- SOC 和外设传感器数据手册链接。 -->

## 软件开发

* [LilyGo-Camera-Series GitHub 仓库](https://github.com/Xinyuan-LilyGO/LilyGo-Camera-Series)

### 依赖库

* [esp32-camera](https://github.com/espressif/esp32-camera)
* [Adafruit SSD1306](https://github.com/adafruit/Adafruit_SSD1306)

## 常见问题

## 版本迭代

| 版本 | 日期 | 说明 |
| --- | --- | --- |
| T-Camera-S3 V1.0 | 2022-12 | 初版发布 |
## 产品对比

| SKU | 摄像头 | 像素 | 特色 |
| :--: | :------ | :--: | :----- |
| `H591` | OV2640 | 200 万像素，最高 1600 × 1200 | 标准镜头 |
| `H644` | 鱼眼 OV2640 | 200 万像素，最高 1600 × 1200 | 鱼眼镜头，视野更宽，画面边缘可能出现桶形畸变 |
| `H626` | OV5640 | 500 万像素，最高 2592 × 1944 | 更高的图像分辨率 |
