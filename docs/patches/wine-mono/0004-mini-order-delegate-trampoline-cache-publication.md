<!-- generate_catalog.py: generated -->
# 0004-mini-order-delegate-trampoline-cache-publication.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/wine-mono/0004-mini-order-delegate-trampoline-cache-publication.patch`](../../../patches/wine-mono/0004-mini-order-delegate-trampoline-cache-publication.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-mono/0004-mini-order-delegate-trampoline-cache-publication.patch))
- カテゴリ（所属）: `patches/wine-mono`
- タグ（所属・変更パスから分類）: `wine-mono`
- 原文の表題: `[PATCH] mini: order publication and consumption of delegate trampoline caches.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `cb48f87f18691950032bec0ebcc444edbb51575a`

**パッチの意図（表題の記述）:** `mini: order publication and consumption of delegate trampoline caches.`

## 適用経路

**Wine-Mono 準備で指定**（設定の静的確認）。
- Proton 側の指定: [`patches/wine-mono/prepare.sh:36`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-mono/prepare.sh#L36)。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 2 件。
  - `mono/mini/mini-trampolines.c`
  - `mono/mini/method-to-ir.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
