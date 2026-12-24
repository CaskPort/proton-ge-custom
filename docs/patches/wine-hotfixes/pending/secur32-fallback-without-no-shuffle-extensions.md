<!-- generate_catalog.py: generated -->
# secur32-fallback-without-no-shuffle-extensions.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/secur32-fallback-without-no-shuffle-extensions.patch`](../../../../patches/wine-hotfixes/pending/secur32-fallback-without-no-shuffle-extensions.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/secur32-fallback-without-no-shuffle-extensions.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] secur32: Fall back when GnuTLS lacks NO_SHUFFLE_EXTENSIONS.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-07-22T00:00:00-06:00`
- Git blob: `d0d2c58ca8ed5624e253650749efcde44350368a`

**パッチの意図（表題の記述）:** `secur32: Fall back when GnuTLS lacks NO_SHUFFLE_EXTENSIONS.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-pending-secur32-fallback-without-no-shuffle-extensions/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-secur32-fallback-without-no-shuffle-extensions/definition#L2) （元ファイルの明示記述: `wine-hotfixes/pending/secur32-fallback-without-no-shuffle-extensions.patch`、Git blob `b7dc27a75490251bb144199ff36150946c280a50`）。
    - 固定 Wine の [series.conf:66](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L66) に登録（有効行の順番 52、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-pending-secur32-fallback-without-no-shuffle-extensions/0001-secur32-fallback-without-no-shuffle-extensions.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-secur32-fallback-without-no-shuffle-extensions/0001-secur32-fallback-without-no-shuffle-extensions.patch) （Git blob `9200f196d2d1ab77267ae89b0b9710cca9bb87a3`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/secur32/schannel_gnutls.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
