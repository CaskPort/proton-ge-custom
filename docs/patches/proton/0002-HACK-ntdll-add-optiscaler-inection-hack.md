<!-- generate_catalog.py: generated -->
# 0002-HACK-ntdll-add-optiscaler-inection-hack.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/0002-HACK-ntdll-add-optiscaler-inection-hack.patch`](../../../patches/proton/0002-HACK-ntdll-add-optiscaler-inection-hack.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/0002-HACK-ntdll-add-optiscaler-inection-hack.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] HACK: ntdll: add optiscaler injection hack`
- ヘッダー記載のコミット ID: `205eed0037fbcd9ab69cc7bff75ff7335d55712c`
- ヘッダー記載の日付: `2026-05-19T17:54:37+03:00`
- Git blob: `0eae687027a9108d7ceb605602861bb4e831f202`

**パッチの意図（表題の記述）:** `HACK: ntdll: add optiscaler injection hack`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-proton-HACK-ntdll-add-optiscaler-inection-hack/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-HACK-ntdll-add-optiscaler-inection-hack/definition#L2) （元ファイルの明示記述: `proton/0002-HACK-ntdll-add-optiscaler-inection-hack.patch`、Git blob `1b3c4d1d8c3ce8617182e7de152b0d42f3a18f21`）。
    - 固定 Wine の [series.conf:99](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L99) に登録（有効行の順番 81、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-proton-HACK-ntdll-add-optiscaler-inection-hack/0002-HACK-ntdll-add-optiscaler-inection-hack.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-HACK-ntdll-add-optiscaler-inection-hack/0002-HACK-ntdll-add-optiscaler-inection-hack.patch) （Git blob `93bf81d7ecaa09f312e315ffb9519f7e11c9684f`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/ntdll/loader.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
