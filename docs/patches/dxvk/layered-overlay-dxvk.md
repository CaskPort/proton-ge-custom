<!-- generate_catalog.py: generated -->
# layered-overlay-dxvk.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/dxvk/layered-overlay-dxvk.patch`](../../../patches/dxvk/layered-overlay-dxvk.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/dxvk/layered-overlay-dxvk.patch))
- カテゴリ（所属）: `patches/dxvk`
- タグ（所属・変更パスから分類）: `graphics`, `vulkan`
- 原文の表題: `[PATCH] dxvk: non-opaque compositeAlpha for layered overlay windows`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `b1b8595e70ccde54573763a8ba7b07e9298c51ee`

**パッチの意図（表題の記述）:** `dxvk: non-opaque compositeAlpha for layered overlay windows`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:131`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L131)。
- 注記: ヘッダーの記述では透過は WINE_LAYERED_OVERLAY_ALPHA で有効化するオプトイン。この台帳では描画、X11/Wayland 差、入力透過を検証していない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `src/dxvk/dxvk_presenter.cpp`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
