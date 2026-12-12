<!-- generate_catalog.py: generated -->
# d2d1-render-bitmap-sprites-tint-and-layers.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/d2d1-render-bitmap-sprites-tint-and-layers.patch`](../../../../patches/wine-hotfixes/pending/d2d1-render-bitmap-sprites-tint-and-layers.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/d2d1-render-bitmap-sprites-tint-and-layers.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `changes-tests`
- 原文の表題: `[PATCH] d2d1: Render bitmap sprites, Tint output and layers for LMU.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `21648fb651a7ef25c6bb5a95b3b0ce8cba9b7b68`

**パッチの意図（表題の記述）:** `d2d1: Render bitmap sprites, Tint output and layers for LMU.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

## 差分の範囲

- 対象ファイル: 4 件。テキストの変更ブロック（hunk）: 31 件。
  - `dlls/d2d1/brush.c`
  - `dlls/d2d1/d2d1_private.h`
  - `dlls/d2d1/device.c`
  - `dlls/d2d1/tests/d2d1.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
