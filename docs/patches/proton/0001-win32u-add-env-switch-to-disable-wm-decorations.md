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

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-proton-win32u-add-env-switch-to-disable-wm-decorations/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-win32u-add-env-switch-to-disable-wm-decorations/definition#L2)（元ファイルを明記、blob `67aaf15d30c112463254913a49bbc8a8e912b524`、[series.conf:96](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L96) で指定）。
  - 系列内の移植先: [`patches/ge-proton-win32u-add-env-switch-to-disable-wm-decorations/0001-win32u-add-env-switch-to-disable-wm-decorations.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-win32u-add-env-switch-to-disable-wm-decorations/0001-win32u-add-env-switch-to-disable-wm-decorations.patch)、blob `f2fae4e12ecd4d0bb4c758a269fea63bcdaf7eaf`。
  - 順序付き変更パス・追加削除行の静的照合: 一致（hunk 1→1、変更行 7→7）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `dlls/win32u/sysparams.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
