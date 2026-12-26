<!-- generate_catalog.py: generated -->
# d2d1-register-tint-effect.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/d2d1-register-tint-effect.patch`](../../../../patches/wine-hotfixes/pending/d2d1-register-tint-effect.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/d2d1-register-tint-effect.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `changes-tests`
- 原文の表題: `[PATCH] d2d1: Register the Tint effect and expose its properties.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `d164f754560c7913733ede2b1d5f6d8f07325a89`

**パッチの意図（表題の記述）:** `d2d1: Register the Tint effect and expose its properties.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-pending-d2d1-register-tint-effect/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-d2d1-register-tint-effect/definition#L2)（元ファイルを明記、blob `2815bdc383b55f33d59f14d6f4e19bb647a66bb9`、[series.conf:60](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L60) で指定）。
  - 系列内の移植先: [`patches/ge-pending-d2d1-register-tint-effect/0001-d2d1-register-tint-effect.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-d2d1-register-tint-effect/0001-d2d1-register-tint-effect.patch)、blob `e5322884fcd9dd2bf035de380ae9339feda6b733`。
  - 順序付き変更パス・追加削除行の静的照合: 一致（hunk 6→6、変更行 123→123）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 6 件。
  - `dlls/d2d1/effect.c`
  - `include/d2d1effects_2.idl`
  - `dlls/d2d1/tests/d2d1.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
