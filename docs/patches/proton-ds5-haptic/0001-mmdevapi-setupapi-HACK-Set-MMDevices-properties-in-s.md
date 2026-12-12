<!-- generate_catalog.py: generated -->
# 0001-mmdevapi-setupapi-HACK-Set-MMDevices-properties-in-s.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0001-mmdevapi-setupapi-HACK-Set-MMDevices-properties-in-s.patch`](../../../patches/proton-ds5-haptic/0001-mmdevapi-setupapi-HACK-Set-MMDevices-properties-in-s.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0001-mmdevapi-setupapi-HACK-Set-MMDevices-properties-in-s.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH 01/11] mmdevapi/setupapi: HACK: Set MMDevices properties in setupapi.`
- ヘッダー記載のコミット ID: `8532b2a12147b53d1c2440e948a933eb6226b903`
- ヘッダー記載の日付: `2026-06-24T12:36:55-03:00`
- Git blob: `2f67c06625968012a003a540997c81d3a9b69e84`

**パッチの意図（表題の記述）:** `mmdevapi/setupapi: HACK: Set MMDevices properties in setupapi.`

## 適用経路

**Proton 側で明示除外**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:717`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L717)。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補助経路で参照: [`patches/em10debug.sh:227`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L227)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 16 件。
  - `dlls/mmdevapi/Makefile.in`
  - `dlls/mmdevapi/devenum.c`
  - `dlls/setupapi/devinst.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
