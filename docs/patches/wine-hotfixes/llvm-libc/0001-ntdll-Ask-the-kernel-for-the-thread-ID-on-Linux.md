<!-- generate_catalog.py: generated -->
# 0001-ntdll-Ask-the-kernel-for-the-thread-ID-on-Linux.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/llvm-libc/0001-ntdll-Ask-the-kernel-for-the-thread-ID-on-Linux.patch`](../../../../patches/wine-hotfixes/llvm-libc/0001-ntdll-Ask-the-kernel-for-the-thread-ID-on-Linux.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/llvm-libc/0001-ntdll-Ask-the-kernel-for-the-thread-ID-on-Linux.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/llvm-libc`
- タグ（所属・変更パスから分類）: `llvm-libc`
- 原文の表題: `[PATCH 1/2] ntdll: Ask the kernel for the thread ID on Linux.`
- ヘッダー記載のコミット ID: `22194b4d69615dd93fd527c98d12ea446181dd6c`
- ヘッダー記載の日付: `2026-10-14T14:45:14+01:00`
- Git blob: `2e7877c42e96dc5ac8586d058f72d0662958bd49`

**パッチの意図（表題の記述）:** `ntdll: Ask the kernel for the thread ID on Linux.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-llvm-libc-0001-ntdll-Ask-the-kernel-for-the-thread-ID-on-Linux/0001-ntdll-Ask-the-kernel-for-the-thread-ID-on-Linux.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-llvm-libc-0001-ntdll-Ask-the-kernel-for-the-thread-ID-on-Linux/0001-ntdll-Ask-the-kernel-for-the-thread-ID-on-Linux.patch)（[series.conf:83](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L83) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `dlls/ntdll/unix/server.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
