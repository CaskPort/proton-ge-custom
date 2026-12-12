<!-- generate_catalog.py: generated -->
# 0072-winewayland-destroy-owned-popups-before-their-parent-role.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/em-fixups/0072-winewayland-destroy-owned-popups-before-their-parent-role.patch`](../../../../patches/wine-hotfixes/em-fixups/0072-winewayland-destroy-owned-popups-before-their-parent-role.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups/0072-winewayland-destroy-owned-popups-before-their-parent-role.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/em-fixups`
- タグ（所属・変更パスから分類）: `wayland`
- 原文の表題: `[PATCH] winewayland: Destroy owned popups before their parent's role.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `ccf465b6467f651b15c465e1c987855e33012173`

**パッチの意図（表題の記述）:** `winewayland: Destroy owned popups before their parent's role.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:272`](../../../../patches/protonprep-valve-staging.sh#L272)。
- Wine ピンに同一 blob: [`patches/ge-em-fixups/disabled/0072-winewayland-destroy-owned-popups-before-their-parent-role.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-em-fixups/disabled/0072-winewayland-destroy-owned-popups-before-their-parent-role.patch)（[series.conf:32](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L32) で指定）。
- Wine ピン経由と Proton 側の両方に同じ blob がある。再適用の成否や最終ツリーへの反映は未確認。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/winewayland.drv/wayland_surface.c`
  - `dlls/winewayland.drv/waylanddrv.h`
  - `dlls/winewayland.drv/window.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
