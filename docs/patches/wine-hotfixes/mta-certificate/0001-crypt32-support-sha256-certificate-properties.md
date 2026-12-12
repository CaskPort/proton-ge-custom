<!-- generate_catalog.py: generated -->
# 0001-crypt32-support-sha256-certificate-properties.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/mta-certificate/0001-crypt32-support-sha256-certificate-properties.patch`](../../../../patches/wine-hotfixes/mta-certificate/0001-crypt32-support-sha256-certificate-properties.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/mta-certificate/0001-crypt32-support-sha256-certificate-properties.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/mta-certificate`
- タグ（所属・変更パスから分類）: `certificates`, `changes-tests`
- 原文の表題: `[PATCH] crypt32: support SHA-256 certificate hash properties for MTA`
- ヘッダー記載のコミット ID: `8742a59496eed71e772a74e934498f11c33ed6ad`
- ヘッダー記載の日付: `2026-09-28T18:25:07+02:00`
- Git blob: `403e83bb84cf2d5a19ad12355f14299fcd0c19b6`

**パッチの意図（表題の記述）:** `crypt32: support SHA-256 certificate hash properties for MTA`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-pending-crypt32-support-sha256-certificate-properties/0001-crypt32-support-sha256-certificate-properties.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-crypt32-support-sha256-certificate-properties/0001-crypt32-support-sha256-certificate-properties.patch)（[series.conf:59](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L59) で指定）。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 6 件。
  - `dlls/crypt32/cert.c`
  - `dlls/crypt32/tests/cert.c`
  - `include/wincrypt.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
