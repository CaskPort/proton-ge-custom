<!-- generate_catalog.py: generated -->
# maplestory-spi-stickykeys-filterkeys.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/maplestory-spi-stickykeys-filterkeys.patch`](../../../patches/game-patches/maplestory-spi-stickykeys-filterkeys.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/maplestory-spi-stickykeys-filterkeys.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] win32u: Accept SPI_SETSTICKYKEYS/SPI_SETFILTERKEYS as ignored successes.`
- ヘッダー記載のコミット ID: `cd688b68811422f37f2a68d0348d851dfa51fca5`
- ヘッダー記載の日付: `2026-06-27T22:17:19-07:00`
- Git blob: `c784c53388048709bf475130217d23483f3a1625`

**パッチの意図（表題の記述）:** `win32u: Accept SPI_SETSTICKYKEYS/SPI_SETFILTERKEYS as ignored successes.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-game-maplestory-spi-stickykeys-filterkeys/0001-maplestory-spi-stickykeys-filterkeys.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-maplestory-spi-stickykeys-filterkeys/0001-maplestory-spi-stickykeys-filterkeys.patch)（[series.conf:42](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L42) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/win32u/sysparams.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
