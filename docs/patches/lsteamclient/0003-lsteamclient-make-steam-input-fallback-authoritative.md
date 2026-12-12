<!-- generate_catalog.py: generated -->
# 0003-lsteamclient-make-steam-input-fallback-authoritative.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/lsteamclient/0003-lsteamclient-make-steam-input-fallback-authoritative.patch`](../../../patches/lsteamclient/0003-lsteamclient-make-steam-input-fallback-authoritative.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/lsteamclient/0003-lsteamclient-make-steam-input-fallback-authoritative.patch))
- カテゴリ（所属）: `patches/lsteamclient`
- タグ（所属・変更パスから分類）: `steam-client`
- 原文の表題: 不明（構造化された Subject ヘッダーなし）
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `375f42723dabee96fd7eb69aaba240733caeb12d`

**パッチの意図:** ヘッダーからは特定できない。ファイル名や変更パスは手がかりだが、意図と同一視しない。

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:218`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L218)。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 13 件。
  - `lsteamclient/gen_wrapper.py`
  - `lsteamclient/steam_input_manual.c`
  - `lsteamclient/winISteamInput.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
