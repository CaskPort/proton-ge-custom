<!-- generate_catalog.py: generated -->
# 0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/llvm-libc/0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de.patch`](../../../../patches/wine-hotfixes/llvm-libc/0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/llvm-libc/0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/llvm-libc`
- タグ（所属・変更パスから分類）: `llvm-libc`
- 原文の表題: `[PATCH 2/2] loader: Do not warn when the interpreter has no _r_debug.`
- ヘッダー記載のコミット ID: `7e2f430b58ae8ad43482a96d1accaff91abbef2f`
- ヘッダー記載の日付: `2026-10-14T14:45:14+01:00`
- Git blob: `4d4a59def980cb3259d6acfe1e8ec71683898b47`

**パッチの意図（表題の記述）:** `loader: Do not warn when the interpreter has no _r_debug.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-llvm-libc-0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-llvm-libc-0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de/definition#L2) （元ファイルの明示記述: `wine-hotfixes/llvm-libc/0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de.patch`、Git blob `a77ee686e59879a102c0ba7dcd1632efff94e7e5`）。
    - 固定 Wine の [series.conf:84](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L84) に登録（有効行の順番 67、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-llvm-libc-0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de/0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-llvm-libc-0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de/0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de.patch) （Git blob `2a1357d5be1e5249c5179115c8acce19dc4d1119`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `loader/preloader.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
