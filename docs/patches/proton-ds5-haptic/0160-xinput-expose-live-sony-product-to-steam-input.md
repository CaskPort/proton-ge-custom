<!-- generate_catalog.py: generated -->
# 0160-xinput-expose-live-sony-product-to-steam-input.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0160-xinput-expose-live-sony-product-to-steam-input.patch`](../../../patches/proton-ds5-haptic/0160-xinput-expose-live-sony-product-to-steam-input.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0160-xinput-expose-live-sony-product-to-steam-input.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `controller`, `dualsense`
- 原文の表題: `[PATCH] xinput: Expose live Sony product to Steam Input fallback`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-14T13:00:00-06:00`
- Git blob: `7e3f7bbf3a8a9f2979be64600ae3968a0c13bc19`

**パッチの意図（表題の記述）:** `xinput: Expose live Sony product to Steam Input fallback`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:715`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L715)。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/xinput1_3/main.c`
  - `dlls/xinput1_3/xinput1_3.spec`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
