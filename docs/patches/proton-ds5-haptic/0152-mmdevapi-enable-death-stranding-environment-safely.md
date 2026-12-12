<!-- generate_catalog.py: generated -->
# 0152-mmdevapi-enable-death-stranding-environment-safely.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0152-mmdevapi-enable-death-stranding-environment-safely.patch`](../../../patches/proton-ds5-haptic/0152-mmdevapi-enable-death-stranding-environment-safely.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0152-mmdevapi-enable-death-stranding-environment-safely.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH] kernelbase, mmdevapi: Enable Death Stranding environmental audio safely`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-13T03:00:00-06:00`
- Git blob: `bd30a33944f29fe7bf3ce93f984cbca4e3ae3cb2`

**パッチの意図（表題の記述）:** `kernelbase, mmdevapi: Enable Death Stranding environmental audio safely`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](../../../patches/protonprep-valve-staging.sh#L715)。
- Wine ピンに同一 blob: [`patches/ge-ds5-haptic/disabled/0152-mmdevapi-enable-death-stranding-environment-safely.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-ds5-haptic/disabled/0152-mmdevapi-enable-death-stranding-environment-safely.patch)（[series.conf:33](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L33) で指定）。
- Wine ピン経由と Proton 側の両方に同じ blob がある。再適用の成否や最終ツリーへの反映は未確認。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 10 件。
  - `dlls/kernelbase/main.c`
  - `dlls/mmdevapi/main.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
