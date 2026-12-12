<!-- generate_catalog.py: generated -->
# 0001-metadata-handle-explicit-zero-field-rvas.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/wine-mono/0001-metadata-handle-explicit-zero-field-rvas.patch`](../../../patches/wine-mono/0001-metadata-handle-explicit-zero-field-rvas.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-mono/0001-metadata-handle-explicit-zero-field-rvas.patch))
- カテゴリ（所属）: `patches/wine-mono`
- タグ（所属・変更パスから分類）: `wine-mono`
- 原文の表題: `[PATCH] metadata: preserve explicit zero RVAs for mapped static fields.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `288368b65dea03a7a2be0a5b91cc97cb00e8036f`

**パッチの意図（表題の記述）:** `metadata: preserve explicit zero RVAs for mapped static fields.`

## 適用経路

**Wine-Mono 準備で指定**（設定の静的確認）。
- Proton 側の指定: [`patches/wine-mono/prepare.sh:36`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-mono/prepare.sh#L36)。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 4 件。
  - `mono/metadata/class.c`
  - `mono/metadata/metadata-internals.h`
  - `mono/metadata/metadata.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
