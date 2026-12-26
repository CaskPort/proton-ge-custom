<!-- generate_catalog.py: generated -->
# 0001-winecfg-Move-input-config-options-to-a-dedicated-tab.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0001-winecfg-Move-input-config-options-to-a-dedicated-tab.patch`](../../../../../patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0001-winecfg-Move-input-config-options-to-a-dedicated-tab.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0001-winecfg-Move-input-config-options-to-a-dedicated-tab.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes`
- タグ（所属・変更パスから分類）: `wine-staging`
- 原文の表題: `[PATCH 1/9] winecfg: Move input config options to a dedicated tab.`
- ヘッダー記載のコミット ID: `7fe0267bfbf327402b863a11408594a0786ec8ae`
- ヘッダー記載の日付: `2023-01-05T21:16:38+01:00`
- Git blob: `312affd01b64d5b937cc7fd15364afb8c6f91dd2`

**パッチの意図（表題の記述）:** `winecfg: Move input config options to a dedicated tab.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-staging-winex11-fixed-scancodes/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/definition#L2)（元ディレクトリを明記（個別ファイルの同等性を示さない）、blob `9eec61b0bb422856b05b2b46fa2c62271c43d77a`、[series.conf:109](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L109) で指定）。
  - 同名の候補: [`patches/ge-staging-winex11-fixed-scancodes/0001-winecfg-Move-input-config-options-to-a-dedicated-tab.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/0001-winecfg-Move-input-config-options-to-a-dedicated-tab.patch)、blob `57755ea1de6c42abc9c2dec274cc4570bfd03a94`。
  - テキスト差分の比較は未確認。
  - 機能同等性、適用、ビルド、実行結果は未検証。
- 補助経路で参照: [`patches/em10debug.sh:197`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L197)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 8 件。テキストの変更ブロック（hunk）: 18 件。
  - `MAINTAINERS`
  - `programs/winecfg/Makefile.in`
  - `programs/winecfg/input.c`
  - `programs/winecfg/main.c`
  - `programs/winecfg/resource.h`
  - `programs/winecfg/winecfg.h`
  - `programs/winecfg/winecfg.rc`
  - `programs/winecfg/x11drvdlg.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
