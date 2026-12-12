<!-- generate_catalog.py: generated -->
# 0197-xinput-automatic-sony-fallback-with-native-takeover.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0197-xinput-automatic-sony-fallback-with-native-takeover.patch`](../../../patches/proton-ds5-haptic/0197-xinput-automatic-sony-fallback-with-native-takeover.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0197-xinput-automatic-sony-fallback-with-native-takeover.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `changes-tests`, `controller`, `dualsense`
- 原文の表題: `[PATCH] xinput: Offer Sony fallback without replacing native HID.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `59ad5f72951fb61e3c5ffe859e4b516643ce4261`

**パッチの意図（表題の記述）:** `xinput: Offer Sony fallback without replacing native HID.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 6 件。テキストの変更ブロック（hunk）: 53 件。
  - `dlls/dinput/tests/hid.c`
  - `dlls/hidclass.sys/device.c`
  - `dlls/hidclass.sys/hid.h`
  - `dlls/win32u/rawinput.c`
  - `dlls/xinput1_3/main.c`
  - `include/wine/hid.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
