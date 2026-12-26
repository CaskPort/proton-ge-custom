<!-- generate_catalog.py: generated -->
# ws2_32-validate-connect-address.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/ws2_32-validate-connect-address.patch`](../../../../patches/wine-hotfixes/pending/ws2_32-validate-connect-address.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/ws2_32-validate-connect-address.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] ws2_32: Avoid dereferencing a missing connect address.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-07-21T23:30:00-06:00`
- Git blob: `b22162c004ef59ac48891e7f099d6f84cead1469`

**パッチの意図（表題の記述）:** `ws2_32: Avoid dereferencing a missing connect address.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-pending-ws2_32-validate-connect-address/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ws2_32-validate-connect-address/definition#L2)（元ファイルを明記、blob `fb932d0b87068919ff11f3ca6d951ec76be414d3`、[series.conf:64](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L64) で指定）。
  - 系列内の移植先: [`patches/ge-pending-ws2_32-validate-connect-address/0001-ws2_32-validate-connect-address.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ws2_32-validate-connect-address/0001-ws2_32-validate-connect-address.patch)、blob `b619d2a5f95628a244878a428d241c440b422c4f`。
  - テキスト差分の比較は未確認。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/ws2_32/socket.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
