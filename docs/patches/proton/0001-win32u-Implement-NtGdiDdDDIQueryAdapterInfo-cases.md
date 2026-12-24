<!-- generate_catalog.py: generated -->
# 0001-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/0001-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases.patch`](../../../patches/proton/0001-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/0001-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] win32u: Implement NtGdiDdDDIQueryAdapterInfo cases`
- ヘッダー記載のコミット ID: `ca31adff8e084293d9a7b0a1cd81f6916ff59c4e`
- ヘッダー記載の日付: `2026-08-13T14:38:55+01:00`
- Git blob: `854e9fb499cd7f218ba6c7eefdd58058a4629372`

**パッチの意図（表題の記述）:** `win32u: Implement NtGdiDdDDIQueryAdapterInfo cases`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-proton-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases/definition#L2) （元ファイルの明示記述: `proton/0001-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases.patch`、Git blob `63e00e51230a74ecc8d877ef72aca367e3e8710b`）。
    - 固定 Wine の [series.conf:93](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L93) に登録（有効行の順番 76、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-proton-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases/0001-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases/0001-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases.patch) （Git blob `1c48b89667238bb4157d3f5609e5ce0eb02f5e3c`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 4 件。
  - `dlls/win32u/d3dkmt.c`
  - `include/ddk/d3dkmthk.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
