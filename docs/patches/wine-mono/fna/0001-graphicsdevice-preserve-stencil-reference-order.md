<!-- generate_catalog.py: generated -->
# 0001-graphicsdevice-preserve-stencil-reference-order.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-mono/fna/0001-graphicsdevice-preserve-stencil-reference-order.patch`](../../../../patches/wine-mono/fna/0001-graphicsdevice-preserve-stencil-reference-order.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-mono/fna/0001-graphicsdevice-preserve-stencil-reference-order.patch))
- カテゴリ（所属）: `patches/wine-mono/fna`
- タグ（所属・変更パスから分類）: `wine-mono`
- 原文の表題: `[PATCH] GraphicsDevice: flush pending depth/stencil state before reference access`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `1a4384c48f4a46124bddd26738cd3cc899789b9a`

**パッチの意図（表題の記述）:** `GraphicsDevice: flush pending depth/stencil state before reference access`

## 適用経路

**Wine-Mono 準備で指定**（設定の静的確認）。
- Proton 側の指定: [`patches/wine-mono/prepare.sh:44`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-mono/prepare.sh#L44)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 3 件。
  - `src/Graphics/GraphicsDevice.cs`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
