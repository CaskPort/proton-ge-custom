<!-- generate_catalog.py: generated -->
# 0060-winepulse-register-selected-dualsense-mono-sinks.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0060-winepulse-register-selected-dualsense-mono-sinks.patch`](../../../patches/proton-ds5-haptic/0060-winepulse-register-selected-dualsense-mono-sinks.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0060-winepulse-register-selected-dualsense-mono-sinks.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH] winepulse: Register selected DualSense mono speaker sinks.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-07-09T14:20:00-06:00`
- Git blob: `d5585d275303dc3f03a4a30df814e6f78851b655`

**パッチの意図（表題の記述）:** `winepulse: Register selected DualSense mono speaker sinks.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/winepulse.drv/pulse.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
