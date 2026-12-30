---
title: T5-E-Paper-Basic
show_source: false
tags: ESP32-S3, E-Paper, 4.7-inch, AXP2602, XL9555, M5GFX, Wi-Fi, Bluetooth LE, TF Card
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t5-e-paper-basic?variant=53532550430901" />
<SkuBadge sku="H822" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t5-series/t5-e-paper-basic/index/image/t5-e-paper-basic-1.jpg', alt: 'T5-E-Paper-Basic 正反面' },
  { src: '/products/t5-series/t5-e-paper-basic/index/image/t5-e-paper-basic-2.jpg', alt: 'T5-E-Paper-Basic 双机斜视图' },
]" />

## 概述

LILYGO T5 e-Paper Basic 是一款基于 ESP32-S3 的大尺寸并口电子纸开发板。官方仓库提供电子纸屏、XL9555 IO 扩展、SD 卡、Wi-Fi、AXP2602 电量计、出厂测试和电子工牌等 PlatformIO 示例。仓库版本表标注为 4.7 英寸级 960 x 540 电子纸屏；出厂测试程序还包含通过 `FACTORY_TEST_PANEL_1216X684` 选择的 1216 x 684 面板配置。

## 快速开始

[查看 T5-E-Paper-Basic 快速开始指南](./quick-start)

| 示例仓库 | PlatformIO | Arduino IDE | 说明 |
| :---: | :---: | :---: | :--- |
| [T5-E-Paper-Basic](https://github.com/Xinyuan-LilyGO/T5-E-Paper-Basic) | 支持 | 手动配置 | 包含屏幕、SD 卡、Wi-Fi、AXP2602、出厂测试和电子工牌示例 |

<ProductFirmwareFlasher />

### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->


## 相关视频

<!-- 产品及教程视频将在可用后补充。 -->

## 主要特性

- ESP32-S3 主控，16 MB Flash
- 8-bit 并口 EPD
- 标准屏幕配置为 960 x 540
- 出厂测试可选 1216 x 684 屏幕配置
- I2C 设备包括 AXP2602 电量计和 XL9555 IO 扩展芯片
- 通过 SPI 连接 TF / SD 卡
- ESP32-S3 提供 2.4 GHz Wi-Fi 和 Bluetooth LE
- USB-C、USB CDC 和下载接口
- USB-C 和单节锂电池供电接口

## 产品参数

| 参数 | 值 |
| --- | --- |
| MCU | ESP32-S3 |
| Flash | 16 MB |
| 屏幕总线 | 8-bit 并口 EPD |
| 标准屏幕配置 | 960 x 540 |
| 出厂测试屏幕配置 | 1216 x 684（可选） |
| I2C 设备 | AXP2602 电量计、XL9555 IO 扩展芯片 |
| 存储 | 通过 SPI 连接 TF / SD 卡 |
| 无线功能 | ESP32-S3 提供 2.4 GHz Wi-Fi 和 Bluetooth LE |
| USB | USB-C、USB CDC 和下载接口 |
| 供电 | USB-C 和单节锂电池接口 |

## 引脚图

<!-- 待核对：请补充权威引脚图。 -->

### 引脚映射

#### I/O 扩展器

| XL9555   | SDA   | SCL   | INT   |
| :------: | :---: | :---: | :---: |
| ESP32-S3 | GPIO3 | GPIO2 | GPIO1 |

#### 电量计

| AXP2602  | SDA   | SCL   | INT    |
| :------: | :---: | :---: | :----: |
| ESP32-S3 | GPIO3 | GPIO2 | GPIO21 |

XL9555、AXP2602 和外接 I2C 设备共用 GPIO3、GPIO2。

#### 电子墨水屏

| EPD      | D0    | D1     | D2    | D3     | D4    | D5     | D6    | D7     | XSTL   | XLE    | XCL    | SPV    | CKV    | EPD_PWR | BST_EN |
| :------: | :---: | :----: | :---: | :----: | :---: | :----: | :---: | :----: | :----: | :----: | :----: | :----: | :----: | :-----: | :----: |
| ESP32-S3 | GPIO6 | GPIO14 | GPIO7 | GPIO12 | GPIO9 | GPIO11 | GPIO8 | GPIO10 | GPIO13 | GPIO15 | GPIO16 | GPIO17 | GPIO18 | GPIO45  | GPIO46 |

GPIO45 控制显示屏逻辑电源，GPIO46 控制升压电路。

#### TF 卡

| TF       | MOSI   | SCK    | MISO   | CS     | Card Detect |
| :------: | :----: | :----: | :----: | :----: | :---------: |
| ESP32-S3 | GPIO38 | GPIO39 | GPIO40 | GPIO47 |             |
| XL9555   |        |        |        |        | P05         |

#### 按键

| Button   | BOOT  | KEY6    | KEY7  | KEY1  | KEY2  | KEY3  | KEY4  | KEY5  |
| :------: | :---: | :-----: | :---: | :---: | :---: | :---: | :---: | :---: |
| ESP32-S3 | GPIO0 | CHIP_PU | GPIO1 |       |       |       |       |       |
| XL9555   |       |         |       | P00   | P01   | P02   | P03   | P04   |

KEY6 是复位键。KEY7 与 XL9555 中断共用 GPIO1。P00 至 P05 为 XL9555 扩展端口。

## 尺寸图

<img src="/products/t5-series/t5-e-paper-basic/index/image/t5-e-paper-basic-3.jpg" alt="T5-E-Paper-Basic 尺寸图" width=100%>

## 包装清单


> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

- [T5-E-Paper-Basic 原理图](/products/t5-series/t5-e-paper-basic/index/hardware/T5-e-Paper-Basic.pdf)

## 数据手册

- [E0470A03-AF-S 屏幕规格书](/datasheet/E0470A03-AF-S_RevA.pdf)
- [E0470A01-AF-CF 屏幕规格书](/datasheet/E0470A01-AF-CF_A.pdf)
- [AXP2602 设计指南](/datasheet/AXP2602_Design_Guide_V1.0.pdf)

## 软件开发

- [T5-E-Paper-Basic GitHub 仓库](https://github.com/Xinyuan-LilyGO/T5-E-Paper-Basic)
- [M5GFX](https://github.com/m5stack/M5GFX)
- [SensorLib](https://github.com/lewisxhe/SensorLib)
- [预编译出厂固件](https://github.com/Xinyuan-LilyGO/T5-E-Paper-Basic/tree/master/firmware)

## 常见问题

* **Q. 屏幕无显示怎么办？**<br>
  A. 检查电子纸排线、USB 供电、板卡定义和面板分辨率配置。

* **Q. 屏幕出现横线或严重残影怎么办？**<br>
  A. 重新上电，检查屏幕排线，并等待完整刷新结束。

* **Q. SD 卡无法识别怎么办？**<br>
  A. 使用 FAT32 格式，并检查 GPIO38、GPIO39、GPIO40、GPIO47 及 XL9555 `P05` 卡检测信号。

* **Q. Wi-Fi 扫描不到热点怎么办？**<br>
  A. 使用 2.4 GHz 热点。ESP32-S3 不支持仅 5 GHz 的网络。

* **Q. 按键没有反应怎么办？**<br>
  A. 检查 GPIO2/GPIO3 的 I2C 连接，以及 XL9555 `P00` 至 `P04`。

* **Q. 无法上传程序怎么办？**<br>
  A. 手动进入下载模式，并更换支持数据传输的 USB 线。

## 版本迭代

<!-- GitHub 仓库暂未提供版本历史记录。 -->
| 版本 | 发布日期 | 更新说明 |
| :--: | :------: | :------: |
| — | — | 待补充，等待权威资料核对。 |
