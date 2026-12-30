#!/usr/bin/env python3
"""Update the browser fallback catalog from the official LILYGO Spark manifest."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

SOURCE_URL = "https://lilygo.oss-accelerate.aliyuncs.com/firmware_manifest_v2.json"
OUTPUT_PATH = Path(__file__).resolve().parents[1] / "public/data/lilygo-spark-firmware.json"


def compact_manifest(source: dict) -> dict:
    result = {
        "schema_version": source.get("schema_version", 2),
        "generated_at": source.get("generated_at", ""),
        "product_list": [],
        "firmwares": [],
    }
    for group in source.get("product_list", []):
        result["product_list"].append({
            "id": group.get("id", ""),
            "name": group.get("name", ""),
            "products": [
                {key: product[key] for key in ("product_id", "name", "mcu") if key in product}
                for product in group.get("products", [])
            ],
        })
    firmware_keys = ("id", "name", "description", "type", "supported_product_ids")
    version_keys = ("version", "filename", "download_url", "oss_url", "size", "md5", "sha256", "flash_address", "chip")
    for firmware in source.get("firmwares", []):
        item = {key: firmware[key] for key in firmware_keys if key in firmware}
        item["versions"] = [
            {key: version[key] for key in version_keys if key in version}
            for version in firmware.get("versions", [])
        ]
        result["firmwares"].append(item)
    return result


def main() -> None:
    url = sys.argv[1] if len(sys.argv) > 1 else SOURCE_URL
    request = Request(url, headers={"User-Agent": "LILYGO-documentation-spark-catalog/1.0"})
    with urlopen(request, timeout=60) as response:
        source = json.load(response)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(compact_manifest(source), ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )
    print(f"Updated {OUTPUT_PATH} from {url}")


if __name__ == "__main__":
    main()
