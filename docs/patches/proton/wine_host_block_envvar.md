<!-- generate_catalog.py: generated -->
# wine_host_block_envvar.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/wine_host_block_envvar.patch`](../../../patches/proton/wine_host_block_envvar.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/wine_host_block_envvar.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: 不明（構造化された Subject ヘッダーなし）
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `073123ca776480563ddae20e4559e80c48009768`

**パッチの意図:** ヘッダーからは特定できない。ファイル名や変更パスは手がかりだが、意図と同一視しない。

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-proton-wine_host_block_envvar/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-wine_host_block_envvar/definition#L2)（元ファイルを明記、blob `841745204b098c9c9397c38fb7bc825df0947552`、[series.conf:97](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L97) で指定）。
  - 系列内の移植先: [`patches/ge-proton-wine_host_block_envvar/0001-wine_host_block_envvar.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-wine_host_block_envvar/0001-wine_host_block_envvar.patch)、blob `a68419f49f5dd53dd1d96bc959c58ec4e9a33761`。
  - 順序付き変更パス・追加削除行の静的照合: 不一致（hunk 3→2、変更行 46→46）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/ws2_32/protocol.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
