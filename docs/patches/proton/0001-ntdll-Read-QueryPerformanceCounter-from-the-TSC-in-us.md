<!-- generate_catalog.py: generated -->
# 0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.patch`](../../../patches/proton/0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] ntdll: Read QueryPerformanceCounter from the TSC in user mode.`
- ヘッダー記載のコミット ID: `6416d5f57dcfbf333051483c2b1939c93b12382f`
- ヘッダー記載の日付: `2026-09-11T00:13:32+02:00`
- Git blob: `8db6a3545e375aa64e98e598c60dffa442832184`

**パッチの意図（表題の記述）:** `ntdll: Read QueryPerformanceCounter from the TSC in user mode.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-proton-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us/definition#L2) （元ファイルの明示記述: `proton/0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.patch`、Git blob `c9caa291de9aa467252dfe29935f17b758fb5693`）。
    - 固定 Wine の [series.conf:100](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L100) に登録（有効行の順番 82、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-proton-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us/0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us/0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.patch) （Git blob `300995543f23ff0e27095faf7220ba9cbcfbd88e`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/ntdll/time.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
