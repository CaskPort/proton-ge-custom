<!-- generate_catalog.py: generated -->
# 0109-hid-mmdevapi-optionally-use-windows-sony-controller-names.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0109-hid-mmdevapi-optionally-use-windows-sony-controller-names.patch`](../../../patches/proton-ds5-haptic/0109-hid-mmdevapi-optionally-use-windows-sony-controller-names.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0109-hid-mmdevapi-optionally-use-windows-sony-controller-names.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH] hid/winepulse: Optionally expose Windows Sony controller identity`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-05T11:00:00-06:00`
- Git blob: `1943e29de5fe86bdde83757ef96762d8500fc55c`

**パッチの意図（表題の記述）:** `hid/winepulse: Optionally expose Windows Sony controller identity`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 7 件。
  - `dlls/hidclass.sys/device.c`
  - `dlls/winebus.sys/main.c`
  - `dlls/winepulse.drv/pulse.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
