<!-- generate_catalog.py: generated -->
# dxgi-defer-initial-fullscreen-for-probe-swapchains.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/dxvk/dxgi-defer-initial-fullscreen-for-probe-swapchains.patch`](../../../patches/dxvk/dxgi-defer-initial-fullscreen-for-probe-swapchains.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/dxvk/dxgi-defer-initial-fullscreen-for-probe-swapchains.patch))
- カテゴリ（所属）: `patches/dxvk`
- タグ（所属・変更パスから分類）: `graphics`, `vulkan`
- 原文の表題: `[PATCH] dxgi: Defer initial fullscreen for temporary probe swapchains.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `92536bb0a734d6ae87613eba1c67e01271654ce3`

**パッチの意図（表題の記述）:** `dxgi: Defer initial fullscreen for temporary probe swapchains.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:134`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L134)。

## 差分の範囲

- 対象ファイル: 6 件。テキストの変更ブロック（hunk）: 8 件。
  - `dxvk.conf`
  - `src/dxgi/dxgi_options.cpp`
  - `src/dxgi/dxgi_options.h`
  - `src/dxgi/dxgi_swapchain.cpp`
  - `src/dxgi/dxgi_swapchain.h`
  - `src/util/config/config.cpp`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
