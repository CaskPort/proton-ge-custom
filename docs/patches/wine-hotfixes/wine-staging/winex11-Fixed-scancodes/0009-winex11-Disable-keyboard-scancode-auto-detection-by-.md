<!-- generate_catalog.py: generated -->
# 0009-winex11-Disable-keyboard-scancode-auto-detection-by-.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0009-winex11-Disable-keyboard-scancode-auto-detection-by-.patch`](../../../../../patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0009-winex11-Disable-keyboard-scancode-auto-detection-by-.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/0009-winex11-Disable-keyboard-scancode-auto-detection-by-.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes`
- タグ（所属・変更パスから分類）: `wine-staging`, `x11`
- 原文の表題: `[PATCH 9/9] winex11: Disable keyboard scancode auto-detection by default.`
- ヘッダー記載のコミット ID: `9a77e0626f5f47fb97faa235cf1f0f74fc0e28c0`
- ヘッダー記載の日付: `2023-01-06T11:31:36+01:00`
- Git blob: `d1e3419b84e145739e984a12433952dc2c97ae13`

**パッチの意図（表題の記述）:** `winex11: Disable keyboard scancode auto-detection by default.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-staging-winex11-fixed-scancodes/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/definition#L2) （元ディレクトリの明示記述: `patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes/`、Git blob `9eec61b0bb422856b05b2b46fa2c62271c43d77a`）。
    - 固定 Wine の [series.conf:109](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L109) に登録（有効行の順番 90、静的な設定）。
    - 同名の直下候補（名前と系列の根拠であり同等性の証明ではない）:
      - [`patches/ge-staging-winex11-fixed-scancodes/0009-winex11-Disable-keyboard-scancode-auto-detection-by-.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-fixed-scancodes/0009-winex11-Disable-keyboard-scancode-auto-detection-by-.patch) （Git blob `9ca06493bb5962f4e62d1dc11f70632325903124`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。
- 補助経路で参照: [`patches/em10debug.sh:197`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L197)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/winex11.drv/x11drv_main.c`
  - `programs/winecfg/input.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
