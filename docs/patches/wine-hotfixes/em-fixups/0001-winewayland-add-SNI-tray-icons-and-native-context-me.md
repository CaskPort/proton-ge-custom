<!-- generate_catalog.py: generated -->
# 0001-winewayland-add-SNI-tray-icons-and-native-context-me.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/em-fixups/0001-winewayland-add-SNI-tray-icons-and-native-context-me.patch`](../../../../patches/wine-hotfixes/em-fixups/0001-winewayland-add-SNI-tray-icons-and-native-context-me.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups/0001-winewayland-add-SNI-tray-icons-and-native-context-me.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/em-fixups`
- タグ（所属・変更パスから分類）: `wayland`, `x11`
- 原文の表題: `[PATCH] winewayland: add SNI tray icons and native context menus`
- ヘッダー記載のコミット ID: `6d9a433ce337a6b517703bf9cc3504a364163238`
- ヘッダー記載の日付: `2026-08-14T23:46:10-06:00`
- Git blob: `62bef35aa97045888764757bd3cc8c9eb2938137`

**パッチの意図（表題の記述）:** `winewayland: add SNI tray icons and native context menus`

## 適用経路

**Proton 側で明示除外**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:274`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L274)。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補助経路で参照: [`patches/em10debug.sh:90`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L90)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 24 件。テキストの変更ブロック（hunk）: 53 件。
  - `dlls/shell32/Makefile.in`
  - `dlls/shell32/systray.c`
  - `dlls/win32u/Makefile.in`
  - `dlls/win32u/input.c`
  - `dlls/win32u/menu.c`
  - `dlls/win32u/ntuser_private.h`
  - `dlls/win32u/sni.c`
  - `dlls/win32u/systray.c`
  - `dlls/win32u/window.c`
  - `dlls/wineandroid.drv/window.c`
  - `dlls/winemac.drv/window.c`
  - `dlls/winewayland.drv/Makefile.in`
  - `dlls/winewayland.drv/display.c`
  - `dlls/winewayland.drv/wayland.c`
  - `dlls/winewayland.drv/wayland_keyboard.c`
  - `dlls/winewayland.drv/wayland_pointer.c`
  - `dlls/winewayland.drv/wayland_surface.c`
  - `dlls/winewayland.drv/waylanddrv.h`
  - `dlls/winewayland.drv/window.c`
  - `dlls/winewayland.drv/wlr-layer-shell-unstable-v1.xml`
  - `dlls/winex11.drv/window.c`
  - `dlls/wow64win/user.c`
  - `include/ntuser.h`
  - `include/wine/gdi_driver.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
