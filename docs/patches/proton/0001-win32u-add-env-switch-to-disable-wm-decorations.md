<!-- generate_catalog.py: generated -->
# 0001-win32u-add-env-switch-to-disable-wm-decorations.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/0001-win32u-add-env-switch-to-disable-wm-decorations.patch`](../../../patches/proton/0001-win32u-add-env-switch-to-disable-wm-decorations.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/0001-win32u-add-env-switch-to-disable-wm-decorations.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] win32u: add env switch to disable wm decorations`
- ヘッダー記載のコミット ID: `4e663890d4399b05c849f68c920de7a1127efc58`
- ヘッダー記載の日付: `2024-11-16T14:45:36+02:00`
- Git blob: `8dcb31affdb3f1c5623243dcb2c57912cc831123`

**パッチの意図（表題の記述）:** `win32u: add env switch to disable wm decorations`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-proton-win32u-add-env-switch-to-disable-wm-decorations/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-win32u-add-env-switch-to-disable-wm-decorations/definition#L2) （元ファイルの明示記述: `proton/0001-win32u-add-env-switch-to-disable-wm-decorations.patch`、Git blob `67aaf15d30c112463254913a49bbc8a8e912b524`）。
    - 固定 Wine の [series.conf:96](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L96) に登録（有効行の順番 78、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-proton-win32u-add-env-switch-to-disable-wm-decorations/0001-win32u-add-env-switch-to-disable-wm-decorations.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-win32u-add-env-switch-to-disable-wm-decorations/0001-win32u-add-env-switch-to-disable-wm-decorations.patch) （Git blob `f2fae4e12ecd4d0bb4c758a269fea63bcdaf7eaf`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `dlls/win32u/sysparams.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
