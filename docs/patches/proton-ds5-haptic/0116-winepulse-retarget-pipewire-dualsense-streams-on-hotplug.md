<!-- generate_catalog.py: generated -->
# 0116-winepulse-retarget-pipewire-dualsense-streams-on-hotplug.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0116-winepulse-retarget-pipewire-dualsense-streams-on-hotplug.patch`](../../../patches/proton-ds5-haptic/0116-winepulse-retarget-pipewire-dualsense-streams-on-hotplug.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0116-winepulse-retarget-pipewire-dualsense-streams-on-hotplug.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH] winepulse: Retarget PipeWire DualSense streams on hotplug`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-06T19:15:00-06:00`
- Git blob: `13af6e27e13a0402ca643fefa417b515c5506b45`

**パッチの意図（表題の記述）:** `winepulse: Retarget PipeWire DualSense streams on hotplug`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 19 件。
  - `dlls/winepulse.drv/pulse.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
