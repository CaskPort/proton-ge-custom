<!-- generate_catalog.py: generated -->
# dxvk-preserve-swapchain-on-acquire-backpressure.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/dxvk/dxvk-preserve-swapchain-on-acquire-backpressure.patch`](../../../patches/dxvk/dxvk-preserve-swapchain-on-acquire-backpressure.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/dxvk/dxvk-preserve-swapchain-on-acquire-backpressure.patch))
- カテゴリ（所属）: `patches/dxvk`
- タグ（所属・変更パスから分類）: `graphics`, `vulkan`
- 原文の表題: `[PATCH] dxvk: Preserve the swapchain when image acquisition is not ready.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `2274c920eeb4b46b98d22d8aa02bb2d7b22940f5`

**パッチの意図（表題の記述）:** `dxvk: Preserve the swapchain when image acquisition is not ready.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:133`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L133)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 3 件。
  - `src/dxvk/dxvk_presenter.cpp`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
