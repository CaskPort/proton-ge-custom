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

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-pending-ntdll-keep-builtin-amd-ags-ahead-of-version-heuristic/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ntdll-keep-builtin-amd-ags-ahead-of-version-heuristic/definition#L2)（元ファイルを明記、blob `0185e3c779a8f00bb870c7f3f5c2783b66902245`、[series.conf:81](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L81) で指定）。
  - 系列内の移植先: [`patches/ge-pending-ntdll-keep-builtin-amd-ags-ahead-of-version-heuristic/0001-ntdll-keep-builtin-amd-ags-ahead-of-version-heuristic.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ntdll-keep-builtin-amd-ags-ahead-of-version-heuristic/0001-ntdll-keep-builtin-amd-ags-ahead-of-version-heuristic.patch)、blob `3f1d76ab8adb746bde7d3bbf412bcc0a6b9fa6ec`。
  - 順序付き変更パス・追加削除行の静的照合: 不一致（hunk 2→2、変更行 4→11）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/ntdll/unix/loadorder.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
