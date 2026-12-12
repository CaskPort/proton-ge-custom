<!-- generate_catalog.py: generated -->
# dxvk-enable-swapchain-colorspace-on-instance.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/dxvk/disabled/dxvk-enable-swapchain-colorspace-on-instance.patch`](../../../../patches/dxvk/disabled/dxvk-enable-swapchain-colorspace-on-instance.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/dxvk/disabled/dxvk-enable-swapchain-colorspace-on-instance.patch))
- カテゴリ（所属）: `patches/dxvk/disabled`
- タグ（所属・変更パスから分類）: `graphics`, `vulkan`
- 原文の表題: `[PATCH] dxvk: Enable swapchain colorspace as an instance extension.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `dfce7e7dcfc096fac07278b0c75b4a53335a067e`

**パッチの意図（表題の記述）:** `dxvk: Enable swapchain colorspace as an instance extension.`

## 適用経路

**Proton 側で明示除外**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:142`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L142)。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 注記: 準備スクリプトが DXVK 3c40ca1b への取り込みを記載。基準 DXVK での同等性はこの台帳では再検証していない。

## 差分の範囲

- 対象ファイル: 4 件。テキストの変更ブロック（hunk）: 6 件。
  - `src/dxvk/dxvk_device_info.cpp`
  - `src/dxvk/dxvk_device_info.h`
  - `src/dxvk/dxvk_instance.cpp`
  - `src/dxvk/dxvk_instance.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
