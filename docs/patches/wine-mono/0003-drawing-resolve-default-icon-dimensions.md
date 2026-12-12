<!-- generate_catalog.py: generated -->
# 0003-drawing-resolve-default-icon-dimensions.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/wine-mono/0003-drawing-resolve-default-icon-dimensions.patch`](../../../patches/wine-mono/0003-drawing-resolve-default-icon-dimensions.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-mono/0003-drawing-resolve-default-icon-dimensions.patch))
- カテゴリ（所属）: `patches/wine-mono`
- タグ（所属・変更パスから分類）: `wine-mono`
- 原文の表題: `[PATCH] System.Drawing: resolve unspecified icon dimensions before selecting a frame.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `cc0264de7f4147fc29c38c413d12827d6047105a`

**パッチの意図（表題の記述）:** `System.Drawing: resolve unspecified icon dimensions before selecting a frame.`

## 適用経路

**Wine-Mono 準備で指定**（設定の静的確認）。
- Proton 側の指定: [`patches/wine-mono/prepare.sh:36`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-mono/prepare.sh#L36)。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 4 件。
  - `mcs/class/System.Drawing/System.Drawing/Icon.cs`
  - `mcs/class/System.Drawing/Test/System.Drawing/TestIcon.cs`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
