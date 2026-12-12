<!-- generate_catalog.py: generated -->
# 0124-ds5-isolate-alternate-audio-path-from-default-hotplug.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0124-ds5-isolate-alternate-audio-path-from-default-hotplug.patch`](../../../patches/proton-ds5-haptic/0124-ds5-isolate-alternate-audio-path-from-default-hotplug.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0124-ds5-isolate-alternate-audio-path-from-default-hotplug.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH] ds5: Isolate alternate audio path from default hotplug`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-09T12:05:00-06:00`
- Git blob: `5b024a92a6f3cd4294fbae2ae4eddf17097441d2`

**パッチの意図（表題の記述）:** `ds5: Isolate alternate audio path from default hotplug`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](../../../patches/protonprep-valve-staging.sh#L715)。
- Wine ピンに同一 blob: [`patches/ge-ds5-haptic/disabled/0124-ds5-isolate-alternate-audio-path-from-default-hotplug.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-ds5-haptic/disabled/0124-ds5-isolate-alternate-audio-path-from-default-hotplug.patch)（[series.conf:33](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L33) で指定）。
- Wine ピン経由と Proton 側の両方に同じ blob がある。再適用の成否や最終ツリーへの反映は未確認。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 7 件。
  - `dlls/mmdevapi/devenum.c`
  - `dlls/winepulse.drv/pulse.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
