<!-- generate_catalog.py: generated -->
# 0003-mmdevapi-setupapi-HACK-additionally-set-usb-audio-en.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0003-mmdevapi-setupapi-HACK-additionally-set-usb-audio-en.patch`](../../../patches/proton-ds5-haptic/0003-mmdevapi-setupapi-HACK-additionally-set-usb-audio-en.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0003-mmdevapi-setupapi-HACK-additionally-set-usb-audio-en.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH 03/11] mmdevapi/setupapi: HACK: additionally set usb audio entries for MHWilds`
- ヘッダー記載のコミット ID: `1ae79df999b9b1cefd9be6450d3fe4da7470fe9b`
- ヘッダー記載の日付: `2026-06-24T12:49:44-03:00`
- Git blob: `3b85c117ff6089108c8e55220b243591dbd6f487`

**パッチの意図（表題の記述）:** `mmdevapi/setupapi: HACK: additionally set usb audio entries for MHWilds`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 10 件。
  - `dlls/mmdevapi/devenum.c`
  - `dlls/setupapi/devinst.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
