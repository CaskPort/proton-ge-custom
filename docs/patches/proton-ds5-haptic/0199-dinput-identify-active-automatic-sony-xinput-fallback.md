<!-- generate_catalog.py: generated -->
# 0199-dinput-identify-active-automatic-sony-xinput-fallback.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0199-dinput-identify-active-automatic-sony-xinput-fallback.patch`](../../../patches/proton-ds5-haptic/0199-dinput-identify-active-automatic-sony-xinput-fallback.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0199-dinput-identify-active-automatic-sony-xinput-fallback.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `controller`, `dualsense`
- 原文の表題: `[PATCH] dinput: Identify an active automatic Sony fallback as Xbox.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `a38fe92c44e0d925ec3152a8259513544196cdff`

**パッチの意図（表題の記述）:** `dinput: Identify an active automatic Sony fallback as Xbox.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 5 件。
  - `dlls/dinput/joystick_hid.c`
  - `dlls/xinput1_3/main.c`
  - `dlls/xinput1_3/xinput1_3.spec`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
