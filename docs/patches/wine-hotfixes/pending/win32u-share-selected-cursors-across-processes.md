<!-- generate_catalog.py: generated -->
# win32u-share-selected-cursors-across-processes.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/win32u-share-selected-cursors-across-processes.patch`](../../../../patches/wine-hotfixes/pending/win32u-share-selected-cursors-across-processes.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/win32u-share-selected-cursors-across-processes.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `changes-tests`
- 原文の表題: `[PATCH] win32u: Share selected cursor images across processes.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-09-15T11:00:00-06:00`
- Git blob: `e09277efccec433e0a0c238d457303060d4e39d6`

**パッチの意図（表題の記述）:** `win32u: Share selected cursor images across processes.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 12 件。
  - `dlls/win32u/cursoricon.c`
  - `dlls/user32/tests/cursoricon.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
