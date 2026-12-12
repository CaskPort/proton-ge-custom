<!-- generate_catalog.py: generated -->
# 0004-lsteamclient-detect-fallback-layout-on-hotplug.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/lsteamclient/0004-lsteamclient-detect-fallback-layout-on-hotplug.patch`](../../../patches/lsteamclient/0004-lsteamclient-detect-fallback-layout-on-hotplug.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/lsteamclient/0004-lsteamclient-detect-fallback-layout-on-hotplug.patch))
- カテゴリ（所属）: `patches/lsteamclient`
- タグ（所属・変更パスから分類）: `steam-client`
- 原文の表題: `[PATCH] lsteamclient: Detect fallback controller layout on hotplug`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-14T12:00:00-06:00`
- Git blob: `981696744238babf9253f0f2dfb14f7376d3e390`

**パッチの意図（表題の記述）:** `lsteamclient: Detect fallback controller layout on hotplug`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:218`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L218)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 6 件。
  - `lsteamclient/steam_input_manual.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
