中文 | [English](CONTRIBUTING.md)

# 文档贡献指南

## 基本规范

- 文档使用 Markdown 格式编写
- 所有文件名和目录名全部使用**小写**，单词之间用连字符 `-` 分隔
- 中英文档目录结构保持镜像对称：`en/` 和 `zh/` 下的路径完全一致
- 修改中文或英文内容时，以本次修改的语言版本为准，并同步更新另一语言版本，确保两种语言的内容保持一致

## 产品名称规范

同一产品在不同场合使用不同形式的名称：

- **官方使用名**：用于宣发资料，如外包装、购买链接标题、GitHub 仓库名
- **小写形式**：用于代码、文件名、目录名

| 官方使用名 | 小写（文件/目录名） |
| --- | --- |
| LILYGO | lilygo |
| SIM7600E | sim7600e |
| T-2CAN | t-2can |
| T-A7670E | t-a7670e |
| T-A7670G | t-a7670g |
| T-A7670SA | t-a7670sa |
| T-Bao | t-bao |
| T-Beam 1W | t-beam-1w |
| T-Beam SUPREME | t-beam-supreme |
| T-BHI260AP | t-bhi260ap |
| T-Camera Plus S3 | t-camera-plus-s3 |
| T-Circle | t-circle |
| T-Circle S3 | t-circle-s3 |
| T-Connect | t-connect |
| T-Connect Pro | t-connect-pro |
| T-Deck | t-deck |
| T-Deck Plus | t-deck-plus |
| T-Deck Pro | t-deck-pro |
| T-Display Bar | t-display-bar |
| T-Display K230 | t-display-k230 |
| T-Display P4 | t-display-p4 |
| T-Display S3 AMOLED 1.43 | t-display-s3-amoled-1.43 |
| T-Display S3 AMOLED 1.64 | t-display-s3-amoled-1.64 |
| T-Display S3 AMOLED 1.75 | t-display-s3-amoled-1.75 |
| T-Display S3 AMOLED Plus | t-display-s3-amoled-plus |
| T-Display S3 Long | t-display-s3-long |
| T-Display S3 Pro | t-display-s3-pro |
| T-Display S3 Pro LR1121 | t-display-s3-pro-lr1121 |
| T-Echo | t-echo |
| T-Echo Lite | t-echo-lite |
| T-Embed CC1101 | t-embed-cc1101 |
| T-Embed SI4732 | t-embed-si4732 |
| T-Encoder Pro | t-encoder-pro |
| T-ETH-1302 | t-eth-1302 |
| T-ETH-Elite | t-eth-elite |
| T-ETH-Gateway | t-eth-gateway |
| T-ETH-Lite | t-eth-lite |
| T-ETH-Lite-S3 | t-eth-lite-s3 |
| T-ETH-LoRa-shield | t-eth-lora-shield |
| T-Glass | t-glass |
| T-Halow | t-halow |
| T-Halow-P4 | t-halow-p4 |
| T-Keyboard-S3 Pro | t-keyboard-s3-pro |
| T-Knob | t-knob |
| T-LoRa Dual | t-lora-dual |
| T-LoRa Pager | t-lora-pager |
| T-LoRa-C6 | t-lora-c6 |
| T-LoRa32 | t-lora32 |
| T-Mini E-paper-S3 | t-mini-e-paper-s3 |
| T-PCIE | t-pcie |
| T-Pico 2350 | t-pico-2350 |
| T-QT C6 | t-qt-c6 |
| T-Radar | t-radar |
| T-Sim Shield | t-sim-shield |
| T-Solar | t-solar |
| T-TWR | t-twr |
| T-Watch S3 Plus | t-watch-s3-plus |
| T-Watch Ultra | t-watch-ultra |
| T3-S3 | t3-s3 |
| T3-STM32 | t3-stm32 |
| T3-TXCO | t3-txco |
| T3-S3 E-paper | t3-s3-e-paper |
| T3-S3 LR1121 | t3-s3-lr1121 |
| T3-S3_MVSRBoard | t3-s3-mvsrboard |
| T5-E-Paper | t5-e-paper |
| T5-E-Paper S3 Lite | t5-e-paper-s3-lite |
| T5-E-Paper S3 Pro | t5-e-paper-s3-pro |
| T7-C6 | t7-c6 |

## 新增产品页

### 1. 创建文档文件

同时在英文和中文目录下创建对应的 `index.md`：

```
en/products/{系列}/{产品名}/index.md
zh/products/{系列}/{产品名}/index.md
```

文件头部添加 frontmatter：

```yaml
---
title: 产品名称
show_source: false
tags: LoRa, ESP32-S3, GPS
---
```

### 2. 放置产品资源

每个 Markdown 文件对应 `public/products/{系列}/{产品名}/` 下同名的子目录。`index.md` 对应的根目录为 `index/`，在该目录下按类型分子目录存放：

```
public/products/{系列}/{产品名}/index/
  image/        ← 产品图片（JPG/PNG）
  hardware/     ← 原理图、PCB 尺寸图、DXF 文件
  firmware/     ← 固件文件
  datasheet/    ← 芯片及外设规格书（PDF）
  model/        ← 外壳及 3D 模型文件
```

图片命名建议使用 `{产品名}-1.jpg`、`{产品名}-2.jpg` 等，首张图片（`{产品名}-1.jpg`）会作为产品目录封面。

### 3. 侧边栏自动更新

侧边栏会在下次启动或热更新时自动扫描文件系统生成，**无需手动修改配置文件**。

## 产品文档结构

每个产品页面都必须包含以下一级章节，并按此顺序排列。页面标题使用 `#`，产品文档的一级章节使用 `##`。内容暂缺时仍保留标题，并注明暂缺或不适用。

```md
## 概述
## 快速开始
## 相关视频
## 主要特性
## 产品参数
## 引脚图
## 尺寸图
## 包装清单
## 原理图
## 数据手册
## 软件开发
## 常见问题
## 版本迭代
```

### 页面头部

```md
---
title: 产品名称
show_source: false
tags: Tag1, Tag2, ChipName
---

# {{ $frontmatter.title }} <ShopLink href="https://lilygo.cc/products/..." />

<ImageGallery :columns="3" :images="[
  { src: '/products/{系列}/{产品名}/index/image/{产品名}-1.jpg', alt: '正面' },
  { src: '/products/{系列}/{产品名}/index/image/{产品名}-2.jpg', alt: '背面' },
]" />
```

### 概述（必填）

详细描述产品的主控方案、支持功能、适用场景和认证信息。内容越详细，越有助于用户选型和开发。

### 快速开始（必填）

包含以下内容（可跳转到独立文档页）：

1. Arduino / ESP-IDF / MicroPython 等开发环境配置教程
2. 硬件组装教程（焊接排针、安装天线等）
3. 第三方项目使用教程（Meshtastic、SoftRF 等）
4. 出厂固件使用说明

### 相关视频（必填）

产品宣传视频和使用教程视频。如果使用教程视频与"快速开始"中的内容重叠，应将视频移入对应的教程章节中，而非单独列出。

### 主要特性（必填）

简洁列出产品的关键特性，使用列表格式。

### 产品参数（必填）

列出各芯片和外设参数，建议包含：

- SOC 型号及主频
- Flash / PSRAM 大小
- 无线参数（频段、协议、输出功率等）
- 各外设传感器参数
- 产品重量
- 外包装尺寸

### 引脚图（必填）

列出所有 GPIO 映射关系，说明各 GPIO 连接的外设。

### 尺寸图（必填）

放置可公开的 PCB 尺寸图和外壳尺寸图。

### 包装清单（必填）

列出产品包装内包含的设备、配件和文档。信息暂缺时保留本章节并注明待补充。

### 原理图（必填）

放置可公开的 PCB 原理图。

### 数据手册（必填）

放置可公开的 SOC 数据手册和外设传感器数据手册。

### 软件开发（必填）

列出支持的软件驱动库和示例代码链接。

### 常见问题（必填）

记录产品勘误和用户常见问题及解答。

### 版本迭代（必填）

记录产品的硬件/固件版本迭代历史。

## 产品页格式基准

产品页的结构和信息组织以 `zh/products/t-deck-series/t-deck/index.md` 为参考。新增或修改产品页时，遵循以下格式。

### 页面头部

- 使用 `title`、`show_source` 和 `tags` 三项 frontmatter
- 页面标题使用 `# {{ $frontmatter.title }}`，并在标题后放置 `<ShopLink>`
- 已知 SKU 使用独立的 `<SkuBadge sku="..." />`，每个 SKU 占一行
- 首屏使用 `<ImageGallery :columns="3">`，图片路径使用 `/products/...`，每张图片填写准确的 `alt`

### 章节内容

- `概述` 用一段完整文字说明主控、主要外设、供电方式和适用场景
- `快速开始` 按示例支持、PlatformIO、Arduino 和开发平台组织内容，可链接到同目录的 `quick-start.md`
- `产品参数` 先放产品信息图，再放参数表
- `引脚图` 先放引脚图，再使用“引脚映射”分组，按板载外设拆分 GPIO 表格。共享总线、供电使能和预留引脚需要说明
- `包装清单` 按配置或版本分组，使用嵌套列表并附包装图片
- `软件开发` 提供项目仓库，并在“依赖库”子节列出驱动库和示例代码
- `常见问题` 使用 `Q.` 和 `A.` 格式
- `版本迭代` 使用版本、日期和更新说明表格

### Markdown 和资源格式

- 技术图使用带 `alt` 和 `width=100%` 的 `<img>`，普通图片使用 Markdown 图片语法
- 配置项、文件路径和错误码使用反引号。引脚映射表中的信号标签和 GPIO 值使用普通文本，不加反引号。关键配置值使用加粗
- 主控引脚统一使用 `GPIO<n>` 形式，例如 `GPIO10` 或 `GPIO0`，不要在主控 GPIO 映射中使用 `IO<n>`。端口化引脚、IO 扩展器标签、串口别名、电源轨和 `NC` 保留权威来源中的写法。
- 参数表和引脚表使用 Markdown 表格，并保持列对齐格式统一
- 外部链接指向官方商店、GitHub 或芯片厂商资料，本地资源使用 `/products/...` 根路径
- 资料暂缺时保留章节并标注待补充，不填写未经核实的规格、引脚或配件信息
- 修改中文或英文页面时，同步更新另一语言版本，确保结构、链接和技术数据一致
