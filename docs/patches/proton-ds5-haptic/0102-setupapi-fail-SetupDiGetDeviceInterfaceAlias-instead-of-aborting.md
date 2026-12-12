<!-- generate_catalog.py: generated -->
# 0102-setupapi-fail-SetupDiGetDeviceInterfaceAlias-instead-of-aborting.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0102-setupapi-fail-SetupDiGetDeviceInterfaceAlias-instead-of-aborting.patch`](../../../patches/proton-ds5-haptic/0102-setupapi-fail-SetupDiGetDeviceInterfaceAlias-instead-of-aborting.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0102-setupapi-fail-SetupDiGetDeviceInterfaceAlias-instead-of-aborting.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `controller`, `dualsense`
- 原文の表題: `[PATCH] setupapi: Implement SetupDiGetDeviceInterfaceAlias.`
- ヘッダー記載のコミット ID: `73bb38d009e85b34a82350d53f64de221892a4d8`
- ヘッダー記載の日付: `2026-07-30T12:55:32+01:00`
- Git blob: `0751f2caf1dade3bc01d1cac1ef150e4a8c52b39`

**パッチの意図（表題の記述）:** `setupapi: Implement SetupDiGetDeviceInterfaceAlias.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](../../../patches/protonprep-valve-staging.sh#L715)。
- Wine ピンに同一 blob: [`patches/ge-ds5-haptic/disabled/0102-setupapi-fail-SetupDiGetDeviceInterfaceAlias-instead-of-aborting.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-ds5-haptic/disabled/0102-setupapi-fail-SetupDiGetDeviceInterfaceAlias-instead-of-aborting.patch)（[series.conf:33](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L33) で指定）。
- Wine ピン経由と Proton 側の両方に同じ blob がある。再適用の成否や最終ツリーへの反映は未確認。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/setupapi/devinst.c`
  - `dlls/setupapi/setupapi.spec`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
