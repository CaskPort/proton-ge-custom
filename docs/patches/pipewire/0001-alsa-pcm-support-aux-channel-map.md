<!-- generate_catalog.py: generated -->
# 0001-alsa-pcm-support-aux-channel-map.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/pipewire/0001-alsa-pcm-support-aux-channel-map.patch`](../../../patches/pipewire/0001-alsa-pcm-support-aux-channel-map.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/pipewire/0001-alsa-pcm-support-aux-channel-map.patch))
- カテゴリ（所属）: `patches/pipewire`
- タグ（所属・変更パスから分類）: `audio`
- 原文の表題: `[PATCH] alsa-pcm: Support auxiliary channels and exact node IDs`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-06T18:30:00-06:00`
- Git blob: `e4d3f7bb909aadc0abfc4d7536913004a712c69d`

**パッチの意図（表題の記述）:** `alsa-pcm: Support auxiliary channels and exact node IDs`

## 適用経路

**Makefile の対象ビルドで指定**（設定の静的確認）。
- Proton 側の指定: [`Makefile.in:308`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/Makefile.in#L308)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 5 件。
  - `pcm_pipewire.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
