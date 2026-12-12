<!-- generate_catalog.py: generated -->
# winewayland-ignore-steam-desktop-virtual-controller.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/em-fixups/winewayland-ignore-steam-desktop-virtual-controller.patch`](../../../../patches/wine-hotfixes/em-fixups/winewayland-ignore-steam-desktop-virtual-controller.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups/winewayland-ignore-steam-desktop-virtual-controller.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/em-fixups`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] setupapi: Hide disabled Steam Input virtual controllers.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-07-24T20:00:00-06:00`
- Git blob: `5db9b1adf56a55b1ab7a7208b4d5d767071f5a4a`

**パッチの意図（表題の記述）:** `setupapi: Hide disabled Steam Input virtual controllers.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:272`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L272)。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 6 件。
  - `dlls/cfgmgr32/cfgmgr32.c`
  - `dlls/setupapi/devinst.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
