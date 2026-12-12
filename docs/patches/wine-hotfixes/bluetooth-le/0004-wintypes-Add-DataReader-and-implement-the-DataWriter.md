<!-- generate_catalog.py: generated -->
# 0004-wintypes-Add-DataReader-and-implement-the-DataWriter.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/bluetooth-le/0004-wintypes-Add-DataReader-and-implement-the-DataWriter.patch`](../../../../patches/wine-hotfixes/bluetooth-le/0004-wintypes-Add-DataReader-and-implement-the-DataWriter.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/bluetooth-le/0004-wintypes-Add-DataReader-and-implement-the-DataWriter.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/bluetooth-le`
- タグ（所属・変更パスから分類）: `bluetooth-le`
- 原文の表題: `[PATCH 4/8] wintypes: Add DataReader and implement the DataWriter write methods.`
- ヘッダー記載のコミット ID: `344c3542cf64ba6a4ea176cd3c2a398f6cd49fd0`
- ヘッダー記載の日付: `2026-09-29T11:42:35+02:00`
- Git blob: `ad8854bb6505003e7f016707fc6bccbf693f9427`

**パッチの意図（表題の記述）:** `wintypes: Add DataReader and implement the DataWriter write methods.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:792`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L792)。
- Wine ピンに同一 blob: [`patches/ge-bluetooth-le-0004-wintypes-Add-DataReader-and-implement-the-DataWriter/0004-wintypes-Add-DataReader-and-implement-the-DataWriter.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-bluetooth-le-0004-wintypes-Add-DataReader-and-implement-the-DataWriter/0004-wintypes-Add-DataReader-and-implement-the-DataWriter.patch)（所属ディレクトリは series.conf の有効行に登録なし）。
- ドライバーは既定で無効。前処理の指定と起動時の有効化は別。[`patches/protonprep-valve-staging.sh:788`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L788)。

## 差分の範囲

- 対象ファイル: 5 件。テキストの変更ブロック（hunk）: 11 件。
  - `dlls/wintypes/classes.idl`
  - `dlls/wintypes/main.c`
  - `dlls/wintypes/private.h`
  - `dlls/wintypes/storage.c`
  - `include/windows.storage.streams.idl`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
