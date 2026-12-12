<!-- generate_catalog.py: generated -->
# 0006-lsteamclient-limit-native-probe-to-fallback-games.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/lsteamclient/0006-lsteamclient-limit-native-probe-to-fallback-games.patch`](../../../patches/lsteamclient/0006-lsteamclient-limit-native-probe-to-fallback-games.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/lsteamclient/0006-lsteamclient-limit-native-probe-to-fallback-games.patch))
- カテゴリ（所属）: `patches/lsteamclient`
- タグ（所属・変更パスから分類）: `steam-client`
- 原文の表題: `[PATCH] lsteamclient: Limit native probe to fallback games`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-14T14:15:00-06:00`
- Git blob: `142a9189036468966b6e475be21c3c1ff0103a9a`

**パッチの意図（表題の記述）:** `lsteamclient: Limit native probe to fallback games`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:218`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L218)。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 5 件。
  - `lsteamclient/gen_wrapper.py`
  - `lsteamclient/steam_input_manual.c`
  - `lsteamclient/winISteamInput.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
