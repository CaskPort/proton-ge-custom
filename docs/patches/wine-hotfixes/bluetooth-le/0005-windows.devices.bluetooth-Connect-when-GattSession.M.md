<!-- generate_catalog.py: generated -->
# 0005-windows.devices.bluetooth-Connect-when-GattSession.M.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/bluetooth-le/0005-windows.devices.bluetooth-Connect-when-GattSession.M.patch`](../../../../patches/wine-hotfixes/bluetooth-le/0005-windows.devices.bluetooth-Connect-when-GattSession.M.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/bluetooth-le/0005-windows.devices.bluetooth-Connect-when-GattSession.M.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/bluetooth-le`
- タグ（所属・変更パスから分類）: `bluetooth-le`
- 原文の表題: `[PATCH 5/8] windows.devices.bluetooth: Connect when GattSession.MaintainConnection is set.`
- ヘッダー記載のコミット ID: `4bf6993172608db94b31ae5ee9252fdc005909fd`
- ヘッダー記載の日付: `2026-09-29T11:42:35+02:00`
- Git blob: `9ef88d4c267ba8eaac1c49ac71cb0c9ed60784ef`

**パッチの意図（表題の記述）:** `windows.devices.bluetooth: Connect when GattSession.MaintainConnection is set.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:792`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L792)。
- Wine ピンに同一 blob: [`patches/ge-bluetooth-le-0005-windows.devices.bluetooth-Connect-when-GattSession.M/0005-windows.devices.bluetooth-Connect-when-GattSession.M.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-bluetooth-le-0005-windows.devices.bluetooth-Connect-when-GattSession.M/0005-windows.devices.bluetooth-Connect-when-GattSession.M.patch)（所属ディレクトリは series.conf の有効行に登録なし）。
- ドライバーは既定で無効。前処理の指定と起動時の有効化は別。[`patches/protonprep-valve-staging.sh:788`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L788)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 4 件。
  - `dlls/windows.devices.bluetooth/gatt.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
