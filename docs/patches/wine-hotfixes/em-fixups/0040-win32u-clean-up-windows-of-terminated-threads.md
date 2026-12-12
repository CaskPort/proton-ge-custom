<!-- generate_catalog.py: generated -->
# 0040-win32u-clean-up-windows-of-terminated-threads.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/em-fixups/0040-win32u-clean-up-windows-of-terminated-threads.patch`](../../../../patches/wine-hotfixes/em-fixups/0040-win32u-clean-up-windows-of-terminated-threads.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups/0040-win32u-clean-up-windows-of-terminated-threads.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/em-fixups`
- タグ（所属・変更パスから分類）: `changes-tests`, `x11`
- 原文の表題: `[PATCH] win32u: Release windows abandoned by terminated threads`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-09-06T14:00:00-06:00`
- Git blob: `e297a5bc5d9b98fdf66b3cc9483ea9bcb76d826e`

**パッチの意図（表題の記述）:** `win32u: Release windows abandoned by terminated threads`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:272`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L272)。

## 差分の範囲

- 対象ファイル: 10 件。テキストの変更ブロック（hunk）: 15 件。
  - `dlls/user32/tests/win.c`
  - `dlls/win32u/message.c`
  - `dlls/win32u/ntuser_private.h`
  - `dlls/win32u/win32u_private.h`
  - `dlls/win32u/window.c`
  - `dlls/winex11.drv/window.c`
  - `include/ntuser.h`
  - `server/queue.c`
  - `server/user.h`
  - `server/window.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
