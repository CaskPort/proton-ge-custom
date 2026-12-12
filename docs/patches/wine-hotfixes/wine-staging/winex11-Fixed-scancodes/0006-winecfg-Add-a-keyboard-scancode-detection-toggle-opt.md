<!-- generate_catalog.py: generated -->
# 0006-winecfg-Add-a-keyboard-scancode-detection-toggle-opt.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0006-winecfg-Add-a-keyboard-scancode-detection-toggle-opt.patch`](../../../../../patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0006-winecfg-Add-a-keyboard-scancode-detection-toggle-opt.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0006-winecfg-Add-a-keyboard-scancode-detection-toggle-opt.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes`
- タグ（所属・変更パスから分類）: `wine-staging`
- 原文の表題: `[PATCH 6/9] winecfg: Add a keyboard scancode detection toggle option.`
- ヘッダー記載のコミット ID: `5e700e810f8103db4cbbd139a7ac87e969e98733`
- ヘッダー記載の日付: `2023-01-06T09:27:18+01:00`
- Git blob: `538fbb872b5107a5d46e6ae9ae8392dfbc3d44ea`

**パッチの意図（表題の記述）:** `winecfg: Add a keyboard scancode detection toggle option.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-staging-winex11-fixed-scancodes/0006-winecfg-Add-a-keyboard-scancode-detection-toggle-opt.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/0006-winecfg-Add-a-keyboard-scancode-detection-toggle-opt.patch)（[series.conf:109](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L109) で指定）。
- 補助経路で参照: [`patches/em10debug.sh:197`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L197)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 5 件。
  - `programs/winecfg/input.c`
  - `programs/winecfg/resource.h`
  - `programs/winecfg/winecfg.rc`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
