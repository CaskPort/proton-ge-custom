<!-- generate_catalog.py: generated -->
# 83-nv_low_latency_wine.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/83-nv_low_latency_wine.patch`](../../../patches/proton/83-nv_low_latency_wine.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/83-nv_low_latency_wine.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] win32u: Add support for VK_NV_low_latency2`
- ヘッダー記載のコミット ID: `0f0ea0f61b1300e5b2e0ff250dbc66f52931e611`
- ヘッダー記載の日付: `2023-10-11T15:43:36-07:00`
- Git blob: `5156fbb224d711ce7399ccc31eaae1cc5267e306`

**パッチの意図（表題の記述）:** `win32u: Add support for VK_NV_low_latency2`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:698`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L698)。
- Wine ピンに同一 blob: [`patches/ge-proton-nv_low_latency_wine/0083-nv_low_latency_wine.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-nv_low_latency_wine/0083-nv_low_latency_wine.patch)（所属ディレクトリは series.conf の有効行に登録なし）。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 7 件。
  - `dlls/win32u/vulkan.c`
  - `include/wine/vulkan_driver.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
