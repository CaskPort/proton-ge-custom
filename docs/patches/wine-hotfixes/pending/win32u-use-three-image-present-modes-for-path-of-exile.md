<!-- generate_catalog.py: generated -->
# win32u-use-three-image-present-modes-for-path-of-exile.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/win32u-use-three-image-present-modes-for-path-of-exile.patch`](../../../../patches/wine-hotfixes/pending/win32u-use-three-image-present-modes-for-path-of-exile.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/win32u-use-three-image-present-modes-for-path-of-exile.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] win32u: Use three-image present modes for Path of Exile on Wayland.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-09-15T13:45:00-06:00`
- Git blob: `db14d0d9fb2bf7f221883ad9dc45f0f666daae6b`

**パッチの意図（表題の記述）:** `win32u: Use three-image present modes for Path of Exile on Wayland.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-pending-win32u-use-three-image-present-modes-for-path-of-exile/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-win32u-use-three-image-present-modes-for-path-of-exile/definition#L2)（元ファイルを明記、blob `f3a6e130315cc103f7ae4efb09244ddc6a863607`、[series.conf:75](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L75) で指定）。
  - 系列内の移植先: [`patches/ge-pending-win32u-use-three-image-present-modes-for-path-of-exile/0001-win32u-use-three-image-present-modes-for-path-of-exile.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-win32u-use-three-image-present-modes-for-path-of-exile/0001-win32u-use-three-image-present-modes-for-path-of-exile.patch)、blob `4dbb81b23952a5b37c82f52f878e34a407e27183`。
  - 順序付き変更パス・追加削除行の静的照合: 一致（hunk 12→12、変更行 61→61）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 12 件。
  - `dlls/win32u/vulkan.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
