<!-- generate_catalog.py: generated -->
# crypt32-wc3-preserve-exclusive-root-and-test-layouts.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/crypt32-wc3-preserve-exclusive-root-and-test-layouts.patch`](../../../../patches/wine-hotfixes/pending/crypt32-wc3-preserve-exclusive-root-and-test-layouts.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/crypt32-wc3-preserve-exclusive-root-and-test-layouts.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `changes-tests`
- 原文の表題: `[PATCH] crypt32: Preserve legacy exclusive roots and test chain configuration layouts.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `135858640c2b329dd7fdbcc4a12e7c8a95202290`

**パッチの意図（表題の記述）:** `crypt32: Preserve legacy exclusive roots and test chain configuration layouts.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-pending-crypt32-wc3-preserve-exclusive-root-and-test-layouts/0001-crypt32-wc3-preserve-exclusive-root-and-test-layouts.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-crypt32-wc3-preserve-exclusive-root-and-test-layouts/0001-crypt32-wc3-preserve-exclusive-root-and-test-layouts.patch)（[series.conf:58](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L58) で指定）。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/crypt32/chain.c`
  - `dlls/crypt32/tests/chain.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
