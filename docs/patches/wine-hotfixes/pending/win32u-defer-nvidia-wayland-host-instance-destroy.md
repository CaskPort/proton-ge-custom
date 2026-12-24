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

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-pending-win32u-defer-nvidia-wayland-host-instance-destroy/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-win32u-defer-nvidia-wayland-host-instance-destroy/definition#L2) （元ファイルの明示記述: `wine-hotfixes/pending/win32u-defer-nvidia-wayland-host-instance-destroy.patch`、Git blob `73a0fe384cac4f2ae4bbf258de3e683acf129593`）。
    - 固定 Wine の [series.conf:119](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L119) に登録（有効行の順番 96、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-pending-win32u-defer-nvidia-wayland-host-instance-destroy/0001-win32u-defer-nvidia-wayland-host-instance-destroy.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-win32u-defer-nvidia-wayland-host-instance-destroy/0001-win32u-defer-nvidia-wayland-host-instance-destroy.patch) （Git blob `6a98a185a23175b7c7cbae3c387d5fdd1be75fb6`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 6 件。
  - `dlls/win32u/vulkan.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
