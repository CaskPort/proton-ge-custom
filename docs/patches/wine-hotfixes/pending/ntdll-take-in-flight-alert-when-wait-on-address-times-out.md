<!-- generate_catalog.py: generated -->
# ntdll-take-in-flight-alert-when-wait-on-address-times-out.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/ntdll-take-in-flight-alert-when-wait-on-address-times-out.patch`](../../../../patches/wine-hotfixes/pending/ntdll-take-in-flight-alert-when-wait-on-address-times-out.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/ntdll-take-in-flight-alert-when-wait-on-address-times-out.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] ntdll: Take the in-flight alert when a RtlWaitOnAddress() wait times out after being dequeued.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-09-29T19:36:30-07:00`
- Git blob: `e3881c4774a73a31b596b344a7ab810b2a01f967`

**パッチの意図（表題の記述）:** `ntdll: Take the in-flight alert when a RtlWaitOnAddress() wait times out after being dequeued.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-pending-ntdll-take-in-flight-alert-when-wait-on-address-times-out/0001-ntdll-take-in-flight-alert-when-wait-on-address-times-out.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ntdll-take-in-flight-alert-when-wait-on-address-times-out/0001-ntdll-take-in-flight-alert-when-wait-on-address-times-out.patch)（[series.conf:113](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L113) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/ntdll/sync.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
