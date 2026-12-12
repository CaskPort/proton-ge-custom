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
- 補助経路で参照: [`patches/em10debug.sh:197`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L197)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 10 件。
  - `dlls/winex11.drv/keyboard.c`
  - `dlls/winex11.drv/x11drv.h`
  - `dlls/winex11.drv/x11drv_main.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
