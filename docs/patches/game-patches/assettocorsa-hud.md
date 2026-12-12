<!-- generate_catalog.py: generated -->
# assettocorsa-hud.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/assettocorsa-hud.patch`](../../../patches/game-patches/assettocorsa-hud.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/assettocorsa-hud.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] Revert "dwrite: Release file streams when building collections."`
- ヘッダー記載のコミット ID: `0b242db6d63ec466c09d47020596ba941ce7cdf2`
- ヘッダー記載の日付: `2020-05-16T20:05:38-06:00`
- Git blob: `3020f1a9fcf8d3c108c1ecd37a56e66ee63d50a2`

**パッチの意図（表題の記述）:** `Revert "dwrite: Release file streams when building collections."`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-game-assettocorsa-hud/0001-assettocorsa-hud.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-assettocorsa-hud/0001-assettocorsa-hud.patch)（[series.conf:34](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L34) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/dwrite/font.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
