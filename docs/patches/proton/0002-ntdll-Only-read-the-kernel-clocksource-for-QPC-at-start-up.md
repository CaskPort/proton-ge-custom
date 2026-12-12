<!-- generate_catalog.py: generated -->
# 0002-ntdll-Only-read-the-kernel-clocksource-for-QPC-at-start-up.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/0002-ntdll-Only-read-the-kernel-clocksource-for-QPC-at-start-up.patch`](../../../patches/proton/0002-ntdll-Only-read-the-kernel-clocksource-for-QPC-at-start-up.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/0002-ntdll-Only-read-the-kernel-clocksource-for-QPC-at-start-up.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] ntdll: Only read the kernel clocksource for QPC at start-up.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-10-26T12:00:00-06:00`
- Git blob: `eaf1a938e6b1d02a539392cc8b72e7bfd97d3eac`

**パッチの意図（表題の記述）:** `ntdll: Only read the kernel clocksource for QPC at start-up.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-proton-ntdll-Only-read-the-kernel-clocksource-for-QPC-at-start-up/0002-ntdll-Only-read-the-kernel-clocksource-for-QPC-at-start-up.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-ntdll-Only-read-the-kernel-clocksource-for-QPC-at-start-up/0002-ntdll-Only-read-the-kernel-clocksource-for-QPC-at-start-up.patch)（[series.conf:101](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L101) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 8 件。
  - `dlls/ntdll/time.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
