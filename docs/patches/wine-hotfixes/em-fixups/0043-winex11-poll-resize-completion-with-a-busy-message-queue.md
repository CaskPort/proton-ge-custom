<!-- generate_catalog.py: generated -->
# 0043-winex11-poll-resize-completion-with-a-busy-message-queue.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/em-fixups/0043-winex11-poll-resize-completion-with-a-busy-message-queue.patch`](../../../../patches/wine-hotfixes/em-fixups/0043-winex11-poll-resize-completion-with-a-busy-message-queue.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups/0043-winex11-poll-resize-completion-with-a-busy-message-queue.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/em-fixups`
- タグ（所属・変更パスから分類）: `x11`
- 原文の表題: `[PATCH] winex11: Poll resize completion with a busy message queue`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-09-07T09:00:00-06:00`
- Git blob: `9f3b2f7746aec4d0dbd48f0df2855b7bc6f9ff37`

**パッチの意図（表題の記述）:** `winex11: Poll resize completion with a busy message queue`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:272`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L272)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/winex11.drv/mouse.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
