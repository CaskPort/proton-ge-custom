<!-- generate_catalog.py: generated -->
# 0001-vkd3d-bound-present-waits-during-swapchain-drain.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/vkd3d-proton/0001-vkd3d-bound-present-waits-during-swapchain-drain.patch`](../../../patches/vkd3d-proton/0001-vkd3d-bound-present-waits-during-swapchain-drain.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/vkd3d-proton/0001-vkd3d-bound-present-waits-during-swapchain-drain.patch))
- カテゴリ（所属）: `patches/vkd3d-proton`
- タグ（所属・変更パスから分類）: `d3d12`, `graphics`, `vulkan`
- 原文の表題: `[PATCH] vkd3d: Bound present waits during swapchain teardown`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-18T15:00:00-06:00`
- Git blob: `eed4a4b596883d1f3e74aee6fedf6aeea872862e`

**パッチの意図（表題の記述）:** `vkd3d: Bound present waits during swapchain teardown`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:168`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L168)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 5 件。
  - `libs/vkd3d/swapchain.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
