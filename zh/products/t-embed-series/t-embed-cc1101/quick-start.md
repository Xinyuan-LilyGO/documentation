---
title: 快速开始
show_source: false
---

# T-Embed CC1101 快速开始

## 固件下载与烧录

T-Embed CC1101 使用 ESP32-S3。需要恢复出厂程序或排查屏幕、NFC、CC1101 等功能时，可以使用 GitHub 中的合并固件，也可以直接使用 **LILYGO Spark** 的固件下载工具。

### 固件文件

从官方仓库的 [`firmware`](https://github.com/Xinyuan-LilyGO/T-Embed-CC1101/tree/master/firmware) 目录下载固件：

| 用途 | 固件文件 |
| :--- | :--- |
| 恢复出厂程序（推荐） | [`T_Embed_CC1101_HW_V1.0_SW_V1.1.0.bin`](https://github.com/Xinyuan-LilyGO/T-Embed-CC1101/blob/master/firmware/T_Embed_CC1101_HW_V1.0_SW_V1.1.0.bin) |
| 黑屏问题修复 | [`T_Embed_CC1101_black_screen_fix_20260605.bin`](https://github.com/Xinyuan-LilyGO/T-Embed-CC1101/blob/master/firmware/T_Embed_CC1101_black_screen_fix_20260605.bin)（仅在需要处理黑屏问题时使用） |

`firmware/examples/` 目录下的 `factory.bin`、`test_cc1101_send_recv.bin` 等是示例或测试固件。它们不是上表中的常规出厂固件；如果烧录示例固件，请使用与示例同名的合并 `.bin` 文件，并写入地址 `0x0`。

> 官方仓库 `docs/flash_download_tool.md` 中的截图仍显示旧文件名 `factory_v1.0_20241225.bin`。当前仓库的常规出厂固件请以 `T_Embed_CC1101_HW_V1.0_SW_V1.1.0.bin` 为准。

### 使用 Flash Download Tools 烧录

以下步骤根据官方仓库的 [flash_download_tool.md](https://github.com/Xinyuan-LilyGO/T-Embed-CC1101/blob/master/docs/flash_download_tool.md) 整理，并补充了当前固件文件名和工具参数。

1. 下载并解压乐鑫官方 [Flash Download Tools](https://www.espressif.com/en/support/download/other-tools)（Windows），运行工具程序。准备一根支持数据传输的 USB-C 线，将 T-Embed CC1101 连接到电脑，并先下载上表中的固件文件。
2. 让设备进入下载模式：
   1. 按住旋转编码器中间的 **BOOT** 按键，不要松开；
   2. 按一下设备背面的 **RST** 按键后松开；
   3. 最后松开 **BOOT** 按键。
3. 打开 Flash Download Tools，在启动窗口选择：
   - **ChipType**：`ESP32-S3`
   - **WorkMode**：`Develop`
   - **LoadMode**：`USB`
4. 进入烧录界面后，勾选第一行，点击文件选择按钮，选择 `T_Embed_CC1101_HW_V1.0_SW_V1.1.0.bin`。地址填写 `0x0`（界面通常显示为 `0`）。合并固件必须从 `0x0` 开始烧录。
5. 按官方截图设置或确认烧录参数：**SPI Speed** 选择 `40MHz`，**SPI Mode** 选择 `QIO`，保持 `DoNotChgBin` 勾选。选择设备对应的 **COM** 端口；工具默认波特率为 `115200`，通常无需修改。
6. 点击 **START** 开始烧录，等待进度完成并显示成功。烧录期间不要拔出 USB 线或按下其他按键。
7. 烧录完成后按一下设备背面的 **RST** 按键重启。如果屏幕没有点亮，再按一次 **RST**。设备正常启动后即可进行显示、NFC、CC1101 等功能测试。

### 使用 LILYGO Spark 烧录出厂固件

LILYGO Spark 的“固件中心/固件下载工具”中也提供 T-Embed CC1101 的出厂固件，不需要手动从 GitHub 选择 `.bin` 文件：

1. 安装并打开 [LILYGO Spark](https://lilygo.cc/en-us/pages/lilygo-spark)，进入 **固件中心** 或 **固件下载工具**。
2. 搜索并选择 **T-Embed CC1101**，选择带有 **FACTORY（出厂固件）** 标记的版本，点击 **下载**。

   <img src="/products/t-embed-series/t-embed-cc1101/index/image/t-embed-cc1101-spark-factory-firmware.png" alt="LILYGO Spark 中选择 T-Embed CC1101，下载红框标出的 FACTORY 出厂固件" width="100%">

   图中红框内的固件名称为 `T-Embed-CC1101 (Plus)-Factory-v1.0.0`。截图仅作操作示例，实际版本以 Spark 中的固件列表为准。

3. 用 USB-C 连接设备，并按上面的 **BOOT → RST → 松开 BOOT** 顺序进入下载模式。
4. 在 Spark 的烧录界面选择设备对应的串口，点击 **开始下载/烧录**，等待进度完成。
5. 烧录结束后按 **RST** 重启设备。Spark 会自动处理烧录工具和合并固件的参数；如果 Spark 中有多个版本，优先选择与当前硬件版本匹配的最新出厂固件。

## 依赖库

| 库名 | 版本 | 来源 |
| :--: | :--: | :--: |
| LovyanGFX | 最新| [GitHub](https://github.com/lovyan03/LovyanGFX) |
| LilyGo-display-library | 最新 | [Xinyuan-LilyGO/LilyGo-display-library](https://github.com/Xinyuan-LilyGO/LilyGo-display-library) |
| RadioLib | 最新| [GitHub](https://github.com/jgromes/RadioLib) |
| FastLED | 最新| [GitHub](https://github.com/FastLED/FastLED) |
| LVGL | 8.x | [GitHub](https://github.com/lvgl/lvgl) |

---

## Arduino

### PlatformIO（推荐）

1. 安装 [VS Code](https://code.visualstudio.com/) 和 **PlatformIO IDE** 扩展
2. 克隆仓库：
   ```bash
   git clone https://github.com/Xinyuan-LilyGO/T-Embed-CC1101.git
   ```
3. 打开 `platformio.ini`，选择目标示例
4. 点击 **Build** 编译，连接 USB-C，点击 **Upload** 上传

---

### Arduino IDE

#### 开发板设置

| 设置项 | 值 |
| :----: | :--: |
| 开发板 | **ESP32S3 Dev Module** |
| Upload Speed | 921600 |
| USB CDC On Boot | **Enable** |
| CPU Frequency | **240 MHz (WiFi)** |
| Flash Size | **16 MB (128Mb)** |
| Partition Scheme | **16M Flash (3MB APP/9.9MB FATFS)** |
| PSRAM | **OPI PSRAM** |

---

### 基础示例

| 示例 | 说明 |
| :--: | :--- |
| `LilyGo_LovyanGFX_Board_Test` | LilyGo_LovyanGFX 统一板级显示测试，选择 T-Embed CC1101 时使用 `display.begin(3)` |

---

### LovyanGFX 显示测试

T-Embed CC1101 搭载 1.9 英寸 ST7789V TFT（320×170）。安装 `LovyanGFX` `LilyGo_LovyanGFX` 后，直接创建 `LilyGo_T_Embed_CC1101` 对象即可；该板横屏方向需要使用 `display.begin(3)`
```cpp
#define LILYGO_LGFX_USE_T_EMBED_CC1101
#include <LilyGo_LovyanGFX.h>

LilyGo_T_Embed_CC1101 display;

void setup() {
  display.begin(3);
  display.setTextDatum(textdatum_t::middle_center);
  display.fillScreen(TFT_BLACK);
  display.drawRect(0, 0, display.width(), display.height(), TFT_CYAN);
  display.setTextColor(TFT_WHITE, TFT_BLACK);
  display.drawString("T-Embed CC1101", display.width() / 2, 54, &fonts::Font4);
  display.setTextColor(TFT_YELLOW, TFT_BLACK);
  display.drawString("LovyanGFX", display.width() / 2, 102, &fonts::Font2);
}

void loop() {}
```

---

### 外设示例

#### 显示屏（ST7789V）

```cpp
#define LILYGO_LGFX_USE_T_EMBED_CC1101
#include <LilyGo_LovyanGFX.h>

LilyGo_T_Embed_CC1101 display;

void setup() {
  display.begin(3);     // 横屏，方向相rotation=1 旋转 180 
  display.fillScreen(TFT_BLACK);
  display.setTextColor(TFT_WHITE, TFT_BLACK);
  display.drawString("T-Embed CC1101", 40, 75, &fonts::Font2);
}

void loop() {}
```

#### CC1101 sub-GHz 无线模块

```cpp
#include <RadioLib.h>

// CC1101: CS=5, GDO0=4, RST=-1, GDO2=36
CC1101 radio = new Module(5, 4, RADIOLIB_NC, 36);

void setup() {
  Serial.begin(115200);
  int state = radio.begin(433.0);
  if (state != RADIOLIB_ERR_NONE) {
    Serial.print("CC1101 初始化失败 "); Serial.println(state);
    while (true);
  }
  Serial.println("CC1101 就绪");
}

void loop() {
  int state = radio.transmit("Hello CC1101");
  if (state == RADIOLIB_ERR_NONE) Serial.println("发送成功);
  delay(2000);
}
```

#### RGB LED 灯条（WS2812）

```cpp
#include <FastLED.h>

#define LED_PIN  38
#define NUM_LEDS 8

CRGB leds[NUM_LEDS];

void setup() {
  FastLED.addLeds<WS2812B, LED_PIN, GRB>(leds, NUM_LEDS);
  FastLED.setBrightness(50);
}

void loop() {
  for (int i = 0; i < NUM_LEDS; i++) {
    leds[i] = CRGB::Blue;
  }
  FastLED.show();
  delay(500);
  FastLED.clear();
  FastLED.show();
  delay(500);
}
```

---

## 常见问题

**Q：CC1101 工作在哪些频率？**  
A：CC1101 支持 315/433/868/915 MHz / sub-GHz 频段，请根据当地无线电法规在代码中配置频率

**Q：一直无法烧录？**  
A：按住 **BOOT**，按一下 **RST** 后松开，再松开 BOOT，进入下载模式后再上传。
