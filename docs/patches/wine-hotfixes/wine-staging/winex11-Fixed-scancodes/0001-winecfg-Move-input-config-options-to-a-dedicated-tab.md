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

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-staging-winex11-fixed-scancodes/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/definition#L2) （元ディレクトリの明示記述: `patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/`、Git blob `9eec61b0bb422856b05b2b46fa2c62271c43d77a`）。
    - 固定 Wine の [series.conf:109](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L109) に登録（有効行の順番 90、静的な設定）。
    - 同名の直下候補（名前と系列の根拠であり同等性の証明ではない）:
      - [`patches/ge-staging-winex11-fixed-scancodes/0001-winecfg-Move-input-config-options-to-a-dedicated-tab.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/0001-winecfg-Move-input-config-options-to-a-dedicated-tab.patch) （Git blob `57755ea1de6c42abc9c2dec274cc4570bfd03a94`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。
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
