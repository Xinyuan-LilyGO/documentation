---
title: LILYGO T-BHI260AP
show_source: false
tags: BHI260AP, IMU, AI, Motion, Sensor
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-bhi260ap" />
<SkuBadge sku="H769" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-bhi260ap/index/image/t-bhi260ap-1.jpg', alt: 'T-BHI260AP 正面图' },
  { src: '/products/other/t-bhi260ap/index/image/t-bhi260ap-2.jpg', alt: 'T-BHI260AP 实物图' },
  { src: '/products/other/t-bhi260ap/index/image/t-bhi260ap-3.jpg', alt: 'T-BHI260AP 参数图' }
]" />

## 概述

T-BHI260AP 是一款集成自学习 AI 算法与 6 轴 IMU（加速度计 + 陀螺仪）的多功能运动监测模块，支持实时行人定位追踪、个性化健身数据分析（动作标准度、卡路里消耗）及游泳专项指标记录（泳姿效率、划频等），适用于跑步、游泳及日常健康管理。模块通过 I2C 接口和 INT 信号向外部主控提供传感器数据，不包含可供用户独立运行应用的宿主主控。外部主控负责数据处理以及与手机或其他平台的连接。


## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-bhi260ap" />

### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- BHI260AP：集成 AI 算法的 6 轴 IMU（加速度计 + 陀螺仪）
- 自学习 AI 算法，支持运动识别与个性化分析
- 实时行人定位追踪，游泳专项指标记录
- 防水设计，低功耗
- I2C（SDA/SCL）接口和 INT 中断，需由外部主控读取传感器数据

## 产品参数

| 组件 | 描述 |
| :--: | :--: |
| 传感器 | BHI260AP（6轴 IMU + AI） |
| 功能 | 运动监测、行人定位、健身数据分析 |
| 主机接口 | I2C（SDA/SCL）和 INT，需外部主控 |
| 尺寸 | 11 × 6 × 2 mm |

## 引脚图

<img src="/products/other/t-bhi260ap/index/image/t-bhi260ap-1.jpg" alt="T-BHI260AP 模块接口引脚" width=100%>

### 接口说明

按图中从上到下顺序，模块侧面 5 个焊盘信号如下：

| 针脚 | 信号 | 说明 |
| :--: | :--: | :-- |
| 1 | SDA | I2C 数据 |
| 2 | SCL | I2C 时钟 |
| 3 | 3V3 | 3.3 V 电源输入 |
| 4 | GND | 地 |
| 5 | INT | 传感器中断 |

> 外部 MCU 的 GPIO 编号由所选主控决定。请在外部主控工程中为 I2C 和中断信号分配合适的 GPIO，并确认 3.3 V 电平兼容性。

## 尺寸图

<img src="/products/other/t-bhi260ap/index/image/t-bhi260ap-dimensions.jpg" alt="T-BHI260AP 尺寸图" width=100%>

## 包装清单


![包装清单图片 1](/products/other/t-bhi260ap/index/image/package-contents-1.jpg)


## 原理图

<!-- 待核对：请补充权威产品信息。 -->

## 数据手册

<!-- 待核对：请补充权威产品信息。 -->

## 软件开发

<!-- 待核对：请补充权威产品信息。 -->


## 常见问题

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :----------------: |
| T-BHI260AP_V1.0 | — | 初始版本 |


## 应用参考

| 产品 | 链接 |
| :-- | :-- |
| T-Deck | [T-Deck](https://lilygo.cc/products/t-deck) |
| T-Display-S3 | [T-Display-S3](https://lilygo.cc/products/t-display-s3) |
| T-Display-S3-Pro | [T-Display-S3-Pro](https://lilygo.cc/products/t-display-s3-pro) |
| T-Echo | [T-Echo](https://lilygo.cc/products/t-echo-lilygo) |
