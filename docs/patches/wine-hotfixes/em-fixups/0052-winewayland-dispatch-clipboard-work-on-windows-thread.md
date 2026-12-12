<!-- generate_catalog.py: generated -->
# 0052-winewayland-dispatch-clipboard-work-on-windows-thread.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/em-fixups/0052-winewayland-dispatch-clipboard-work-on-windows-thread.patch`](../../../../patches/wine-hotfixes/em-fixups/0052-winewayland-dispatch-clipboard-work-on-windows-thread.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups/0052-winewayland-dispatch-clipboard-work-on-windows-thread.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/em-fixups`
- タグ（所属・変更パスから分類）: `wayland`
- 原文の表題: `[PATCH] winewayland: Dispatch clipboard work on the Windows clipboard thread.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-09-20T08:00:00-06:00`
- Git blob: `18a92d167f8baa5f4f49d88d7c9ae9a026878f12`

**パッチの意図（表題の記述）:** `winewayland: Dispatch clipboard work on the Windows clipboard thread.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:272`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L272)。
- Wine ピンに同一 blob: [`patches/ge-em-fixups/disabled/0052-winewayland-dispatch-clipboard-work-on-windows-thread.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-em-fixups/disabled/0052-winewayland-dispatch-clipboard-work-on-windows-thread.patch)（適用対象の直下 glob には含まれない）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 10 件。
  - `dlls/winewayland.drv/wayland_data_device.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
