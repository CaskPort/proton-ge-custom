<!-- generate_catalog.py: generated -->
# 0001-kernel32-Always-start-debugger-on-WinSta0.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/kernel32-Debugger/0001-kernel32-Always-start-debugger-on-WinSta0.patch`](../../../../../patches/wine-hotfixes/wine-staging/kernel32-Debugger/0001-kernel32-Always-start-debugger-on-WinSta0.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/kernel32-Debugger/0001-kernel32-Always-start-debugger-on-WinSta0.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/kernel32-Debugger`
- タグ（所属・変更パスから分類）: `wine-staging`
- 原文の表題: `[PATCH] kernel32: Always start debugger on WinSta0.`
- ヘッダー記載のコミット ID: `4dfa7d8a06e20d9888398298e03c20fac89a9fdf`
- ヘッダー記載の日付: `2017-01-13T01:59:13+01:00`
- Git blob: `ca3eaba93a2df3d5da337118c4f24394b524ad35`

**パッチの意図（表題の記述）:** `kernel32: Always start debugger on WinSta0.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-staging-kernel32-debugger/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-kernel32-debugger/definition#L2) （元ディレクトリの明示記述: `patches/wine-hotfixes/wine-staging/kernel32-Debugger/`、Git blob `9337cd4cb6d1a32eb21d49c10bc9be2f697218d2`）。
    - 固定 Wine の [series.conf:105](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L105) に登録（有効行の順番 87、静的な設定）。
    - 同名の直下候補（名前と系列の根拠であり同等性の証明ではない）:
      - [`patches/ge-staging-kernel32-debugger/0001-kernel32-Always-start-debugger-on-WinSta0.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-kernel32-debugger/0001-kernel32-Always-start-debugger-on-WinSta0.patch) （Git blob `edcc06b8c186ec92130bc78d156c8b9110be6b0e`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `dlls/kernelbase/debug.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
