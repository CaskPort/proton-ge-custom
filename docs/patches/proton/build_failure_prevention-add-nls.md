<!-- generate_catalog.py: generated -->
# build_failure_prevention-add-nls.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/build_failure_prevention-add-nls.patch`](../../../patches/proton/build_failure_prevention-add-nls.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/build_failure_prevention-add-nls.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] makedep: Add the nls subdir to __tooldeps__`
- ヘッダー記載のコミット ID: `64889703731ec38833154c4b2b882b1fce69f3b8`
- ヘッダー記載の日付: `2025-05-03T04:12:53-07:00`
- Git blob: `c4d6c67d0de6adec180eb67e78ec8604b866ba67`

**パッチの意図（表題の記述）:** `makedep: Add the nls subdir to __tooldeps__`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-proton-build_failure_prevention-add-nls/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-build_failure_prevention-add-nls/definition#L2) （元ファイルの明示記述: `proton/build_failure_prevention-add-nls.patch`、Git blob `60ff7baa7b258df82624f09add2d556a06be1fce`）。
    - 固定 Wine の [series.conf:95](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L95) に登録（有効行の順番 77、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-proton-build_failure_prevention-add-nls/0001-build_failure_prevention-add-nls.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-build_failure_prevention-add-nls/0001-build_failure_prevention-add-nls.patch) （Git blob `f3ae2a0a5ce9562ed07cb678f6500f7f01abce65`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `tools/makedep.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
