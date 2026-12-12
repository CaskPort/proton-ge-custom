<!-- generate_catalog.py: generated -->
# 0003-windows.devices.bluetooth-Add-BluetoothUuidHelper.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/bluetooth-le/0003-windows.devices.bluetooth-Add-BluetoothUuidHelper.patch`](../../../../patches/wine-hotfixes/bluetooth-le/0003-windows.devices.bluetooth-Add-BluetoothUuidHelper.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/bluetooth-le/0003-windows.devices.bluetooth-Add-BluetoothUuidHelper.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/bluetooth-le`
- タグ（所属・変更パスから分類）: `bluetooth-le`
- 原文の表題: `[PATCH 3/8] windows.devices.bluetooth: Add BluetoothUuidHelper.`
- ヘッダー記載のコミット ID: `d557c8bbcd165c25b74fbaa7cd7295cb5741d332`
- ヘッダー記載の日付: `2026-09-29T11:42:35+02:00`
- Git blob: `16b81fcbe6268ada88307b195461319acb44abbf`

**パッチの意図（表題の記述）:** `windows.devices.bluetooth: Add BluetoothUuidHelper.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:792`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L792)。
- Wine ピンに同一 blob: [`patches/ge-bluetooth-le-0003-windows.devices.bluetooth-Add-BluetoothUuidHelper/0003-windows.devices.bluetooth-Add-BluetoothUuidHelper.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-bluetooth-le-0003-windows.devices.bluetooth-Add-BluetoothUuidHelper/0003-windows.devices.bluetooth-Add-BluetoothUuidHelper.patch)（所属ディレクトリは series.conf の有効行に登録なし）。
- ドライバーは既定で無効。前処理の指定と起動時の有効化は別。[`patches/protonprep-valve-staging.sh:788`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L788)。

## 差分の範囲

- 対象ファイル: 5 件。テキストの変更ブロック（hunk）: 7 件。
  - `dlls/windows.devices.bluetooth/classes.idl`
  - `dlls/windows.devices.bluetooth/gatt.c`
  - `dlls/windows.devices.bluetooth/main.c`
  - `dlls/windows.devices.bluetooth/private.h`
  - `include/windows.devices.bluetooth.idl`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
