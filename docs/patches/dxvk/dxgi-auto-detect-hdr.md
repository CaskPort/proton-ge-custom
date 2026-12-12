<!-- generate_catalog.py: generated -->
# dxgi-auto-detect-hdr.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/dxvk/dxgi-auto-detect-hdr.patch`](../../../patches/dxvk/dxgi-auto-detect-hdr.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/dxvk/dxgi-auto-detect-hdr.patch))
- カテゴリ（所属）: `patches/dxvk`
- タグ（所属・変更パスから分類）: `graphics`, `vulkan`
- 原文の表題: `[PATCH] dxgi: Detect output HDR state by default on Win32.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `509bd84241b438244f48aa5eb76dca60ace255f9`

**パッチの意図（表題の記述）:** `dxgi: Detect output HDR state by default on Win32.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:146`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L146)。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 2 件。
  - `src/dxgi/dxgi_options.cpp`
  - `dxvk.conf`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
