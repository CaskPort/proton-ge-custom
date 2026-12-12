<!-- generate_catalog.py: generated -->
# 0010-winepulse-mmdevapi-Add-support-for-hotplugged-audio-.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0010-winepulse-mmdevapi-Add-support-for-hotplugged-audio-.patch`](../../../patches/proton-ds5-haptic/0010-winepulse-mmdevapi-Add-support-for-hotplugged-audio-.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0010-winepulse-mmdevapi-Add-support-for-hotplugged-audio-.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH 10/11] winepulse/mmdevapi: Add support for hotplugged audio devices to be updated in the device list.`
- ヘッダー記載のコミット ID: `4797f8239f21f8d009bf726e648f924a5ed212b3`
- ヘッダー記載の日付: `2026-06-24T14:02:57-03:00`
- Git blob: `6b71a85d296e83f24b9f38bdeb82e0b38a22d6a5`

**パッチの意図（表題の記述）:** `winepulse/mmdevapi: Add support for hotplugged audio devices to be updated in the device list.`

## 適用経路

**Proton 側で明示除外**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:725`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L725)。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補助経路で参照: [`patches/em10debug.sh:227`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L227)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 5 件。テキストの変更ブロック（hunk）: 45 件。
  - `dlls/mmdevapi/devenum.c`
  - `dlls/mmdevapi/main.c`
  - `dlls/mmdevapi/mmdevapi_private.h`
  - `dlls/mmdevapi/unixlib.h`
  - `dlls/winepulse.drv/pulse.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
