---
title: T-Display SF32
show_source: false
tags: SF32LB52X, AMOLED, LoRa, BLE 5.3, IMU, AIoT
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/t-display-sf32?variant=52831565643957" />
<SkuBadge sku="H782" />

<ImageGallery :columns="3" :images="[
  { src: '/products/t-display-series/t-display-sf32/index/image/t-display-sf32-1.jpg', alt: 'T-Display SF32 正面' },
  { src: '/products/t-display-series/t-display-sf32/index/image/t-display-sf32-2.jpg', alt: 'T-Display SF32 背面' },
  { src: '/products/t-display-series/t-display-sf32/index/image/t-display-sf32-info.jpg', alt: 'T-Display SF32 产品信息' },
]" />

## 概述

T-Display SF32 是一款基于 SiFli **SF32LB52X** 超低功耗 AIoT MCU 的开发板，面向智能可穿戴、智能家居、工业传感和 IoT 应用。主板集成 2.16 英寸 AMOLED 显示屏、SX1262 LoRa、BHI260AP 六轴 IMU、24 位音频和电池充电管理电路；L76K 多星座 GNSS 与 BME280 温湿度传感器位于可选键盘拓展模块上。双核 Arm Cortex-M33 big.LITTLE 架构（HCPU @ 192 MHz + LCPU @ 24 MHz）内置 ePicasso 2.5D 图形引擎，在极低功耗下实现丰富 UI 渲染。

<a href="/zh/products/t-display-series/t-display-sf32/expansion-version.html">拓展版本说明</a>

## 快速开始

> 详细步骤请参阅同目录的[快速开始指南](quick-start.md)。

<ProductFirmwareFlasher product-id="T-Display SF32" />

### SDK 安装

**Windows**

参考 [SlFli-SDK-Lilygo Windows 安装指南](https://github.com/Xinyuan-LilyGO/SlFli-SDK-Lilygo/blob/master/readme.md)。

**Linux / macOS**

参考 [SIFLI-SDK Unix 安装指南](https://docs.sifli.com/projects/sdk/v2.4/sf32lb52x/quickstart/install/script/unix.html)。

### 编译与烧录（PowerShell）

```powershell
cd SIFLI\T-Display-SF32\examples\rt_os\rt_driver\project
scons --board=t-display-sf32_hcpu -j8
build_t-display-sf32_hcpu\uart_download.bat
```

编译完成后运行 `uart_download.bat`，输入设备 COM 口编号即可烧录。

> **注意：** 若设备未被识别，请从 `tools/VisualCppRedist_54_Setup.7z` 安装 C++ 驱动。
### 示例应用

<!-- 待核对：请补充该产品的权威示例链接，或标记为不适用。 -->

### PlatformIO

<!-- 待核对：请补充 PlatformIO 配置，或标记为不适用。 -->

### Arduino

<!-- 待核对：请补充 Arduino 配置，或标记为不适用。 -->

### 开发平台

<!-- 待核对：请补充支持的开发平台，或标记为不适用。 -->


## 相关视频

- [T-Display SF32 固件烧录教程](https://www.youtube.com/watch?v=0LFTMI4kLlg)
- [T-Display SF32 开发板介绍](https://www.youtube.com/watch?v=0uM5Ps6N97k)
- [T-Display SF32 套件展示](https://www.youtube.com/watch?v=UxLO6M-syEQ)
- [T-Display SF32 天线选项](https://www.youtube.com/watch?v=gE6ysDnEvYY)

## 主要特性

- SF32LB52X 双核 Arm Cortex-M33 big.LITTLE：HCPU @ 192 MHz（787 CoreMark）+ LCPU @ 24 MHz
- ePicasso 2.5D 高性能图形引擎
- 2.16 英寸 AMOLED 显示屏（CO5300）+ CST9220 电容触摸
- 双模蓝牙 5.3（BLE 5.3 + 经典蓝牙），支持 BLE Audio，接收灵敏度 −100 dBm
- SX1262 LoRa 模块（868 / 915 MHz，低功耗）
- 键盘拓展模块提供 L76K 多星座 GNSS（GPS、GLONASS、北斗、QZSS）
- BHI260AP 六轴 IMU（加速度计 + 陀螺仪）
- 键盘拓展模块提供 BME280 温湿度气压传感器
- 24 位音频 ADC/DAC，支持蓝牙音频流；板载 NS4150B 功放（PA），支持扬声器输出及 3.5 mm 耳机接口
- 键盘拓展模块提供 AW86224 振动马达驱动与 VSMY14940 红外发射器
- 键盘拓展模块提供 TCA8418 + AW21009 8×8 矩阵键盘接口
- SGM41562B 电池充电管理
- MicroSD 卡槽（SDHC/SDXC）
- 16 MB Flash + 8 MB PSRAM
- 45 路 GPIO，I2C ×4，SPI ×2，UART，JTAG/SWD，Type-C USB

## 产品参数

| 参数 | 值 |
| :--: | :--: |
| 主控 | SF32LB52X |
| 架构 | Arm Cortex-M33 STAR-MC1 big.LITTLE |
| HCPU | 192 MHz，787 CoreMark |
| LCPU | 24 MHz |
| SRAM | 576 kB（512 kB + 64 kB） |
| Flash | 16 MB |
| PSRAM | 8 MB |
| 显示屏 | 2.16 英寸 AMOLED（CO5300） |
| 触摸 | CST9220 电容触摸 |
| 蓝牙 | BLE 5.3 + 经典蓝牙，BLE Audio |
| LoRa | SX1262，868 / 915 MHz |
| GNSS | 键盘拓展模块：L76K（GPS / GLONASS / 北斗 / QZSS） |
| IMU | BHI260AP，六轴 |
| 温湿度气压 | 键盘拓展模块：BME280 |
| 音频 | 24 位 ADC/DAC，板载 NS4150B 功放（PA），扬声器输出，3.5 mm 耳机接口 |
| 充电 | SGM41562B 电池充电管理 |
| 存储 | MicroSD（SDHC/SDXC） |
| USB | Type-C |
| GPIO | 45 路 |
| 工作电压 | 3.2 V – 4.7 V |

## 引脚图

<img src="/products/t-display-series/t-display-sf32/index/image/t-display-sf32-pinout.jpg" alt="T-Display SF32 引脚图" width=100%>

### 引脚映射

#### AMOLED 显示屏

| CO5300    | D0    | D1    | D2    | D3    | CLK   | CS    | TE    | RST   | VCI_EN |
| :-------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :----: |
| SF32LB52X | PA5   | PA6   | PA7   | PA8   | PA4   | PA3   | PA2   | PA9   | PA44   |

#### 触摸

| CST9220   | SDA   | SCL   | IRQ   | RST   |
| :-------: | :---: | :---: | :---: | :---: |
| SF32LB52X | PA37  | PA38  | PA01  | PA00  |

#### 惯性传感器

| BHI260AP  | SDA   | SCL   | IRQ   |
| :-------: | :---: | :---: | :---: |
| SF32LB52X | PA37  | PA38  | PA27  |

触摸控制器与 BHI260AP 共用 I2C 总线，SDA 为 PA37，SCL 为 PA38。

#### LoRa

| SX1262    | RST   | BUSY  | IRQ   | CS    | SCK   | MISO  | MOSI  |
| :-------: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| SF32LB52X | PA32  | PA31  | PA30  | PA29  | PA28  | PA25  | PA24  |

#### TF 卡

| TF        | MISO  | MOSI  | SCK   | CS    |
| :-------: | :---: | :---: | :---: | :---: |
| SF32LB52X | PA25  | PA24  | PA28  | PA43  |

SX1262 和 TF 卡共用 SPI 总线，片选引脚分别为 PA29 和 PA43。

#### QWIIC（P3）

| QWIIC     | SDA   | SCL   |
| :-------: | :---: | :---: |
| SF32LB52X | PA37  | PA38  |

P3 与触摸控制器和 BHI260AP 共用 I2C 总线。相邻的 P5 接口在图中从左到右依次为 PA40、PA39、3V3 和 GND。

## 尺寸图

<img src="/products/t-display-series/t-display-sf32/index/image/t-display-sf32-3.jpg" alt="T-Display SF32 尺寸图" width=100%>

## 包装清单


> **待核对：** 当前仓库快照未记录包装清单。

## 原理图

* [T-Display SF32 V1.0 原理图（2026-04-02）](/products/t-display-series/t-display-sf32/index/hardware/T-Display-SF32-V1.0-2026-04-02.pdf)
* [T-Display SF32 V1.0 原理图（2026-05-11）](/products/t-display-series/t-display-sf32/index/hardware/T-Display-SF32-V1.0-2026-05-11.pdf)
* [T-Display SF32 V1.0 原理图](/products/t-display-series/t-display-sf32/index/hardware/T-Display-SF32-V1.0.pdf)
* [T-SF32-Keyboard V1.0 原理图](/products/t-display-series/t-display-sf32/index/hardware/T-SF32-Keyboard-V1.0.pdf)

## 数据手册

* [SF32LB52X 芯片技术规格书](/datasheet/DS0052-SF32LB52X-%E8%8A%AF%E7%89%87%E6%8A%80%E6%9C%AF%E8%A7%84%E6%A0%BC%E4%B9%A6%20V0p1.pdf)
* [SF32LB52X 用户手册](/datasheet/UM5201-SF32LB52x-%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C%20V0p8p5.pdf)
* [L76K GNSS 规格书（键盘拓展模块）](/datasheet/L76KB-A58.pdf)
* [BME280 数据手册](/datasheet/BME280.pdf)
* [SGM41562B 电池管理规格书](/datasheet/C5153801_%E7%94%B5%E6%B1%A0%E7%AE%A1%E7%90%86_SGM41562BXG-TR_%E8%A7%84%E6%A0%BC%E4%B9%A6_SGMICRO%28%E5%9C%A3%E9%82%A6%E5%BE%AE%29%E7%94%B5%E6%B1%A0%E7%AE%A1%E7%90%86%E8%A7%84%E6%A0%BC%E4%B9%A6.PDF)
* [AW86224 振动马达数据手册](/datasheet/AW86224.pdf)
* [AW21009 LED 驱动数据手册](/datasheet/AW21009QNR.pdf)
* [XL9555 IO 扩展器数据手册](/datasheet/xl9555.pdf)

## 软件开发

* [T-Display-SF32 GitHub 仓库](https://github.com/Xinyuan-LilyGO/T-Display-SF32)
* [LILYGO SiFli SDK](https://github.com/Xinyuan-LilyGO/SlFli-SDK-Lilygo)
* [SIFLI 官方 SDK 文档](https://docs.sifli.com/projects/sdk/v2.4/sf32lb52x/index.html)
* [RT-Thread 文档](https://www.rt-thread.org/document/site/#/rt-thread-version/rt-thread-standard/README)

## 常见问题

* **Q. menuconfig 配置后 BLE 无法使用。**
  A. 在 `SConscript` 中添加 `lcpu_general_ble_img`，并在 `SConstruct` 中添加 `AddLCPU(...)`。BLE 初始化由 LCPU 负责。

* **Q. Impeller 烧录一直失败。**
  A. 使用 Type-C USB 线，在设备管理器中确认 COM 口，并从 `tools/VisualCppRedist_54_Setup.7z` 安装 C++ 驱动。

* **Q. 关机后 USB 无法开机。**
  A. 出厂固件关机后进入深度低功耗模式，只能通过物理按键唤醒，充电功能正常运作。

## 版本迭代

| 版本 | 日期 | 说明 |
| :--: | :--: | :--- |
| V1.0 | — | 初版发布 |
