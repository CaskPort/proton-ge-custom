<!-- generate_catalog.py: generated -->
# 0203-xinput-avoid-speaker-waits-during-sony-hotplug.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0203-xinput-avoid-speaker-waits-during-sony-hotplug.patch`](../../../patches/proton-ds5-haptic/0203-xinput-avoid-speaker-waits-during-sony-hotplug.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0203-xinput-avoid-speaker-waits-during-sony-hotplug.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `controller`, `dualsense`
- 原文の表題: `[PATCH] xinput: Keep Sony hotplug discovery independent of speaker readiness.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `c5ccb8dc7cda1c1dd284c84a0bb6872582669915`

**パッチの意図（表題の記述）:** `xinput: Keep Sony hotplug discovery independent of speaker readiness.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 6 件。テキストの変更ブロック（hunk）: 7 件。
  - `dlls/sechost/service.c`
  - `dlls/xinput1_1/Makefile.in`
  - `dlls/xinput1_2/Makefile.in`
  - `dlls/xinput1_3/Makefile.in`
  - `dlls/xinput1_3/main.c`
  - `dlls/xinput1_4/Makefile.in`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
