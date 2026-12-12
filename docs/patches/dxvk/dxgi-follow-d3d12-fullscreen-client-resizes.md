<!-- generate_catalog.py: generated -->
# dxgi-follow-d3d12-fullscreen-client-resizes.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/dxvk/dxgi-follow-d3d12-fullscreen-client-resizes.patch`](../../../patches/dxvk/dxgi-follow-d3d12-fullscreen-client-resizes.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/dxvk/dxgi-follow-d3d12-fullscreen-client-resizes.patch))
- カテゴリ（所属）: `patches/dxvk`
- タグ（所属・変更パスから分類）: `graphics`, `vulkan`
- 原文の表題: `[PATCH] dxgi: Follow explicit D3D12 fullscreen client resolution changes.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `40165351ab7d9373e38410c22691a7cdc5bae46a`

**パッチの意図（表題の記述）:** `dxgi: Follow explicit D3D12 fullscreen client resolution changes.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:135`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L135)。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 6 件。
  - `src/dxgi/dxgi_swapchain.cpp`
  - `src/dxgi/dxgi_swapchain.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
