<!-- generate_catalog.py: generated -->
# 0022-winewayland-host-fullscreen-backing-windows-below-render-owner.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/em-fixups/0022-winewayland-host-fullscreen-backing-windows-below-render-owner.patch`](../../../../patches/wine-hotfixes/em-fixups/0022-winewayland-host-fullscreen-backing-windows-below-render-owner.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups/0022-winewayland-host-fullscreen-backing-windows-below-render-owner.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/em-fixups`
- タグ（所属・変更パスから分類）: `wayland`
- 原文の表題: `[PATCH] winewayland: Host fullscreen backing windows below render owner`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-31T10:00:00-06:00`
- Git blob: `3e168663d3ad56db38e47882aba7c4b5874e64a4`

**パッチの意図（表題の記述）:** `winewayland: Host fullscreen backing windows below render owner`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:272`](../../../../patches/protonprep-valve-staging.sh#L272)。
- Wine ピンに同一 blob: [`patches/ge-em-fixups/disabled/0022-winewayland-host-fullscreen-backing-windows-below-render-owner.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-em-fixups/disabled/0022-winewayland-host-fullscreen-backing-windows-below-render-owner.patch)（[series.conf:32](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L32) で指定）。
- Wine ピン経由と Proton 側の両方に同じ blob がある。再適用の成否や最終ツリーへの反映は未確認。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 15 件。
  - `dlls/winewayland.drv/wayland_surface.c`
  - `dlls/winewayland.drv/waylanddrv.h`
  - `dlls/winewayland.drv/window.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
