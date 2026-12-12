<!-- generate_catalog.py: generated -->
# 0001-winex11-Fix-handling-of-window-attributes-for-WS_EX_.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winex11-Window_Style/0001-winex11-Fix-handling-of-window-attributes-for-WS_EX_.patch`](../../../../../patches/wine-hotfixes/wine-staging/winex11-Window_Style/0001-winex11-Fix-handling-of-window-attributes-for-WS_EX_.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winex11-Window_Style/0001-winex11-Fix-handling-of-window-attributes-for-WS_EX_.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winex11-Window_Style`
- タグ（所属・変更パスから分類）: `wine-staging`, `x11`
- 原文の表題: `[PATCH] winex11: Fix handling of window attributes for WS_EX_LAYERED | WS_EX_COMPOSITED.`
- ヘッダー記載のコミット ID: `aa950dc54c214e96f4970a1a55a96f18c291ade7`
- ヘッダー記載の日付: `2015-01-24T05:12:49+01:00`
- Git blob: `2aa2019054f06e89e7609ddddd0095b83d56926f`

**パッチの意図（表題の記述）:** `winex11: Fix handling of window attributes for WS_EX_LAYERED | WS_EX_COMPOSITED.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/winex11.drv/window.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
