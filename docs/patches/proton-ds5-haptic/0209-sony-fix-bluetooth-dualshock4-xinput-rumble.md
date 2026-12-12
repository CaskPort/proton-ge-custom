<!-- generate_catalog.py: generated -->
# 0209-sony-fix-bluetooth-dualshock4-xinput-rumble.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0209-sony-fix-bluetooth-dualshock4-xinput-rumble.patch`](../../../patches/proton-ds5-haptic/0209-sony-fix-bluetooth-dualshock4-xinput-rumble.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0209-sony-fix-bluetooth-dualshock4-xinput-rumble.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `controller`, `dualsense`
- 原文の表題: `[PATCH] Sony: Fix Bluetooth DualShock 4 rumble through the XInput fallback`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-10-17T23:30:00+02:00`
- Git blob: `735c0469c3c2e03a843c04ddb12fae6b2d5c2c23`

**パッチの意図（表題の記述）:** `Sony: Fix Bluetooth DualShock 4 rumble through the XInput fallback`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 6 件。テキストの変更ブロック（hunk）: 10 件。
  - `dlls/hidclass.sys/device.c`
  - `dlls/winebus.sys/main.c`
  - `dlls/winehid.sys/main.c`
  - `dlls/xinput1_3/main.c`
  - `include/wine/hid.h`
  - `programs/services/services.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
