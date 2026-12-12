<!-- generate_catalog.py: generated -->
# 0002-vkd3d-dont-map-the-parent-process-image-for-engine-detection.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/vkd3d-proton/0002-vkd3d-dont-map-the-parent-process-image-for-engine-detection.patch`](../../../patches/vkd3d-proton/0002-vkd3d-dont-map-the-parent-process-image-for-engine-detection.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/vkd3d-proton/0002-vkd3d-dont-map-the-parent-process-image-for-engine-detection.patch))
- カテゴリ（所属）: `patches/vkd3d-proton`
- タグ（所属・変更パスから分類）: `d3d12`, `graphics`, `vulkan`
- 原文の表題: `[PATCH] vkd3d: Don't read the parent process image for engine detection.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-10-19T12:00:00-06:00`
- Git blob: `8751883427ff607df6f9b378a104952ce57f31d2`

**パッチの意図（表題の記述）:** `vkd3d: Don't read the parent process image for engine detection.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:168`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L168)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `libs/vkd3d-common/platform.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
