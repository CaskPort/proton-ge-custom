<!-- generate_catalog.py: generated -->
# 0002-windows.devices.radios-Return-Bluetooth-radios-from-.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/bluetooth-le/0002-windows.devices.radios-Return-Bluetooth-radios-from-.patch`](../../../../patches/wine-hotfixes/bluetooth-le/0002-windows.devices.radios-Return-Bluetooth-radios-from-.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/bluetooth-le/0002-windows.devices.radios-Return-Bluetooth-radios-from-.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/bluetooth-le`
- タグ（所属・変更パスから分類）: `bluetooth-le`
- 原文の表題: `[PATCH 2/8] windows.devices.radios: Return Bluetooth radios from GetRadiosAsync.`
- ヘッダー記載のコミット ID: `33439b19333e580e1f282af44c2823537b74068e`
- ヘッダー記載の日付: `2026-09-29T11:42:35+02:00`
- Git blob: `6f20571950dc83e5255ec7b367f80cccd5320e66`

**パッチの意図（表題の記述）:** `windows.devices.radios: Return Bluetooth radios from GetRadiosAsync.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:792`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L792)。
- Wine ピンに同一 blob: [`patches/ge-bluetooth-le-0002-windows.devices.radios-Return-Bluetooth-radios-from-/0002-windows.devices.radios-Return-Bluetooth-radios-from-.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-bluetooth-le-0002-windows.devices.radios-Return-Bluetooth-radios-from-/0002-windows.devices.radios-Return-Bluetooth-radios-from-.patch)（所属ディレクトリは series.conf の有効行に登録なし）。
- ドライバーは既定で無効。前処理の指定と起動時の有効化は別。[`patches/protonprep-valve-staging.sh:788`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L788)。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 4 件。
  - `dlls/windows.devices.radios/Makefile.in`
  - `dlls/windows.devices.radios/main.c`
  - `include/windows.devices.radios.idl`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
