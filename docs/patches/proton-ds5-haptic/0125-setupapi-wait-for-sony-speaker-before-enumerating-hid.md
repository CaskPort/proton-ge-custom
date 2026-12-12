<!-- generate_catalog.py: generated -->
# 0125-setupapi-wait-for-sony-speaker-before-enumerating-hid.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0125-setupapi-wait-for-sony-speaker-before-enumerating-hid.patch`](../../../patches/proton-ds5-haptic/0125-setupapi-wait-for-sony-speaker-before-enumerating-hid.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0125-setupapi-wait-for-sony-speaker-before-enumerating-hid.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `controller`, `dualsense`
- 原文の表題: `[PATCH] setupapi: Wait for Sony speaker before enumerating HID`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-09T19:15:00-06:00`
- Git blob: `4cbfc634efac0d16db59cecf8aae48b05e02a8a8`

**パッチの意図（表題の記述）:** `setupapi: Wait for Sony speaker before enumerating HID`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/setupapi/devinst.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
