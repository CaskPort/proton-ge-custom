<!-- generate_catalog.py: generated -->
# dxgi-keep-fullscreen-on-focus-loss.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/dxvk/dxgi-keep-fullscreen-on-focus-loss.patch`](../../../patches/dxvk/dxgi-keep-fullscreen-on-focus-loss.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/dxvk/dxgi-keep-fullscreen-on-focus-loss.patch))
- カテゴリ（所属）: `patches/dxvk`
- タグ（所属・変更パスから分類）: `graphics`, `vulkan`
- 原文の表題: `[PATCH] dxgi: Allow keeping fullscreen presentation on focus loss.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `d8f74fb9d8a59c6138c21fad32c1df3890a10c89`

**パッチの意図（表題の記述）:** `dxgi: Allow keeping fullscreen presentation on focus loss.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:137`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L137)。

## 差分の範囲

- 対象ファイル: 5 件。テキストの変更ブロック（hunk）: 7 件。
  - `dxvk.conf`
  - `src/dxgi/dxgi_options.cpp`
  - `src/dxgi/dxgi_options.h`
  - `src/dxgi/dxgi_swapchain.cpp`
  - `src/util/config/config.cpp`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
