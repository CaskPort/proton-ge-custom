<!-- generate_catalog.py: generated -->
# server-dont-touch-freed-handle-table-in-close-handle.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/server-dont-touch-freed-handle-table-in-close-handle.patch`](../../../../patches/wine-hotfixes/pending/server-dont-touch-freed-handle-table-in-close-handle.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/server-dont-touch-freed-handle-table-in-close-handle.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] server: Don't touch a freed handle table in close_handle().`
- ヘッダー記載のコミット ID: `4fcef5462e55bb3f0005e9762fb2e9592c85b095`
- ヘッダー記載の日付: `2026-09-26T12:29:23-07:00`
- Git blob: `8900bcd8b4b97be147c0f8f60e6f5adb2ae1c768`

**パッチの意図（表題の記述）:** `server: Don't touch a freed handle table in close_handle().`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-pending-server-dont-touch-freed-handle-table-in-close-handle/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-server-dont-touch-freed-handle-table-in-close-handle/definition#L2)（元ファイルを明記、blob `e3dd6142e554c3bdf73a3f47b88bd8f93551fefe`、[series.conf:80](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L80) で指定）。
  - 系列内の移植先: [`patches/ge-pending-server-dont-touch-freed-handle-table-in-close-handle/0001-server-dont-touch-freed-handle-table-in-close-handle.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-server-dont-touch-freed-handle-table-in-close-handle/0001-server-dont-touch-freed-handle-table-in-close-handle.patch)、blob `3568d04b3b66d0ffab7644602aa36af41dd3323a`。
  - 順序付き変更パス・追加削除行の静的照合: 不一致（hunk 1→1、変更行 25→26）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `server/handle.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
