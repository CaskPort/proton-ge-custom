<!-- generate_catalog.py: generated -->
# 0011-winewayland-fill-frameless-fullscreen-client-surfaces.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/em-fixups/0011-winewayland-fill-frameless-fullscreen-client-surfaces.patch`](../../../../patches/wine-hotfixes/em-fixups/0011-winewayland-fill-frameless-fullscreen-client-surfaces.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups/0011-winewayland-fill-frameless-fullscreen-client-surfaces.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/em-fixups`
- タグ（所属・変更パスから分類）: `wayland`
- 原文の表題: `[PATCH] winewayland: Fill frameless fullscreen client surfaces`
- ヘッダー記載のコミット ID: `4e25714e41a3a608389b7e46b7d9d5d808ce06d8`
- ヘッダー記載の日付: `2026-08-29T13:45:00-06:00`
- Git blob: `c48935c0d26ccaf773b1e3ef9dcbae50da1dfffa`

**パッチの意図（表題の記述）:** `winewayland: Fill frameless fullscreen client surfaces`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:272`](../../../../patches/protonprep-valve-staging.sh#L272)。
- Wine ピンに同一 blob: [`patches/ge-em-fixups/disabled/0011-winewayland-fill-frameless-fullscreen-client-surfaces.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-em-fixups/disabled/0011-winewayland-fill-frameless-fullscreen-client-surfaces.patch)（[series.conf:32](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L32) で指定）。
- Wine ピン経由と Proton 側の両方に同じ blob がある。再適用の成否や最終ツリーへの反映は未確認。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `dlls/winewayland.drv/window.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
