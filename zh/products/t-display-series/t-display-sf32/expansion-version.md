---
title: 拓展版本说明
show_source: false
tags: SF32LB52X, Keyboard, GNSS, L76K
---

# {{ $frontmatter.title }}

## 概述

T-Display SF32 的 GNSS 功能位于键盘拓展模块上，不是 T-Display SF32 主板自带的独立 GNSS 功能。需要使用 L76K 多星座 GNSS 时，请确认设备已安装对应的键盘拓展模块。

## 键盘拓展模块

键盘拓展模块用于为 T-Display SF32 增加实体键盘、定位和环境感测功能，适合手持输入、定位记录、物联网节点、户外通信和便携式数据采集等应用。

## 主要功能

- L76K 多星座 GNSS，支持 GPS、GLONASS、北斗、QZSS
- 8×8 矩阵键盘接口
- TCA8418 键盘控制器
- AW21009 键盘背光 LED 驱动
- BME280 温湿度气压传感器
- AW86224 振动马达驱动与 VSMY14940 红外发射器

## 功能归属

| 功能 | 所在位置 |
| :--: | :--: |
| SF32LB52X 主控 | T-Display SF32 主板 |
| 2.16 英寸 AMOLED 屏幕 | T-Display SF32 主板 |
| SX1262 LoRa | T-Display SF32 主板 |
| BHI260AP 六轴 IMU | T-Display SF32 主板 |
| BME280 温湿度气压传感器 | 键盘拓展模块 |
| AW86224 振动马达驱动 | 键盘拓展模块 |
| VSMY14940 红外发射器 | 键盘拓展模块 |
| L76K GNSS | 键盘拓展模块 |
| TCA8418 键盘控制器 | 键盘拓展模块 |
| AW21009 键盘背光驱动 | 键盘拓展模块 |

## 原理图

* [T-SF32-Keyboard V1.0 原理图](/products/t-display-series/t-display-sf32/index/hardware/T-SF32-Keyboard-V1.0.pdf)

## 数据手册

* [L76K GNSS 规格书](/datasheet/L76KB-A58.pdf)
* [AW21009 LED 驱动数据手册](/datasheet/AW21009QNR.pdf)
