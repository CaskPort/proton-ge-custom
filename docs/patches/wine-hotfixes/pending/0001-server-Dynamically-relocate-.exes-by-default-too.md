<!-- generate_catalog.py: generated -->
# 0001-server-Dynamically-relocate-.exes-by-default-too.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/0001-server-Dynamically-relocate-.exes-by-default-too.patch`](../../../../patches/wine-hotfixes/pending/0001-server-Dynamically-relocate-.exes-by-default-too.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/0001-server-Dynamically-relocate-.exes-by-default-too.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] server: Dynamically relocate .exes by default too`
- ヘッダー記載のコミット ID: `e1b4ddc1b28d46403500570219ac1b194e8cf23b`
- ヘッダー記載の日付: `2026-03-18T02:06:16+01:00`
- Git blob: `05ab78c5b289b3307338416191c09cf5cf00c114`

**パッチの意図（表題の記述）:** `server: Dynamically relocate .exes by default too`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-pending-server-Dynamically-relocate-.exes-by-default-too/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-server-Dynamically-relocate-.exes-by-default-too/definition#L2) （元ファイルの明示記述: `wine-hotfixes/pending/0001-server-Dynamically-relocate-.exes-by-default-too.patch`、Git blob `e1347ea7191915c01ac3346324016d9e32736509`）。
    - 固定 Wine の [series.conf:89](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L89) に登録（有効行の順番 72、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-pending-server-Dynamically-relocate-.exes-by-default-too/0001-server-Dynamically-relocate-.exes-by-default-too.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-server-Dynamically-relocate-.exes-by-default-too/0001-server-Dynamically-relocate-.exes-by-default-too.patch) （Git blob `3d39de5deb3a6e843f976f1767b63720008e4956`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/ntdll/unix/virtual.c`
  - `server/mapping.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
