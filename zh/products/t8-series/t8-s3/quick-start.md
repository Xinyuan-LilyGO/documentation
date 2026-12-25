---
title: 快速开始
show_source: false
---

# T8-S3 快速开始

## PlatformIO

1. 安装 [VS Code](https://code.visualstudio.com/) 和 PlatformIO IDE。
2. 克隆 [T8-S3 仓库](https://github.com/Xinyuan-LilyGO/T8-S3)：
   ```bash
   git clone https://github.com/Xinyuan-LilyGO/T8-S3.git
   ```
3. 在 `platformio.ini` 中使用 `esp32s3_flash_16MB`，并保留 `BOARD_HAS_PSRAM` 和外部 QSPI PSRAM 配置。
4. 取消注释需要的 `default_envs`，通过 USB Type-C 编译并上传。

## Arduino IDE

1. 安装 [Arduino IDE](https://www.arduino.cc/en/software)，并添加 Arduino-ESP32 开发板支持。
2. 在「工具 → 开发板」中选择 **dfrobot_firebeetle2_esp32s3**。
3. 将 T8-S3 仓库的 `libraries` 目录复制到 Arduino 库目录。
4. 选择串口后上传示例。

## MicroPython

从 [MicroPython ESP32-S3 下载页](https://micropython.org/download/ESP32_GENERIC_S3/)下载固件。使用 esptool 烧录时，固件写入地址使用 `0x0`。

## TF 卡示例

T8-S3 的 TF 卡使用 SPI 模式，CS=GPIO10、MOSI=GPIO11、SCK=GPIO12、MISO=GPIO13。使用 TF 卡前将 GPIO21 置高以打开外设电源。

```cpp
#include <SD.h>
#include <SPI.h>

void setup() {
  Serial.begin(115200);
  pinMode(21, OUTPUT);
  digitalWrite(21, HIGH);
  SPI.begin(12, 13, 11, 10);
  if (!SD.begin(10, SPI)) Serial.println("TF init failed");
}
void loop() {}
```

## PSRAM 示例

```cpp
void setup() {
  Serial.begin(115200);
  if (psramFound()) {
    Serial.printf("PSRAM: %u bytes free\\n", ESP.getFreePsram());
  }
}
void loop() {}
```

## 注意事项

- T8-S3 使用 16 MB Flash 和 8 MB 外部 PSRAM，请勿套用 T8-C3 的 `ESP32C3 Dev Module` 配置。
- 板载 LED 使用 GPIO48。
- 电池接口为 JST-PH 1.25 mm 2 针，接入前确认极性。
