<!-- generate_catalog.py: generated -->
# 0001-vrclient-build-with-clang-and-libc++.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/vrclient/0001-vrclient-build-with-clang-and-libc++.patch`](../../../patches/vrclient/0001-vrclient-build-with-clang-and-libc%2B%2B.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/vrclient/0001-vrclient-build-with-clang-and-libc%2B%2B.patch))
- カテゴリ（所属）: `patches/vrclient`
- タグ（所属・変更パスから分類）: `vr`
- 原文の表題: `[PATCH] vrclient: build with clang and libc++.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `8cc8b1c66b3202bfc62ae2a246fce1c4392a13da`

**パッチの意図（表題の記述）:** `vrclient: build with clang and libc++.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:225`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L225)。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 2 件。
  - `vrclient_x64/json_converter.cpp`
  - `vrclient_x64/unix_private.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
