<!-- generate_catalog.py: generated -->
# d2d1-isolate-target-clip-stacks.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/d2d1-isolate-target-clip-stacks.patch`](../../../../patches/wine-hotfixes/pending/d2d1-isolate-target-clip-stacks.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/d2d1-isolate-target-clip-stacks.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `changes-tests`
- 原文の表題: `[PATCH] d2d1: Isolate clipping across device context targets.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `ed6978ca7b0e7e9bfc11c3e433266397b2f950ac`

**パッチの意図（表題の記述）:** `d2d1: Isolate clipping across device context targets.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-pending-d2d1-isolate-target-clip-stacks/0001-d2d1-isolate-target-clip-stacks.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-d2d1-isolate-target-clip-stacks/0001-d2d1-isolate-target-clip-stacks.patch)（[series.conf:62](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L62) で指定）。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 14 件。
  - `dlls/d2d1/d2d1_private.h`
  - `dlls/d2d1/device.c`
  - `dlls/d2d1/tests/d2d1.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
