<!-- generate_catalog.py: generated -->
# 0002-ntdll-allow-disabling-executable-ASLR.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/0002-ntdll-allow-disabling-executable-ASLR.patch`](../../../../patches/wine-hotfixes/pending/0002-ntdll-allow-disabling-executable-ASLR.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/0002-ntdll-allow-disabling-executable-ASLR.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] ntdll: Allow disabling executable ASLR per process`
- ヘッダー記載のコミット ID: `2a511ce2833216053355ee1afb85335434cd54c4`
- ヘッダー記載の日付: `2026-08-10T14:00:00-06:00`
- Git blob: `3216495faeb5bc2867139f27233d3bacc6209a2c`

**パッチの意図（表題の記述）:** `ntdll: Allow disabling executable ASLR per process`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-pending-ntdll-allow-disabling-executable-ASLR/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ntdll-allow-disabling-executable-ASLR/definition#L2)（元ファイルを明記、blob `16ab77d6a68906bca1d278a035794f25964b2d73`、[series.conf:90](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L90) で指定）。
  - 系列内の移植先: [`patches/ge-pending-ntdll-allow-disabling-executable-ASLR/0002-ntdll-allow-disabling-executable-ASLR.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ntdll-allow-disabling-executable-ASLR/0002-ntdll-allow-disabling-executable-ASLR.patch)、blob `be8312d8fc455cde20da29d66aa081d04295eb68`。
  - 順序付き変更パス・追加削除行の静的照合: 不一致（hunk 2→2、変更行 3→3）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/ntdll/unix/virtual.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
