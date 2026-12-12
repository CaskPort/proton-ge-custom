<!-- generate_catalog.py: generated -->
# win32u-release-images-presented-to-hidden-windows.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/win32u-release-images-presented-to-hidden-windows.patch`](../../../../patches/wine-hotfixes/pending/win32u-release-images-presented-to-hidden-windows.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/win32u-release-images-presented-to-hidden-windows.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] win32u: Release swapchain images presented to hidden windows.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-10-20T20:00:00-06:00`
- Git blob: `ccbc7afd110514cb8c5b5d16ce7542e917dd1344`

**パッチの意図（表題の記述）:** `win32u: Release swapchain images presented to hidden windows.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:778`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L778)。
- Wine ピンに同一 blob: [`patches/ge-pending-win32u-release-images-presented-to-hidden-windows/0001-win32u-release-images-presented-to-hidden-windows.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-win32u-release-images-presented-to-hidden-windows/0001-win32u-release-images-presented-to-hidden-windows.patch)（所属ディレクトリは series.conf の有効行に登録なし）。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 7 件。
  - `include/wine/vulkan_driver.h`
  - `dlls/win32u/vulkan.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
