<!-- generate_catalog.py: generated -->
# 0126-ds5-auto-select-windows-sony-audio-mode.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0126-ds5-auto-select-windows-sony-audio-mode.patch`](../../../patches/proton-ds5-haptic/0126-ds5-auto-select-windows-sony-audio-mode.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0126-ds5-auto-select-windows-sony-audio-mode.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH] ds5: Select Windows Sony audio mode from application probes`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-09T20:00:00-06:00`
- Git blob: `9a3675bf9d4fca57d89209b64148f2b53614a415`

**パッチの意図（表題の記述）:** `ds5: Select Windows Sony audio mode from application probes`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 7 件。テキストの変更ブロック（hunk）: 16 件。
  - `dlls/mmdevapi/devenum.c`
  - `dlls/mmdevapi/client.c`
  - `dlls/mmdevapi/mmdevapi_private.h`
  - `dlls/mmdevapi/unixlib.h`
  - `dlls/winepulse.drv/pulse.c`
  - `dlls/sechost/service.c`
  - `dlls/winebus.sys/main.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
