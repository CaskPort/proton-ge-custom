<!-- generate_catalog.py: generated -->
# 0001-win32u-Avoid-zero-WM_ACTIVATEAPP-lparam-on-first-for.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/0001-win32u-Avoid-zero-WM_ACTIVATEAPP-lparam-on-first-for.patch`](../../../patches/game-patches/0001-win32u-Avoid-zero-WM_ACTIVATEAPP-lparam-on-first-for.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/0001-win32u-Avoid-zero-WM_ACTIVATEAPP-lparam-on-first-for.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] win32u: Avoid zero WM_ACTIVATEAPP lparam on first foreground activation.`
- ヘッダー記載のコミット ID: `a5a33cc006d7ab0cac89539c53300666ca03ba91`
- ヘッダー記載の日付: `2026-05-14T14:46:03-06:00`
- Git blob: `af459063c532d51a3d4f154a320e3da65afa8f29`

**パッチの意図（表題の記述）:** `win32u: Avoid zero WM_ACTIVATEAPP lparam on first foreground activation.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-game-win32u-Avoid-zero-WM_ACTIVATEAPP-lparam-on-first-for/0001-win32u-Avoid-zero-WM_ACTIVATEAPP-lparam-on-first-for.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-win32u-Avoid-zero-WM_ACTIVATEAPP-lparam-on-first-for/0001-win32u-Avoid-zero-WM_ACTIVATEAPP-lparam-on-first-for.patch)（[series.conf:40](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L40) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/win32u/input.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
