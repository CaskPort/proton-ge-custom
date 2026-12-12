<!-- generate_catalog.py: generated -->
# 0036-winewayland-run-event-dispatcher-as-system-thread.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/em-fixups/0036-winewayland-run-event-dispatcher-as-system-thread.patch`](../../../../patches/wine-hotfixes/em-fixups/0036-winewayland-run-event-dispatcher-as-system-thread.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups/0036-winewayland-run-event-dispatcher-as-system-thread.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/em-fixups`
- タグ（所属・変更パスから分類）: `wayland`
- 原文の表題: `[PATCH] winewayland: Run the event dispatcher as a system thread`
- ヘッダー記載のコミット ID: `96e31d8dcb41a3c966b6c7f8d940f0bb0276c735`
- ヘッダー記載の日付: `2026-09-03T16:41:45-06:00`
- Git blob: `e6cb905e9823f5564d1a87a4df9feb5f47320ee7`

**パッチの意図（表題の記述）:** `winewayland: Run the event dispatcher as a system thread`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:272`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L272)。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 5 件。
  - `dlls/ntdll/unix/signal_arm64.c`
  - `dlls/winewayland.drv/dllmain.c`
  - `dlls/winewayland.drv/waylanddrv_main.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
