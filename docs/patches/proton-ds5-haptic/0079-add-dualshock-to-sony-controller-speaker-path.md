<!-- generate_catalog.py: generated -->
# 0079-add-dualshock-to-sony-controller-speaker-path.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0079-add-dualshock-to-sony-controller-speaker-path.patch`](../../../patches/proton-ds5-haptic/0079-add-dualshock-to-sony-controller-speaker-path.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0079-add-dualshock-to-sony-controller-speaker-path.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH] ds5-haptic: Add DualShock to the Sony controller speaker path.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-07-10T13:25:00-06:00`
- Git blob: `9c7786b323d4cd14da383f52c1e8930af6bfc3d7`

**パッチの意図（表題の記述）:** `ds5-haptic: Add DualShock to the Sony controller speaker path.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 9 件。
  - `dlls/mmdevapi/devenum.c`
  - `dlls/winepulse.drv/pulse.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
