<!-- generate_catalog.py: generated -->
# 0173-ds5-select-windows-audio-mode-on-native-stream.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0173-ds5-select-windows-audio-mode-on-native-stream.patch`](../../../patches/proton-ds5-haptic/0173-ds5-select-windows-audio-mode-on-native-stream.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0173-ds5-select-windows-audio-mode-on-native-stream.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH] ds5: Select Windows audio mode on controller activation`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-15T17:00:00-06:00`
- Git blob: `b1adc2491e615193f1d47da3729f414e29e42ef7`

**パッチの意図（表題の記述）:** `ds5: Select Windows audio mode on controller activation`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](../../../patches/protonprep-valve-staging.sh#L715)。
- Wine ピンに同一 blob: [`patches/ge-ds5-haptic/disabled/0173-ds5-select-windows-audio-mode-on-native-stream.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-ds5-haptic/disabled/0173-ds5-select-windows-audio-mode-on-native-stream.patch)（[series.conf:33](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L33) で指定）。
- Wine ピン経由と Proton 側の両方に同じ blob がある。再適用の成否や最終ツリーへの反映は未確認。

## 差分の範囲

- 対象ファイル: 5 件。テキストの変更ブロック（hunk）: 17 件。
  - `dlls/mmdevapi/devenum.c`
  - `dlls/mmdevapi/client.c`
  - `dlls/mmdevapi/mmdevapi_private.h`
  - `dlls/mmdevapi/unixlib.h`
  - `dlls/winepulse.drv/pulse.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
