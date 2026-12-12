<!-- generate_catalog.py: generated -->
# 0002-setupapi-Set-DeviceContainers-registry-values-when-c.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0002-setupapi-Set-DeviceContainers-registry-values-when-c.patch`](../../../patches/proton-ds5-haptic/0002-setupapi-Set-DeviceContainers-registry-values-when-c.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0002-setupapi-Set-DeviceContainers-registry-values-when-c.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `controller`, `dualsense`
- 原文の表題: `[PATCH 02/11] setupapi: Set DeviceContainers registry values when container ids are set.`
- ヘッダー記載のコミット ID: `cf0a53c412e06e7d7ad947fe86ab959a43910d1f`
- ヘッダー記載の日付: `2026-06-24T12:38:02-03:00`
- Git blob: `5ba0f4a4eafc266e906293837a2b6cfdc2d96304`

**パッチの意図（表題の記述）:** `setupapi: Set DeviceContainers registry values when container ids are set.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:718`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L718)。
- Wine ピンに同一 blob: [`patches/ge-ds5-haptic/0002-setupapi-Set-DeviceContainers-registry-values-when-c.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-ds5-haptic/0002-setupapi-Set-DeviceContainers-registry-values-when-c.patch)（[series.conf:33](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L33) で指定）。
- 補助経路で参照: [`patches/em10debug.sh:227`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L227)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/setupapi/devinst.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
