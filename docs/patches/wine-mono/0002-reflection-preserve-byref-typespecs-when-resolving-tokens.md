<!-- generate_catalog.py: generated -->
# 0002-reflection-preserve-byref-typespecs-when-resolving-tokens.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/wine-mono/0002-reflection-preserve-byref-typespecs-when-resolving-tokens.patch`](../../../patches/wine-mono/0002-reflection-preserve-byref-typespecs-when-resolving-tokens.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-mono/0002-reflection-preserve-byref-typespecs-when-resolving-tokens.patch))
- カテゴリ（所属）: `patches/wine-mono`
- タグ（所属・変更パスから分類）: `wine-mono`
- 原文の表題: `[PATCH] reflection: preserve byref TypeSpecs when resolving tokens.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `941a6a10e6f261c92e91b976dfd61433f7e8b44f`

**パッチの意図（表題の記述）:** `reflection: preserve byref TypeSpecs when resolving tokens.`

## 適用経路

**Wine-Mono 準備で指定**（設定の静的確認）。
- Proton 側の指定: [`patches/wine-mono/prepare.sh:36`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-mono/prepare.sh#L36)。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 2 件。
  - `mono/metadata/class.c`
  - `mono/metadata/icall.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
