<!-- generate_catalog.py: generated -->
# return-to-krondor-text-bitmap-readback.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/return-to-krondor-text-bitmap-readback.patch`](../../../patches/game-patches/return-to-krondor-text-bitmap-readback.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/return-to-krondor-text-bitmap-readback.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] win32u: Restore Return to Krondor's text bitmap readback.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `9456c2a2947b9cb41dc53d5c0041cc64ba8abff9`

**パッチの意図（表題の記述）:** `win32u: Restore Return to Krondor's text bitmap readback.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-game-return-to-krondor-text-bitmap-readback/0001-return-to-krondor-text-bitmap-readback.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-return-to-krondor-text-bitmap-readback/0001-return-to-krondor-text-bitmap-readback.patch)（[series.conf:45](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L45) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/win32u/dib.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
