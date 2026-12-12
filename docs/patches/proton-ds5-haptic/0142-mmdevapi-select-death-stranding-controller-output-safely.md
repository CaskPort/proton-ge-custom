<!-- generate_catalog.py: generated -->
# 0142-mmdevapi-select-death-stranding-controller-output-safely.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0142-mmdevapi-select-death-stranding-controller-output-safely.patch`](../../../patches/proton-ds5-haptic/0142-mmdevapi-select-death-stranding-controller-output-safely.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0142-mmdevapi-select-death-stranding-controller-output-safely.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH] mmdevapi: Select Death Stranding controller output safely`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-11T23:59:00-06:00`
- Git blob: `d9159b714ffe457d860a20283995ee4299ef0e0f`

**パッチの意図（表題の記述）:** `mmdevapi: Select Death Stranding controller output safely`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 9 件。
  - `dlls/mmdevapi/main.c`
  - `dlls/mmdevapi/devenum.c`
  - `dlls/mmdevapi/mmdevapi_private.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
