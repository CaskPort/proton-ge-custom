<!-- generate_catalog.py: generated -->
# ntdll-keep-builtin-amd-ags-ahead-of-version-heuristic.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/ntdll-keep-builtin-amd-ags-ahead-of-version-heuristic.patch`](../../../../patches/wine-hotfixes/pending/ntdll-keep-builtin-amd-ags-ahead-of-version-heuristic.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/ntdll-keep-builtin-amd-ags-ahead-of-version-heuristic.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] ntdll: Keep builtin amd_ags_x64 ahead of version heuristic`
- ヘッダー記載のコミット ID: `6d4a4fc6f709b44210d042453f8b96fc28e193d9`
- ヘッダー記載の日付: `2026-08-31T10:00:00-06:00`
- Git blob: `39eca77fa0a3ac7e289dfaac73dc493b99287198`

**パッチの意図（表題の記述）:** `ntdll: Keep builtin amd_ags_x64 ahead of version heuristic`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/ntdll/unix/loadorder.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
