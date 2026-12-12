<!-- generate_catalog.py: generated -->
# 0001-lsteamclient-add-xinput-backed-steam-input-fallback.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/lsteamclient/0001-lsteamclient-add-xinput-backed-steam-input-fallback.patch`](../../../patches/lsteamclient/0001-lsteamclient-add-xinput-backed-steam-input-fallback.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/lsteamclient/0001-lsteamclient-add-xinput-backed-steam-input-fallback.patch))
- カテゴリ（所属）: `patches/lsteamclient`
- タグ（所属・変更パスから分類）: `steam-client`
- 原文の表題: 不明（構造化された Subject ヘッダーなし）
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `5611ba0e9005116ca72454a5cc912e85adca9af8`

**パッチの意図:** ヘッダーからは特定できない。ファイル名や変更パスは手がかりだが、意図と同一視しない。

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:218`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L218)。

## 差分の範囲

- 対象ファイル: 5 件。テキストの変更ブロック（hunk）: 15 件。
  - `lsteamclient/Makefile.in`
  - `lsteamclient/gen_wrapper.py`
  - `lsteamclient/steam_input_manual.c`
  - `lsteamclient/steamclient_private.h`
  - `lsteamclient/winISteamInput.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
