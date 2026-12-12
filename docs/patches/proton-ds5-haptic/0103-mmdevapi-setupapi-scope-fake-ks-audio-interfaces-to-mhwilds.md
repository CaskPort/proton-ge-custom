<!-- generate_catalog.py: generated -->
# 0103-mmdevapi-setupapi-scope-fake-ks-audio-interfaces-to-mhwilds.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0103-mmdevapi-setupapi-scope-fake-ks-audio-interfaces-to-mhwilds.patch`](../../../patches/proton-ds5-haptic/0103-mmdevapi-setupapi-scope-fake-ks-audio-interfaces-to-mhwilds.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0103-mmdevapi-setupapi-scope-fake-ks-audio-interfaces-to-mhwilds.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH] mmdevapi/setupapi: Scope fake KS audio interfaces to Monster Hunter Wilds`
- ヘッダー記載のコミット ID: `0f868516ecea98527b846ef2984fba0e0016b879`
- ヘッダー記載の日付: `2026-08-04T15:00:00-06:00`
- Git blob: `39e852d7e5890cc2e37e14383b8c338786604a8f`

**パッチの意図（表題の記述）:** `mmdevapi/setupapi: Scope fake KS audio interfaces to Monster Hunter Wilds`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 4 件。
  - `dlls/mmdevapi/devenum.c`
  - `dlls/setupapi/devinst.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
