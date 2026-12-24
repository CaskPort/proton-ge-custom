<!-- generate_catalog.py: generated -->
# 0001-winex11-Fix-handling-of-window-attributes-for-WS_EX_.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winex11-Window_Style/0001-winex11-Fix-handling-of-window-attributes-for-WS_EX_.patch`](../../../../../patches/wine-hotfixes/wine-staging/winex11-Window_Style/0001-winex11-Fix-handling-of-window-attributes-for-WS_EX_.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winex11-Window_Style/0001-winex11-Fix-handling-of-window-attributes-for-WS_EX_.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winex11-Window_Style`
- タグ（所属・変更パスから分類）: `wine-staging`, `x11`
- 原文の表題: `[PATCH] winex11: Fix handling of window attributes for WS_EX_LAYERED | WS_EX_COMPOSITED.`
- ヘッダー記載のコミット ID: `aa950dc54c214e96f4970a1a55a96f18c291ade7`
- ヘッダー記載の日付: `2015-01-24T05:12:49+01:00`
- Git blob: `2aa2019054f06e89e7609ddddd0095b83d56926f`

**パッチの意図（表題の記述）:** `winex11: Fix handling of window attributes for WS_EX_LAYERED | WS_EX_COMPOSITED.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-staging-winex11-window-style/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-window-style/definition#L2) （元ディレクトリの明示記述: `patches/wine-hotfixes/wine-staging/winex11-Window_Style/`、Git blob `68f2cfe63fad06097da263eb98dffd105a70cb80`）。
    - 固定 Wine の [series.conf:107](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L107) に登録（有効行の順番 89、静的な設定）。
    - 同名の直下候補（名前と系列の根拠であり同等性の証明ではない）:
      - [`patches/ge-staging-winex11-window-style/0001-winex11-Fix-handling-of-window-attributes-for-WS_EX_.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winex11-window-style/0001-winex11-Fix-handling-of-window-attributes-for-WS_EX_.patch) （Git blob `618fc0dad8c237129e1d9942c72d80d29017dd10`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/winex11.drv/window.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
