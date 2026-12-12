<!-- generate_catalog.py: generated -->
# 0008-lsteamclient-probe-native-controllers-during-init.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/lsteamclient/0008-lsteamclient-probe-native-controllers-during-init.patch`](../../../patches/lsteamclient/0008-lsteamclient-probe-native-controllers-during-init.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/lsteamclient/0008-lsteamclient-probe-native-controllers-during-init.patch))
- カテゴリ（所属）: `patches/lsteamclient`
- タグ（所属・変更パスから分類）: `steam-client`
- 原文の表題: `[PATCH] lsteamclient: Probe native controllers during init`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-14T16:00:00-06:00`
- Git blob: `ad5e48be757848e6e21d6335c66204219c0f0f52`

**パッチの意図（表題の記述）:** `lsteamclient: Probe native controllers during init`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:218`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L218)。

## 差分の範囲

- 対象ファイル: 4 件。テキストの変更ブロック（hunk）: 12 件。
  - `lsteamclient/gen_wrapper.py`
  - `lsteamclient/steam_input_manual.c`
  - `lsteamclient/steamclient_private.h`
  - `lsteamclient/winISteamInput.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
