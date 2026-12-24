<!-- generate_catalog.py: generated -->
# 0004-programs-winedevice-Load-some-common-drivers-and-fix.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winedevice-Default_Drivers/0004-programs-winedevice-Load-some-common-drivers-and-fix.patch`](../../../../../patches/wine-hotfixes/wine-staging/winedevice-Default_Drivers/0004-programs-winedevice-Load-some-common-drivers-and-fix.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winedevice-Default_Drivers/0004-programs-winedevice-Load-some-common-drivers-and-fix.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winedevice-Default_Drivers`
- タグ（所属・変更パスから分類）: `changes-tests`, `wine-staging`
- 原文の表題: `[PATCH] programs/winedevice: Load some common drivers and fix ldr order.`
- ヘッダー記載のコミット ID: `2e3dfb8b8a87cadeb95143b4b67387af283b04e6`
- ヘッダー記載の日付: `2017-06-08T23:50:03+02:00`
- Git blob: `908ad1e9fe7b3a2944f917606fe8fa320b9f1a3a`

**パッチの意図（表題の記述）:** `programs/winedevice: Load some common drivers and fix ldr order.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-staging-winedevice-default-drivers/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winedevice-default-drivers/definition#L2) （元ディレクトリの明示記述: `patches/wine-hotfixes/wine-staging/winedevice-Default_Drivers/`、Git blob `00796eb22762e3e827ff2af0732fd7c064d118b1`）。
    - 固定 Wine の [series.conf:103](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L103) に登録（有効行の順番 85、静的な設定）。
    - 同名の直下候補（名前と系列の根拠であり同等性の証明ではない）:
      - [`patches/ge-staging-winedevice-default-drivers/0004-programs-winedevice-Load-some-common-drivers-and-fix.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winedevice-default-drivers/0004-programs-winedevice-Load-some-common-drivers-and-fix.patch) （Git blob `ff04881a6286dd73cd660fb06459cc9b3809e230`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 7 件。
  - `dlls/ntoskrnl.exe/tests/driver.c`
  - `programs/winedevice/device.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
