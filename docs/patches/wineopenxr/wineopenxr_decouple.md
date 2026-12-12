<!-- generate_catalog.py: generated -->
# wineopenxr_decouple.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/wineopenxr/wineopenxr_decouple.patch`](../../../patches/wineopenxr/wineopenxr_decouple.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wineopenxr/wineopenxr_decouple.patch))
- カテゴリ（所属）: `patches/wineopenxr`
- タグ（所属・変更パスから分類）: `xr`
- 原文の表題: `[PATCH] wineopenxr: Preserve external-runtime initialization and Vulkan callbacks.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `8a0c74c083254c5693fed037e50d0b37084e55d6`

**パッチの意図（表題の記述）:** `wineopenxr: Preserve external-runtime initialization and Vulkan callbacks.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:185`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L185)。

## 差分の範囲

- 対象ファイル: 5 件。テキストの変更ブロック（hunk）: 26 件。
  - `Makefile.in`
  - `openxr.c`
  - `openxr_loader.c`
  - `openxr_loader.h`
  - `wineopenxr.spec`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
