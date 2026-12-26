<!-- generate_catalog.py: generated -->
# win32u-defer-nvidia-wayland-host-instance-destroy.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/win32u-defer-nvidia-wayland-host-instance-destroy.patch`](../../../../patches/wine-hotfixes/pending/win32u-defer-nvidia-wayland-host-instance-destroy.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/win32u-defer-nvidia-wayland-host-instance-destroy.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] win32u: Defer destroying NVIDIA Wayland host instances while another one is alive.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `5a4a8adf21629cd910430e8c1096e2bc88f72ae8`

**パッチの意図（表題の記述）:** `win32u: Defer destroying NVIDIA Wayland host instances while another one is alive.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-pending-win32u-defer-nvidia-wayland-host-instance-destroy/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-win32u-defer-nvidia-wayland-host-instance-destroy/definition#L2)（元ファイルを明記、blob `73a0fe384cac4f2ae4bbf258de3e683acf129593`、[series.conf:119](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L119) で指定）。
  - 系列内の移植先: [`patches/ge-pending-win32u-defer-nvidia-wayland-host-instance-destroy/0001-win32u-defer-nvidia-wayland-host-instance-destroy.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-win32u-defer-nvidia-wayland-host-instance-destroy/0001-win32u-defer-nvidia-wayland-host-instance-destroy.patch)、blob `6a98a185a23175b7c7cbae3c387d5fdd1be75fb6`。
  - 順序付き変更パス・追加削除行の静的照合: 不一致（hunk 6→6、変更行 121→122）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 6 件。
  - `dlls/win32u/vulkan.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
