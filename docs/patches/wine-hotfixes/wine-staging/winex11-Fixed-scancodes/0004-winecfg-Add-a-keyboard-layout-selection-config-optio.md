<!-- generate_catalog.py: generated -->
# 0004-winecfg-Add-a-keyboard-layout-selection-config-optio.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0004-winecfg-Add-a-keyboard-layout-selection-config-optio.patch`](../../../../../patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0004-winecfg-Add-a-keyboard-layout-selection-config-optio.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0004-winecfg-Add-a-keyboard-layout-selection-config-optio.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes`
- タグ（所属・変更パスから分類）: `wine-staging`
- 原文の表題: `[PATCH 4/9] winecfg: Add a keyboard layout selection config option.`
- ヘッダー記載のコミット ID: `49bbf82c7e59baa89a4323f178e4a6688f669b35`
- ヘッダー記載の日付: `2023-01-06T08:15:41+01:00`
- Git blob: `39df00bf28bcf258781f9742c959c58229cbd250`

**パッチの意図（表題の記述）:** `winecfg: Add a keyboard layout selection config option.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-staging-winex11-fixed-scancodes/0004-winecfg-Add-a-keyboard-layout-selection-config-optio.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/0004-winecfg-Add-a-keyboard-layout-selection-config-optio.patch)（[series.conf:109](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L109) で指定）。
- 補助経路で参照: [`patches/em10debug.sh:197`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L197)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 7 件。
  - `programs/winecfg/input.c`
  - `programs/winecfg/resource.h`
  - `programs/winecfg/winecfg.rc`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
