<!-- generate_catalog.py: generated -->
# kernel32-refresh-power-status-asynchronously.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/kernel32-refresh-power-status-asynchronously.patch`](../../../../patches/wine-hotfixes/pending/kernel32-refresh-power-status-asynchronously.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/kernel32-refresh-power-status-asynchronously.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `changes-tests`
- 原文の表題: `[PATCH] kernel32: Refresh system power status asynchronously.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-09-14T16:00:00-06:00`
- Git blob: `a7dc46125b053a92c8828bc71b1df56be939a2a6`

**パッチの意図（表題の記述）:** `kernel32: Refresh system power status asynchronously.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-pending-kernel32-refresh-power-status-asynchronously/0001-kernel32-refresh-power-status-asynchronously.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-kernel32-refresh-power-status-asynchronously/0001-kernel32-refresh-power-status-asynchronously.patch)（[series.conf:65](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L65) で指定）。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/kernel32/powermgnt.c`
  - `dlls/kernel32/tests/power.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
