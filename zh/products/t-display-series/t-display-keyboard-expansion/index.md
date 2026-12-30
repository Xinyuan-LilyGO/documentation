---
title: T-Display 键盘拓展
show_source: false
tags: Keyboard, TCA8418, BQ25896, BQ27220, DRV2605, XL9535, nRF9151, LTE-M, GNSS, T-Display-CM0, T-Display-K230
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-cm0?variant=53786417987765" />
<SkuBadge sku="K256-04" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-keyboard-expansion/index/image/t-display-keyboard-expansion-1.jpg', alt: 'T-Display 键盘拓展板正反面' },
  { src: '/products/t-display-series/t-display-keyboard-expansion/index/image/t-display-keyboard-expansion-2.jpg', alt: 'T-Display 键盘拓展触点和主板接口示意图' },
 ]" />

## 概述

T-Display 键盘拓展是一款可拆卸的实体键盘和电源拓展模块，可用于 **T-Display-CM0** 和 **T-Display-K230**。模块通过 3 × 8 拓展触点连接主板，增加 7 × 10 键盘矩阵、键盘背光控制、电池充电管理和电池电量检测功能。

该模块不是独立计算机。处理器、显示屏、软件环境和主板侧 GPIO 路由由宿主主板提供。可选的 **nRF9151** 版本增加 LTE-M / NB-IoT / NTN / DECT NR+ 调制解调器和 GNSS 功能（当前固件仓库主要面向 K230 主机侧集成）。

LILYGO 商店页面将该模块作为 T-Display CM0 的 **Keyboard Only** 版本销售，并提供 **With nRF9151** 和 **Without nRF9151** 两种风格选项。下单前请确认宿主主板、调制解调器选项和包装内配件。


## 快速开始

<ProductFirmwareFlasher />

### 安装拓展模块

1. 关闭宿主主板并断开 USB 电源。
2. 确认宿主主板和拓展模块的 3 × 8 触点方向一致。
3. 均匀对齐并压合触点，然后锁紧机械卡扣。
4. 如果使用 K230 电池位置，请按正确极性安装两个匹配的 21700 电芯，并打开电池开关。
5. 重新接通电源并启动宿主主板。

请勿带电插拔拓展触点。连接电池或 USB 电源时，请勿再向拓展模块接入外部 3.3 V 电源。

### T-Display-CM0

CM0 出厂软件提供 **Keyboard** 应用，支持 Shift 字符输入、Caps Lock 以及 `Fn + F4` / `Fn + F5` 键盘背光控制（见 [T-Display-CM0 README](https://github.com/Xinyuan-LilyGO/T-Display-CM0/blob/main/README_CN.md)）。CM0 的出厂镜像请参考 [LILYGO-UI/pi-gen GitHub 仓库](https://github.com/LILYGO-UI/pi-gen)。

### T-Display-K230

请使用 [T-Display-K230 GitHub 仓库](https://github.com/Xinyuan-LILYGO/T-Display-K230)中的板级镜像和 BSP。

### 通用软件

T-Display-CM0 与 T-Display-K230 均支持以下软件：

- [LILYGO-UI 组织](https://github.com/LILYGO-UI)：出厂桌面环境与应用
- [lilygo-linux-dtoverlays](https://github.com/Xinyuan-LilyGO/lilygo-linux-dtoverlays)：Linux 板级支持（[T-DisplayCM0](https://github.com/Xinyuan-LilyGO/lilygo-linux-dtoverlays/tree/master/boards/T-DisplayCM0) / [T-Display-K230](https://github.com/Xinyuan-LilyGO/lilygo-linux-dtoverlays/tree/master/boards/T-Display-K230)），包含 TCA8418、DRV2605L、XL9535 等驱动
- nRF9151 固件：出厂默认使用 `serial_modem_k230`，详见下方 [软件开发](#软件开发) 章节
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

- 7 × 10 矩阵实体键盘，使用 TCA8418 键盘控制器
- 支持键盘背光控制
- XL9535 I/O 扩展器，仅用于控制键盘的 3 颗用户自定义 LED 灯
- BQ25896 电池充电管理和 BQ27220 电池电量计
- 支持两个标准 21700 电池仓
- 通过 3 × 8 拓展接口连接 T-Display-CM0 和 T-Display-K230
- 可选 nRF9151，支持 LTE-M、NB-IoT、NTN、DECT NR+ 和 GNSS 功能
- 提供 USB-C 电源输入，支持 PD 9 V / 12 V 充电
- 支持 180° 机械旋转

## 产品参数

| 参数 | 值 |
| :------: | :---- |
| 键盘控制器 | TCA8418，7 × 10 矩阵，I2C 地址 `0x34` |
| 充电管理 | BQ25896，I2C 地址 `0x6B` |
| 电池电量计 | BQ27220，I2C 地址 `0x55` |
| 振动马达 | V1.1 增加 DRV2605L（I2C 地址 `0x5A`）振动马达驱动器和振动马达 |
| I/O 扩展器 | XL9535（I2C 地址 `0x20`），仅用于控制键盘的 3 颗用户自定义绿色 LED 灯（`LED36`–`LED38`：`P03` / `P04` / `P05`，低电平点亮） |
| 电池 | 2 个标准 21700 电池位置（V1.0 `K256-04-B` 为 1 个） |
| 主机接口 | 3 × 8 拓展触点；信号分配取决于宿主主板 |
| 可选调制解调器 | Nordic nRF9151；LTE-M / NB-IoT / NTN / DECT NR+ 和 GNSS 功能取决于安装版本和固件 |
| 键盘背光 | 由主机控制 |
| 电源输入 | USB-C 5 V，支持 PD 9 V / 12 V 充电 |
| 模块尺寸 | 暂未公开 |


## 引脚图

<img src="/products/t-display-series/t-display-keyboard-expansion/index/image/t-display-keyboard-expansion-2.jpg" alt="T-Display 键盘拓展接口引脚图" width=100%>


### 引脚映射

#### 键盘与指示灯

键盘拓展模块的外设共用同一条 `I2C` 总线。

| T-Display-CM0 | SDA | SCL | KEY_INT | KEY_RST | LED_PWM（背光） |
| :------: | :----: | :----: | :----: | :----: | :----: |
| T-Display-CM0 | CM0_SDA1 | CM0_SCL1 | GPIO23 | GPIO5 | GPIO12 |

| T-Display-K230 | SDA | SCL | KEY_INT | KEY_RST | LED_PWM（背光） |
| :------: | :----: | :----: | :----: | :----: | :----: |
| T-Display-K230 | GPIO47 | GPIO46 | GPIO42 | GPIO43 | GPIO52 / PWM4 |


> **注：** V1.1 底板的 `KEY_RST` 引脚改作 DRV2605L 使能 `MOT-EN`，TCA8418 复位脚不再连接，该引脚需保持高电平。

#### nRF9151 主机映射

| T-Display-CM0 | 使能 | 主机 TX → nRF9151 RX1（P0.26） | 主机 RX ← nRF9151 TX1（P0.27） |
| :------: | :----: | :----: | :----: |
| T-Display-CM0 | GPIO22 | GPIO0 | GPIO8 |

| T-Display-K230 | 使能 | 主机 TX → nRF9151 RX1（P0.26） | 主机 RX ← nRF9151 TX1（P0.27） |
| :------: | :----: | :----: | :----: |
| T-Display-K230 | GPIO2 | GPIO28（UART3 TX，/dev/ttyS3） | GPIO29（UART3 RX） |

#### T-Display-CM0 触点

CM0 的键盘拓展接口为 3 × 8 触点，信号排列如下；安装时请以 [CM0 拓展接口图](/products/t-display-series/t-display-cm0/index/image/t-display-cm0-expansion.jpg) 的物理朝向为准。

| 触点行 | 信号 1 | 信号 2 | 信号 3 | 信号 4 | 信号 5 | 信号 6 | 信号 7 | 信号 8 |
| :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| 1 | EXT_RXD0 | GND | 5V | 5V | 27 | SYS-VCC | CM0_SDA1 | GPIO5 |
| 2 | GPIO22 | GND | 3.3V | 5V | GND | SYS-VCC | GND | SYS-VCC |
| 3 | EXT_TXD0 | GND | 3.3V | 5V | GPIO4 | CM0_SCL1 | GPIO23 | GPIO12 |

#### I2C 器件

| 器件 | I2C 地址 | 位置 / 说明 |
| :----: | :------: | :-------------- |
| TCA8418 键盘控制器 | 0x34 | 键盘拓展模块，7 × 10 矩阵 |
| BQ25896 充电管理 | 0x6B | 键盘拓展模块 |
| BQ27220 电池电量计 | 0x55 | 键盘拓展模块 |
| XL9535 I/O 扩展器 | 0x20 | 键盘拓展模块，仅控制 3 颗用户自定义绿色 LED（P03 / P04 / P05，低电平点亮） |
| DRV2605L 振动马达驱动器 | 0x5A | 仅 V1.1 |

#### T-Display-K230 触点

K230 的 3 × 8 键盘对接触点信号如下：

| 触点行 | 信号 1 | 信号 2 | 信号 3 | 信号 4 | 信号 5 | 信号 6 | 信号 7 | 信号 8 |
| :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| 1 | GPIO6 | GND | 5V | 5V | nRF-14 | VCC | GPIO33 | GPIO43 |
| 2 | GPIO2 | GND | 3.3V | 5V | GND | VCC | GND | nRF-04 |
| 3 | GPIO5 | GND | 3.3V | 5V | nRF-13 | GPIO32 | GPIO46 | GPIO47 |

#### K230 侧主要功能信号

| T-Display-K230 | 键盘 I2C SDA | 键盘 I2C SCL | 键盘中断 | 键盘复位 | 键盘背光 | nRF9151 使能 | nRF9151 UART TX / RX（接口标识） |
| :------: | :----: | :----: | :----: | :----: | :----: | :----: | :----: |
| K230 | GPIO33 | GPIO32 | GPIO46 | GPIO43 | GPIO47 | GPIO2 | GPIO6 / GPIO5 |

#### nRF9151 主机映射注意事项

对于 T-Display-CM0，nRF9151 使能信号为 `GPIO22`，主机 UART 信号为 `GPIO0`（TX）和 `GPIO8`（RX）。

K230 运行时连接 nRF9151 的映射如下，详见 [T-Display-K230-nRF9151](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151)。

| nRF9151 主机映射 | 使能 / 电源控制 | K230 TX → nRF9151 RX | K230 RX ← nRF9151 TX |
| :------------------: | :-------------------: | :------------------: | :------------------: |
| K230 / nRF9151 | GPIO2（高电平使能调制解调器） | GPIO28 → P0.26 / UART1 RX | GPIO29 ← P0.27 / UART1 TX |

`nRF9151 UART2`（`P0.28` / `P0.29`）保留用于 `115200 8N1` 调试日志，不使用 RTS/CTS 硬件流控。键盘拓展触点表将 UART 信号标为 `GPIO5` / `GPIO6`，而运行时固件使用 `GPIO28` / `GPIO29`（`/dev/ttyS3`），修改接线或固件前请核对具体硬件版本的原理图、BSP 和设备树。




<!-- 待核对：请说明共享总线、电源使能和预留引脚。 -->
## 尺寸图

暂未公开

## 包装清单

<img src="/products/t-display-series/t-display-keyboard-expansion/index/image/T-Display_-K230_5.avif" alt="T-Display 键盘拓展包装清单" width=100%>

## 原理图

- [T-Display 键盘拓展 V1.1 底板原理图（双电池 / nRF9151）](/products/t-display-series/t-display-keyboard-expansion/index/hardware/T-Display-Keyboard-Expansion_V1.1_Schematic.pdf)
- [T-Display 键盘拓展 V1.1 底板原理图（单电池 / 外扩接口，无 nRF9151）](/products/t-display-series/t-display-keyboard-expansion/index/hardware/T-Display-Keyboard-Expansion_V1.1_Ext_Schematic.pdf)
- [T-Display 键盘拓展 V1.0 底板原理图（电源 / 电池 / nRF9151）](/products/t-display-series/t-display-keyboard-expansion/index/hardware/T-Display-Keyboard-Expansion_V1.0_Schematic.pdf)
- [T-Display 键盘拓展键盘子板原理图（V1.0 / V1.1 通用：TCA8418 / XL9535 / 背光）](/products/t-display-series/t-display-keyboard-expansion/index/hardware/T-Display-Keyboard-Expansion_Keyboard_Schematic.pdf)

## 数据手册

- [TCA8418 键盘控制器数据手册](/datasheet/tca8418.pdf)
- [BQ25896 充电管理数据手册](/datasheet/bq25896.pdf)
- [BQ27220 电池电量计数据手册](/datasheet/bq27220_en.pdf)
- [XL9535 I/O 扩展器数据手册](/datasheet/XL9535.pdf)
- [DRV2605L 振动马达驱动器数据手册](/datasheet/drv2605l.pdf)
- [nRF9151 产品规格书（V1.1）](/datasheet/nRF9151_PS_v1.1.pdf)

## 软件开发

- [T-Display-CM0 Linux 设备树叠加层和驱动](https://github.com/Xinyuan-LilyGO/lilygo-linux-dtoverlays/tree/master/boards/T-DisplayCM0)
- [T-Display-K230 Linux 设备树叠加层和驱动](https://github.com/Xinyuan-LilyGO/lilygo-linux-dtoverlays/tree/master/boards/T-Display-K230)
- [T-Display-K230-nRF9151 固件源码仓库](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151)

### nRF9151 固件源码与下载

nRF9151 固件源码统一维护在 [T-Display-K230-nRF9151](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151)（基于 NCS v3.4.0），包含两套应用固件配置：

| 固件配置 | 用途 | 源码地址 | 固件下载 / 获取方式 |
| :------: | :--- | :------- | :------------------ |
| `serial_modem_k230`（出厂默认） | 基于 Nordic Serial LTE Modem，适用于 CM0 / K230 Cellular 应用（LTE、SIM、GNSS、NMEA、nRF Cloud / A-GNSS 与 LED 控制） | [serial_modem_k230/](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151/tree/main/serial_modem_k230)（上游子模块 [ncs-serial-modem](https://github.com/nrfconnect/ncs-serial-modem)） | 从 [GitHub Releases](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151/releases) 下载 [v1.99.3 固件包（ZIP）](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151/releases/download/v1.99.3/t-display-nrf9151-v1.99.3.zip)，解压后使用 `v1.99.3/tfm_merged_v1.99.3.hex`。也可克隆仓库并运行 `./build_serial_modem.sh` 编译固件。 |
| `at_client_k230` | 基于 Nordic `at_client`，CM0 / K230 通用，适用于底层串口连通性与硬件 bring-up 调试 | [at_client_k230/](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151/tree/main/at_client_k230) | 当前 GitHub Releases 未单独提供预编译包，需克隆仓库源码并运行 `./build_at_client.sh` 编译生成 `tfm_merged.hex` |

> **注：** `tfm_merged.hex` 仅包含 TF-M 与 nRF9151 应用核固件，不包含底层蜂窝 Modem 固件包（`mfw_nrf91x1_*.zip`）。出厂默认已预烧录 LTE 底层固件 [mfw_nrf91x1_2.0.4.zip](https://nsscprodmedia.blob.core.windows.net/prod/software-and-other-downloads/sip/nrf91x1-sip/nrf91x1-lte-modem-firmware/mfw_nrf91x1_2.0.4.zip)；如需切换至 NTN 卫星通信等其他底层包，可前往 [Nordic nRF9151 下载页](https://www.nordicsemi.com/Products/nRF9151/Download) 获取。

### nRF9151 通讯协议

两套固件共用相同的 UART 物理链路与串口参数：

- **串口链路**：nRF9151 `UART1`（`TX1 = P0.27`、`RX1 = P0.26`）连接宿主主板串口（引脚见 [主机连接关系](#主机连接关系)）；`UART2`（`P0.29` / `P0.28`）保留用于调试日志输出。
- **串口参数**：`115200 bps`、`8N1`，**关闭硬件流控（无 RTS/CTS）**，行结束符支持 `CR`、`LF` 或 `CRLF`。
- **使能控制**：使能脚（CM0 `GPIO22` / K230 `GPIO2`）为高电平时启用 nRF9151，低电平关闭。

两套固件支持的通讯协议如下：

| 固件配置 | 通讯协议 | 支持范围与主要指令 | 协议参考文档 |
| :------: | :------- | :----------------- | :----------- |
| `serial_modem_k230` | 标准 nRF91 Modem AT 指令 + Nordic Serial LTE Modem（SLM）扩展 AT 指令 + K230 自定义 AT 指令 | 包含标准 `AT+` / `AT%`（蜂窝注册、SIM、系统模式等）、SLM `AT#` 功能组（SMS、MQTT、HTTP、CoAP、GNSS、nRF Cloud / A-GNSS、`AT#XNRFPROV` 设备配置与 `AT#XSMVER` 版本查询；当前禁用 UART DFU `AT#XDFU*`）及 K230 自定义指令：`AT#XNMEA=0` / `1`（开关 `#XGNSSNMEA` NMEA URC 输出）、`AT#XK230LED=0` / `1` / `2`（控制 `P0.23` LED 关闭 / 常亮 / 自动模式） | [K230 nRF9151 AT 命令说明](https://github.com/Xinyuan-LilyGO/T-Display-K230-nRF9151/blob/main/docs/AT_COMMANDS_CN.MD)、[Nordic nRF91 AT Commands Reference Guide v0.7.1](https://docs.nordicsemi.com/r/bundle/ref_at_commands_nrf91x1/page/ref/at_commands/intro_nrf91x1.html)、[ncs-serial-modem 上游文档](https://github.com/nrfconnect/ncs-serial-modem/tree/main/doc/app) |
| `at_client_k230` | 标准 nRF91 Modem AT 指令透传（`CONFIG_AT_HOST_LIBRARY`） | 直接在 UART1 与 nRF9151 Modem 核之间透传标准 `AT` / `AT+` / `AT%` 指令及响应（如 `AT+CFUN`、`AT+CPIN?`、`AT+CEREG?`、`AT%XSIM?`、`AT+CGMR`）；不包含 SLM `AT#` 高层应用扩展协议与 K230 自定义指令 | [Nordic nRF91 AT Commands Reference Guide v0.7.1](https://docs.nordicsemi.com/r/bundle/ref_at_commands_nrf91x1/page/ref/at_commands/intro_nrf91x1.html) |

## 常见问题

* **Q. 这是旧版 T-Display-Keyboard 吗？**<br>
  A. 不是。本页记录的是适用于 T-Display-CM0 和 T-Display-K230 的可拆卸键盘拓展模块。现有的 [T-Display-Keyboard 文档](../t-display-keyboard/)描述的是另一款基于 ESP32、集成键盘外壳的 T-Display 产品。

* **Q. 安装键盘后是否自动获得 LTE 或 GNSS？**<br>
  A. 不会。LTE 和 GNSS 需要选择带 nRF9151 的版本，并使用对应的主机侧固件。当前 nRF9151 固件仓库仅覆盖 K230 集成方式，暂不提供 CM0 固件教程。

* **Q. 键盘没有被识别时应检查什么？**<br>
  A. 断电后重新压合 3 × 8 拓展触点，确认宿主主板对应的安装方向，然后扫描宿主 I2C 总线。键盘控制器 I2C 地址为 `0x34`。K230 侧键盘 I2C 总线为 `GPIO33`（SDA）/ `GPIO32`（SCL），中断为 `GPIO46`，复位为 `GPIO43`。

* **Q. K230 上的 nRF9151 没有响应时应检查什么？**<br>
  A. 确认调制解调器使能信号为高电平、K230 镜像已启用 `/dev/ttyS3`，并且关闭硬件流控。然后对照接口标注的 `GPIO5` / `GPIO6` 与固件运行时使用的 `GPIO28` / `GPIO29` 映射，结合实际硬件版本逐项核对。

## 版本迭代

键盘拓展 PCB 分为 V1.0 和 V1.1 两个硬件版本（键盘子板未变更，V1.1 仅更新底板），其硬件配置与商店页面中的 **Keyboard Only**、**With nRF9151** 和 **Without nRF9151** 销售选项相互独立。V1.0 PCB 配置 nRF9151、BQ25896、PD 快充、TCA8418 键盘控制器和双电池；V1.1 底板在此基础上增加 DRV2605L 振动马达驱动器和振动马达，并优化了 5 V 升压供电隔离开关与 GNSS 天线独立 LDO 供电。

| 产品版本 | SKU | 功能配置 |
| :-------: | :--: | :------- |
| V1.0 | `K256-04` | 全功能版本 |
| V1.0 | `K256-04-A` | 不安装 nRF9151 |
| V1.0 | `K256-04-B` | 不安装 nRF9151；去掉一个电池位置，并将该位置改为扩展接口 |
| V1.1 | `K256-04` | 全功能版本；增加 DRV2605L 振动马达驱动器和振动马达 |
| V1.1 | `K256-04-A` | 不安装 nRF9151；增加 DRV2605L 振动马达驱动器和振动马达 |


## 兼容主板

| 宿主主板 | 拓展接口 | 键盘和电源功能 | nRF9151 资料 |
| :------: | :------: | :------------: | :----------: |
| T-Display-CM0 | 3 × 8 键盘拓展触点 | TCA8418、XL9535（控制 3 颗用户自定义 LED）、BQ25896 和 BQ27220 | 暂未提供 CM0 主机侧运行时集成说明 |
| T-Display-K230 | 3 × 8 键盘对接触点 | TCA8418、XL9535（控制 3 颗用户自定义 LED）、BQ25896 和 BQ27220 | 提供 K230 侧 UART、使能 GPIO、编译、烧录和测试说明 |

主板侧触点方向请分别参考 [T-Display-CM0 文档](../t-display-cm0/) 和 [T-Display-K230 文档](../t-display-k230/)。两款主板虽然使用相同的机械拓展形式，但触点信号定义分别以宿主主板为准。


## 产品对比

| 版本 | SKU | TCA8418 键盘 | PD 快充 | BQ25896 充电管理 | 电池数量 | nRF9151 GPS & NB-IoT | DRV2605 和振动马达 |
| :--: | :-: | :----------: | :-----: | :--------------: | :------: | :------------------: | :----------------: |
| V1.0 | K256-04 | ✅ | ✅ | ✅ | 2 | ✅ | ❌ |
| V1.0 | K256-04-A | ✅ | ✅ | ✅ | 2 | ❌ | ❌ |
| V1.0 | K256-04-B | ✅ | ✅ | ✅ | 1 | ❌ | ❌ |
| V1.1 | K256-04 | ✅ | ✅ | ✅ | 2 | ✅ | ✅ |
| V1.1 | K256-04-A | ✅ | ✅ | ✅ | 2 | ❌ | ✅ |

> **注：** V1.0 `K256-04-B` 去掉了一个电池位置，并将该位置改为扩展接口。
