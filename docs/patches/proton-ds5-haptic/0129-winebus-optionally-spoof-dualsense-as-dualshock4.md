<!-- generate_catalog.py: generated -->
# 0129-winebus-optionally-spoof-dualsense-as-dualshock4.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0129-winebus-optionally-spoof-dualsense-as-dualshock4.patch`](../../../patches/proton-ds5-haptic/0129-winebus-optionally-spoof-dualsense-as-dualshock4.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0129-winebus-optionally-spoof-dualsense-as-dualshock4.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `controller`, `dualsense`
- 原文の表題: `[PATCH] winebus: Optionally expose DualSense as DualShock 4`
- ヘッダー記載のコミット ID: `0f56472c797412a7dba8c759cbdef138e9f7bd1b`
- ヘッダー記載の日付: `2026-08-10T11:34:40-06:00`
- Git blob: `d8d9599d2d2bc31f92fccd21fc5fa76084e7894a`

**パッチの意図（表題の記述）:** `winebus: Optionally expose DualSense as DualShock 4`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 25 件。
  - `dlls/winebus.sys/bus_udev.c`
  - `dlls/winebus.sys/main.c`
  - `dlls/winebus.sys/unixlib.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
