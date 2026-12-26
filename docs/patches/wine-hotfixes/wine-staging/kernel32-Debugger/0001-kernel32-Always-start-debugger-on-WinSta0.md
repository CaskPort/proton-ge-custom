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

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-staging-kernel32-debugger/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-kernel32-debugger/definition#L2)（元ディレクトリを明記（個別ファイルの同等性を示さない）、blob `9337cd4cb6d1a32eb21d49c10bc9be2f697218d2`、[series.conf:105](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L105) で指定）。
  - 同名の候補: [`patches/ge-staging-kernel32-debugger/0001-kernel32-Always-start-debugger-on-WinSta0.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-kernel32-debugger/0001-kernel32-Always-start-debugger-on-WinSta0.patch)、blob `edcc06b8c186ec92130bc78d156c8b9110be6b0e`。
  - 順序付き変更パス・追加削除行の静的照合: 一致（hunk 1→1、変更行 1→1）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `dlls/kernelbase/debug.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
