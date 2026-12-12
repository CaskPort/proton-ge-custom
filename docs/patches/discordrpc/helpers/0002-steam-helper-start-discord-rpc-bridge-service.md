<!-- generate_catalog.py: generated -->
# 0002-steam-helper-start-discord-rpc-bridge-service.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/discordrpc/helpers/0002-steam-helper-start-discord-rpc-bridge-service.patch`](../../../../patches/discordrpc/helpers/0002-steam-helper-start-discord-rpc-bridge-service.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/discordrpc/helpers/0002-steam-helper-start-discord-rpc-bridge-service.patch))
- カテゴリ（所属）: `patches/discordrpc/helpers`
- タグ（所属・変更パスから分類）: `discord-rpc`
- 原文の表題: `[PATCH] discord-rpc-bridge: steam_helper: add bridge service`
- ヘッダー記載のコミット ID: `5fa6ff4be1b33e9d076b432dce225bcdad7eb4ac`
- ヘッダー記載の日付: `2026-05-21T20:34:40+03:00`
- Git blob: `4282bea0a465ce860a226fa1908a88128cd7746e`

**パッチの意図（表題の記述）:** `discord-rpc-bridge: steam_helper: add bridge service`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:201`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L201)。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `steam_helper/steam.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
