---
title: LILYGO T-Radar
show_source: false
tags: Radar, 60GHz, A121, HighPrecision, IoT, Sensing
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-radar" />
<SkuBadge sku="H746" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-radar/index/image/t-radar-1.jpg', alt: 'T-Radar 正面图' },
  { src: '/products/other/t-radar/index/image/t-radar-set.jpg', alt: 'T-Radar 安装示意图' },
  { src: '/products/other/t-radar/index/image/t-radar-pin.jpg', alt: 'T-Radar 引脚图' }
]" />

## 概述

**LILYGO T-Radar V1.0** 是一款基于 **60GHz A121 雷达芯片**的高精度接近检测扩展板，采用**脉冲相干雷达（PCR）技术**，可实现**最远 20 米**的距离测量，具备**毫米级绝对精度**与**微米级相对精度**，适用于高精度运动感知、材质识别、物体追踪及生命体征检测等多元场景。T-Radar 需要连接外部主控板，主控负责供电、通信和数据处理，模块不能独立运行应用。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="t-radar" />

### 安装步骤

1. **硬件连接**：将 T-Radar 通过排针接口连接到兼容的 LILYGO 主板（如 T3、T-Beam 等），确保主板提供足够的 IO 口和电源（3.3V/5V）
2. **软件配置**：下载并安装雷达驱动库，通过 I²C 或 SPI 接口初始化雷达模块，配置测量模式（距离、运动、生命体征等）
3. **数据获取**：读取雷达返回的距离、速度或生命体征数据，根据需求进行数据滤波与算法处理
### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->


## 相关视频

<!-- 待核对：请补充权威产品信息。 -->

## 主要特性

- 高精度测距：绝对精度达毫米级，相对精度达微米级
- 远距探测：最大测量范围 20 米
- 多功能雷达：支持运动检测、材质分类、物体追踪、呼吸与心率监测
- 即插即用：兼容多种 LILYGO 主板（需充足外部 IO）
- 工业级设计：适用于科研、医疗、运动与工程测量

## 产品参数

| 项目 | 参数 |
| :-- | :-- |
| 雷达芯片 | A121 60GHz 脉冲相干雷达（PCR） |
| 最大测量距离 | 20 米 |
| 绝对精度 | 毫米级（mm） |
| 相对精度 | 微米级（µm） |
| 接口类型 | 标准扩展板接口 |
| 供电电压 | 3.3V / 5V（依主板而定） |
| 通信接口 | I²C / SPI（可通过跳线配置） |
| 宿主主板 | 需兼容的 LILYGO 主板 |
| 适用场景 | 运动感知、材质识别、工程测量、医疗检测 |

### 套件内容

- T-Radar V1.0 扩展板 ×1
- 排针（可选焊接）×1 套
- 螺丝与固定配件 ×1 套
- 快速使用指南 ×1

## 引脚图
<img src="/products/other/t-radar/index/image/t-radar-pin.jpg" alt="T-Radar 引脚图" width=100%>




### 接口说明

官方引脚图按从上到下顺序标注了板上排针和侧面连接器两组接口信号：

#### 板上排针

| 针脚 | 信号 | 说明 |
| :--: | :--: | :-- |
| 1 | 3V3 | 3.3 V 电源输入 |
| 2 | GND | 地 |
| 3 | CS | SPI 片选 |
| 4 | CLK | SPI 时钟 |
| 5 | MISO | SPI 主入从出 |
| 6 | MOSI | SPI 主出从入 |
| 7 | INTERRUPT | 雷达中断 |
| 8 | ENABLE | 模块使能 |

#### 侧面连接器

| 针脚 | 信号 | 说明 |
| :--: | :--: | :-- |
| 1 | VIN | 电源输入 |
| 2 | CS | SPI 片选 |
| 3 | CLK | SPI 时钟 |
| 4 | MISO | SPI 主入从出 |
| 5 | MOSI | SPI 主出从入 |
| 6 | INT | 雷达中断（丝印标为 INTERRUPT） |
| 7 | EN | 模块使能（丝印标为 ENABLE） |
| 8 | GND | 地 |

> 外部 MCU 的 GPIO 编号由所选主控决定。请在外部主控工程中为 SPI、中断和使能信号分配合适的 GPIO，并确认供电与电平兼容性。

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单


![包装清单图片 1](/products/other/t-radar/index/image/package-contents-1.jpg)


## 原理图

<!-- 待核对：请补充权威产品信息。 -->

## 数据手册

* [A121 数据手册](/datasheet/A121.pdf)
* [A121 测距检测器用户指南](/datasheet/A121-distance.pdf)
* [A121 存在检测器用户指南](/datasheet/A121-presence.pdf)

## 软件开发

<!-- 待核对：请补充权威产品信息。 -->

## 常见问题

* **Q. T-Radar 是否可以在室外使用？**<br>
  A. 可以，60GHz 雷达受天气影响较小，但强雨雪可能对信号有轻微衰减。

* **Q. 是否支持多目标检测？**<br>
  A. 当前版本主要用于单目标高精度测距与跟踪，多目标识别需结合算法处理。

* **Q. 最大刷新率是多少？**<br>
  A. 取决于主控芯片与通信接口，通常可支持 100Hz 以上的数据更新率。

* **Q. 能否检测玻璃或墙壁后的物体？**<br>
  A. 雷达可穿透非金属薄层，但金属材质会完全阻挡信号。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-Radar_V1.0 | — | 初始版本 |
