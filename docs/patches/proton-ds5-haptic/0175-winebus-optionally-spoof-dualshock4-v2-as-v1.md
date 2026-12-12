<!-- generate_catalog.py: generated -->
# 0175-winebus-optionally-spoof-dualshock4-v2-as-v1.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0175-winebus-optionally-spoof-dualshock4-v2-as-v1.patch`](../../../patches/proton-ds5-haptic/0175-winebus-optionally-spoof-dualshock4-v2-as-v1.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0175-winebus-optionally-spoof-dualshock4-v2-as-v1.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `controller`, `dualsense`
- 原文の表題: `[PATCH] winebus: Optionally expose DualShock 4 v2 as v1`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-15T12:00:00-06:00`
- Git blob: `2226460832b77a3a34ed69377a182d8e9364d322`

**パッチの意図（表題の記述）:** `winebus: Optionally expose DualShock 4 v2 as v1`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 24 件。
  - `dlls/winebus.sys/bus_udev.c`
  - `dlls/winebus.sys/main.c`
  - `dlls/winebus.sys/unixlib.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
