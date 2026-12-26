<!-- generate_catalog.py: generated -->
# 0003-winex11-Write-supported-keyboard-layout-list-in-regi.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0003-winex11-Write-supported-keyboard-layout-list-in-regi.patch`](../../../../../patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0003-winex11-Write-supported-keyboard-layout-list-in-regi.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0003-winex11-Write-supported-keyboard-layout-list-in-regi.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes`
- タグ（所属・変更パスから分類）: `wine-staging`, `x11`
- 原文の表題: `[PATCH 3/9] winex11: Write supported keyboard layout list in registry.`
- ヘッダー記載のコミット ID: `12f210bcd801f46ba5fa1c4f677c23c3cd07d6ab`
- ヘッダー記載の日付: `2023-01-06T08:09:11+01:00`
- Git blob: `f53815df6d4bbe5e4b9995926ee1d3fb18c2cd8b`

**パッチの意図（表題の記述）:** `winex11: Write supported keyboard layout list in registry.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-staging-winex11-fixed-scancodes/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/definition#L2)（元ディレクトリを明記（個別ファイルの同等性を示さない）、blob `9eec61b0bb422856b05b2b46fa2c62271c43d77a`、[series.conf:109](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L109) で指定）。
  - 同名の候補: [`patches/ge-staging-winex11-fixed-scancodes/0003-winex11-Write-supported-keyboard-layout-list-in-regi.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/0003-winex11-Write-supported-keyboard-layout-list-in-regi.patch)、blob `ae796b43bdcc4309954bd1728107b7b0b3982103`。
  - 順序付き変更パス・追加削除行の静的照合: 一致（hunk 4→4、変更行 43→43）。
  - 機能同等性、適用、ビルド、実行結果は未検証。
- 補助経路で参照: [`patches/em10debug.sh:197`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L197)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 4 件。
  - `dlls/winex11.drv/keyboard.c`
  - `dlls/winex11.drv/x11drv.h`
  - `dlls/winex11.drv/x11drv_main.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
