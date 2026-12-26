<!-- generate_catalog.py: generated -->
# 0005-winex11-Use-the-user-configured-keyboard-layout-if-a.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0005-winex11-Use-the-user-configured-keyboard-layout-if-a.patch`](../../../../../patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0005-winex11-Use-the-user-configured-keyboard-layout-if-a.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0005-winex11-Use-the-user-configured-keyboard-layout-if-a.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes`
- タグ（所属・変更パスから分類）: `wine-staging`, `x11`
- 原文の表題: `[PATCH 5/9] winex11: Use the user configured keyboard layout if any.`
- ヘッダー記載のコミット ID: `3d60c7c3edce19371e14d00fceddbaaf46dab74b`
- ヘッダー記載の日付: `2023-01-06T08:09:11+01:00`
- Git blob: `89763b575f1881524166873f92ef98c1c64353b8`

**パッチの意図（表題の記述）:** `winex11: Use the user configured keyboard layout if any.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-staging-winex11-fixed-scancodes/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/definition#L2)（元ディレクトリを明記（個別ファイルの同等性を示さない）、blob `9eec61b0bb422856b05b2b46fa2c62271c43d77a`、[series.conf:109](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L109) で指定）。
  - 同名の候補: [`patches/ge-staging-winex11-fixed-scancodes/0005-winex11-Use-the-user-configured-keyboard-layout-if-a.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/0005-winex11-Use-the-user-configured-keyboard-layout-if-a.patch)、blob `f5aafcf7b8afd8f73c488ea7848bdeb4422ade7a`。
  - 順序付き変更パス・追加削除行の静的照合: 不一致（hunk 10→6、変更行 39→30）。
  - 機能同等性、適用、ビルド、実行結果は未検証。
- 補助経路で参照: [`patches/em10debug.sh:197`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L197)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 10 件。
  - `dlls/winex11.drv/keyboard.c`
  - `dlls/winex11.drv/x11drv.h`
  - `dlls/winex11.drv/x11drv_main.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
