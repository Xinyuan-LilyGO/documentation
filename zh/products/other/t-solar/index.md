---
title: LILYGO T-Solar
show_source: false
tags: Solar, Lowpower
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-solar-kit" />
<SkuBadge sku="K267" />

<ImageGallery :columns="3" :images="[
  { src: '/products/other/t-solar/index/image/t-solar-1.jpg', alt: 'T-Solar 正面图' },
  { src: '/products/other/t-solar/index/image/t-solar-set.jpg', alt: 'T-Solar 安装示意图' },
  { src: '/products/other/t-solar/index/image/t-solar-all.jpg', alt: 'T-Solar 套件全貌' }
]" />

## 概述

**T-Solar Kit** 是一款专为户外物联网设备设计的太阳能充电扩展解决方案，为各类低功耗户外设备（如环境传感器、农业监测站、野外定位终端等）提供稳定可靠的离网供电，支持广泛兼容 T3、T-Beam、T-Echo Lite 等主流 IoT 主板。它是供电扩展套件，不包含用于运行应用的主控，需连接兼容主板才能工作。

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher />

### 安装步骤

1. **连接太阳能板**：将太阳能板的 JST2.0 接口连接到扩展板
2. **固定扩展板**：使用附赠的 M4/M5 螺丝将扩展板固定在设备上
3. **连接主板**：将扩展板的输出端连接到兼容主板
4. **部署测试**：将太阳能板朝向阳光，检查充电状态

### 天线安装选项

- **M12 接口：** <img src="/products/other/t-solar/index/image/t-solar-m12.jpg" alt="M12转接头" width=100%>
- **M16 接口：** <img src="/products/other/t-solar/index/image/t-solar-m16.jpg" alt="M16转接头" width=100%>
### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->


## 相关视频

- [搭配 T3、T-Beam、T-Echo Lite 或 T-SIM 使用 T-Solar](https://www.youtube.com/watch?v=XsTiWup02gw)

## 主要特性

- 智能充电管理：支持 4.4~6V 宽电压输入，兼容峰值功率 5.4W 太阳能板
- 标准 JST2.0 接口，即插即用
- SUS304 不锈钢配件，适合户外恶劣环境
- 全配件套件：包含安装螺丝、垫圈和转接头
- 广泛兼容 T3、T-Beam、T-Echo Lite 等主板
- 供电扩展套件，需连接兼容主板，不独立运行应用

## 产品参数

<img src="/products/other/t-solar/index/image/t-solar-board-info.jpg" alt="T-Solar 信息图" width=100%>

### 太阳能板参数

| 参数 | 数值 |
| :-- | :-- |
| 峰值功率 (Pmax) | 5.4W |
| 峰值电压 (Vmp) | 5.7V |
| 峰值电流 (Imp) | 947mA |
| 开路电压 (Voc) | 6.9V |
| 短路电流 (Isc) | 994mA |

### 套件内容

- T-Solar 充电扩展板 ×1
- 太阳能板连接线（JST2.0 接口）
- M4×8×7 机器螺丝 ×2
- M5×10 平头自攻螺丝 ×2
- SUS304 不锈钢垫圈 ×2
- IPEX 转接头（M12/M16 可选）

## 引脚图

### 接口说明

> **待核对：** 当前仓库的信息图仅给出太阳能板参数和兼容主板，未标出 JST2.0 接口的针脚定义或主控 GPIO。暂不推断接口极性和 GPIO 映射。

## 尺寸图

<!-- 待核对：请补充权威产品信息。 -->

## 包装清单

- 2 × 支架（200 mm）
- 2 × 固定环（0–300 mm）
- 4 × 螺钉


![包装清单图片 1](/products/other/t-solar/index/image/package-contents-1.jpg)

![包装清单图片 2](/products/other/t-solar/index/image/package-contents-2.png)

## 原理图

<!-- 待核对：请补充权威产品信息。 -->

## 数据手册

<!-- 待核对：请补充权威产品信息。 -->

## 软件开发

<!-- 待核对：请补充权威产品信息。 -->

## 常见问题

* **Q. 可以连接更大功率的太阳能板吗？**<br>
  A. 本产品设计为 5.4W 峰值输入，不建议使用功率超过 6W 的太阳能板。

* **Q. 在阴雨天能否正常工作？**<br>
  A. 扩展板支持 4.4V 低压输入，在弱光环境下仍能保持充电，但效率会降低。

* **Q. 支持哪些类型的电池？**<br>
  A. 支持 3.7V 锂离子/锂聚合物电池，内置智能充电保护电路。

* **Q. 安装需要特殊工具吗？**<br>
  A. 套件包含所有必需配件，只需准备一把十字螺丝刀即可完成安装。

## 版本迭代

| Version | Update date | Update description |
| :-----: | :---------: | :---------------- |
| T-Solar-Kit_V1.0 | — | 初始版本 |
