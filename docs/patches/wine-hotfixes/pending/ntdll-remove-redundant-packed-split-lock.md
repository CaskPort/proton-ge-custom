<!-- generate_catalog.py: generated -->
# ntdll-remove-redundant-packed-split-lock.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/ntdll-remove-redundant-packed-split-lock.patch`](../../../../patches/wine-hotfixes/pending/ntdll-remove-redundant-packed-split-lock.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/ntdll-remove-redundant-packed-split-lock.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] ntdll: Remove a redundant packed-code split lock`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `7648a78f798dcf057578a15edc3fb9702ec3d326`

**パッチの意図（表題の記述）:** `ntdll: Remove a redundant packed-code split lock`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-pending-ntdll-remove-redundant-packed-split-lock/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ntdll-remove-redundant-packed-split-lock/definition#L2) （元ファイルの明示記述: `wine-hotfixes/pending/ntdll-remove-redundant-packed-split-lock.patch`、Git blob `daf4069c1e4bbbe90f477a5c6dce38b6946724e4`）。
    - 固定 Wine の [series.conf:78](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L78) に登録（有効行の順番 61、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-pending-ntdll-remove-redundant-packed-split-lock/0001-ntdll-remove-redundant-packed-split-lock.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ntdll-remove-redundant-packed-split-lock/0001-ntdll-remove-redundant-packed-split-lock.patch) （Git blob `aa444b5bc02c7df1dd6a7254c75d1cd422510bef`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/ntdll/unix/loader.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
