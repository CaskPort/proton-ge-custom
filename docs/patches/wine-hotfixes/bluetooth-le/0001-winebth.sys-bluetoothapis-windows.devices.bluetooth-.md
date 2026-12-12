<!-- generate_catalog.py: generated -->
# 0001-winebth.sys-bluetoothapis-windows.devices.bluetooth-.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/bluetooth-le/0001-winebth.sys-bluetoothapis-windows.devices.bluetooth-.patch`](../../../../patches/wine-hotfixes/bluetooth-le/0001-winebth.sys-bluetoothapis-windows.devices.bluetooth-.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/bluetooth-le/0001-winebth.sys-bluetoothapis-windows.devices.bluetooth-.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/bluetooth-le`
- タグ（所属・変更パスから分類）: `bluetooth-le`
- 原文の表題: `[PATCH 1/8] winebth.sys, bluetoothapis, windows.devices.bluetooth: Add Bluetooth LE GATT support.`
- ヘッダー記載のコミット ID: `0191e11b3a8ba066a5ee041e172e8ba51a5b9df5`
- ヘッダー記載の日付: `2026-10-01T22:34:15+02:00`
- Git blob: `9e832d967179b7c80c4f23edbe88149ceef09a0b`

**パッチの意図（表題の記述）:** `winebth.sys, bluetoothapis, windows.devices.bluetooth: Add Bluetooth LE GATT support.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:792`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L792)。
- ドライバーは既定で無効。前処理の指定と起動時の有効化は別。[`patches/protonprep-valve-staging.sh:788`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L788)。

## 差分の範囲

- 対象ファイル: 19 件。テキストの変更ブロック（hunk）: 111 件。
  - `dlls/bluetoothapis/gatt.c`
  - `dlls/windows.devices.bluetooth/Makefile.in`
  - `dlls/windows.devices.bluetooth/advertisement.c`
  - `dlls/windows.devices.bluetooth/async.c`
  - `dlls/windows.devices.bluetooth/bluetoothdevice.c`
  - `dlls/windows.devices.bluetooth/classes.idl`
  - `dlls/windows.devices.bluetooth/gatt.c`
  - `dlls/windows.devices.bluetooth/main.c`
  - `dlls/windows.devices.bluetooth/private.h`
  - `dlls/winebth.sys/dbus.c`
  - `dlls/winebth.sys/dbus.h`
  - `dlls/winebth.sys/unixlib.c`
  - `dlls/winebth.sys/unixlib.h`
  - `dlls/winebth.sys/unixlib_priv.h`
  - `dlls/winebth.sys/winebluetooth.c`
  - `dlls/winebth.sys/winebth.c`
  - `dlls/winebth.sys/winebth_priv.h`
  - `include/windows.devices.bluetooth.idl`
  - `include/wine/winebth.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
