<!-- generate_catalog.py: generated -->
# 0004-win32u-initialize-vulkan-for-wayland-overlay-layer.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/em-fixups/0004-win32u-initialize-vulkan-for-wayland-overlay-layer.patch`](../../../../patches/wine-hotfixes/em-fixups/0004-win32u-initialize-vulkan-for-wayland-overlay-layer.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups/0004-win32u-initialize-vulkan-for-wayland-overlay-layer.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/em-fixups`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] win32u: bootstrap the selected overlay layer for launchers`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `9c9910195e8c31619104cda318232956a3bb322b`

**パッチの意図（表題の記述）:** `win32u: bootstrap the selected overlay layer for launchers`

## 適用経路

**Proton 側で明示除外**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:277`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L277)。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補助経路で参照: [`patches/em10debug.sh:90`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L90)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 4 件。テキストの変更ブロック（hunk）: 6 件。
  - `dlls/win32u/d3dkmt.c`
  - `dlls/win32u/driver.c`
  - `dlls/win32u/ntuser_private.h`
  - `dlls/win32u/vulkan.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
