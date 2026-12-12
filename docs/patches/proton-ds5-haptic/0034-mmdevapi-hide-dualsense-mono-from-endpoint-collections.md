<!-- generate_catalog.py: generated -->
# 0034-mmdevapi-hide-dualsense-mono-from-endpoint-collections.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0034-mmdevapi-hide-dualsense-mono-from-endpoint-collections.patch`](../../../patches/proton-ds5-haptic/0034-mmdevapi-hide-dualsense-mono-from-endpoint-collections.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0034-mmdevapi-hide-dualsense-mono-from-endpoint-collections.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH] mmdevapi: Hide stale DualSense mono speakers from endpoint collections.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-07-07T00:00:04-06:00`
- Git blob: `afae3268f71a0eb39c7b2ca37676527b4752fc2b`

**パッチの意図（表題の記述）:** `mmdevapi: Hide stale DualSense mono speakers from endpoint collections.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 4 件。
  - `dlls/mmdevapi/devenum.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
