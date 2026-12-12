<!-- generate_catalog.py: generated -->
# 0001-server-Dynamically-relocate-.exes-by-default-too.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/0001-server-Dynamically-relocate-.exes-by-default-too.patch`](../../../../patches/wine-hotfixes/pending/0001-server-Dynamically-relocate-.exes-by-default-too.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/0001-server-Dynamically-relocate-.exes-by-default-too.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] server: Dynamically relocate .exes by default too`
- ヘッダー記載のコミット ID: `e1b4ddc1b28d46403500570219ac1b194e8cf23b`
- ヘッダー記載の日付: `2026-03-18T02:06:16+01:00`
- Git blob: `05ab78c5b289b3307338416191c09cf5cf00c114`

**パッチの意図（表題の記述）:** `server: Dynamically relocate .exes by default too`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/ntdll/unix/virtual.c`
  - `server/mapping.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
