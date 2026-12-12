<!-- generate_catalog.py: generated -->
# dxgi-respect-output-hdr-state.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/dxvk/dxgi-respect-output-hdr-state.patch`](../../../patches/dxvk/dxgi-respect-output-hdr-state.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/dxvk/dxgi-respect-output-hdr-state.patch))
- カテゴリ（所属）: `patches/dxvk`
- タグ（所属・変更パスから分類）: `graphics`, `vulkan`
- 原文の表題: `[PATCH] dxgi: Require an HDR-enabled output before advertising HDR.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `9fa3b4c78440596ecf5cc89f8a5f8d5e3e28a9a3`

**パッチの意図（表題の記述）:** `dxgi: Require an HDR-enabled output before advertising HDR.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:144`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L144)。

## 差分の範囲

- 対象ファイル: 7 件。テキストの変更ブロック（hunk）: 8 件。
  - `src/dxgi/dxgi_output.cpp`
  - `src/dxgi/dxgi_swapchain.cpp`
  - `src/wsi/win32/wsi_monitor_win32.cpp`
  - `src/wsi/win32/wsi_platform_win32.h`
  - `src/wsi/wsi_monitor.h`
  - `src/wsi/wsi_platform.cpp`
  - `src/wsi/wsi_platform.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
