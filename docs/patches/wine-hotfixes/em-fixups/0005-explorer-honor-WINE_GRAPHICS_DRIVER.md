<!-- generate_catalog.py: generated -->
# 0005-explorer-honor-WINE_GRAPHICS_DRIVER.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/em-fixups/0005-explorer-honor-WINE_GRAPHICS_DRIVER.patch`](../../../../patches/wine-hotfixes/em-fixups/0005-explorer-honor-WINE_GRAPHICS_DRIVER.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups/0005-explorer-honor-WINE_GRAPHICS_DRIVER.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/em-fixups`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] explorer: Allow the environment to select the graphics driver`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-22T00:00:00-06:00`
- Git blob: `70cc1c19a807f7a8a07dced3e9c3adeea138e429`

**パッチの意図（表題の記述）:** `explorer: Allow the environment to select the graphics driver`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:278`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L278)。
- Wine ピンに同一 blob: [`patches/ge-em-fixups/0005-explorer-honor-WINE_GRAPHICS_DRIVER.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-em-fixups/0005-explorer-honor-WINE_GRAPHICS_DRIVER.patch)（[series.conf:32](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L32) で指定）。
- 補助経路で参照: [`patches/em10debug.sh:90`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L90)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `programs/explorer/desktop.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
