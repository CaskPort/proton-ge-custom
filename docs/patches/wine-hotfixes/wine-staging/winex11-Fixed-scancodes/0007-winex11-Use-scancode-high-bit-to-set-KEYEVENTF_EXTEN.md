<!-- generate_catalog.py: generated -->
# 0007-winex11-Use-scancode-high-bit-to-set-KEYEVENTF_EXTEN.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0007-winex11-Use-scancode-high-bit-to-set-KEYEVENTF_EXTEN.patch`](../../../../../patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0007-winex11-Use-scancode-high-bit-to-set-KEYEVENTF_EXTEN.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0007-winex11-Use-scancode-high-bit-to-set-KEYEVENTF_EXTEN.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes`
- タグ（所属・変更パスから分類）: `wine-staging`, `x11`
- 原文の表題: `[PATCH 7/9] winex11: Use scancode high bit to set KEYEVENTF_EXTENDEDKEY flag.`
- ヘッダー記載のコミット ID: `0de605395fef2c90c5d7deca8c95940c08d9c8ef`
- ヘッダー記載の日付: `2022-11-30T18:46:00+01:00`
- Git blob: `ebe4e5622bfab2956532ee201683c0724678ab9f`

**パッチの意図（表題の記述）:** `winex11: Use scancode high bit to set KEYEVENTF_EXTENDEDKEY flag.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-staging-winex11-fixed-scancodes/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/definition#L2)（元ディレクトリを明記（個別ファイルの同等性を示さない）、blob `9eec61b0bb422856b05b2b46fa2c62271c43d77a`、[series.conf:109](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L109) で指定）。
  - 同名の候補: [`patches/ge-staging-winex11-fixed-scancodes/0007-winex11-Use-scancode-high-bit-to-set-KEYEVENTF_EXTEN.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/0007-winex11-Use-scancode-high-bit-to-set-KEYEVENTF_EXTEN.patch)、blob `a09072a58f2f65fb55a34e9025061af7a86de1f6`。
  - 順序付き変更パス・追加削除行の静的照合: 不一致（hunk 3→1、変更行 12→1）。
  - 機能同等性、適用、ビルド、実行結果は未検証。
- 補助経路で参照: [`patches/em10debug.sh:197`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L197)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/winex11.drv/keyboard.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
