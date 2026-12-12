<!-- generate_catalog.py: generated -->
# urlmon-pump-thread-user-messages-during-synchronous-bind.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/urlmon-pump-thread-user-messages-during-synchronous-bind.patch`](../../../../patches/wine-hotfixes/pending/urlmon-pump-thread-user-messages-during-synchronous-bind.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/urlmon-pump-thread-user-messages-during-synchronous-bind.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] urlmon: Pump thread user messages during synchronous binds.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-31T12:00:00-06:00`
- Git blob: `b82a4930b108c86e113a94b30ddecb575a91f086`

**パッチの意図（表題の記述）:** `urlmon: Pump thread user messages during synchronous binds.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-pending-urlmon-pump-thread-user-messages-during-synchronous-bind/0001-urlmon-pump-thread-user-messages-during-synchronous-bind.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-urlmon-pump-thread-user-messages-during-synchronous-bind/0001-urlmon-pump-thread-user-messages-during-synchronous-bind.patch)（[series.conf:54](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L54) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `dlls/urlmon/binding.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
