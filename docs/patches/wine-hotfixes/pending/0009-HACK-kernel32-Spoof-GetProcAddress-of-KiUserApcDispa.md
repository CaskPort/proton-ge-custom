<!-- generate_catalog.py: generated -->
# 0009-HACK-kernel32-Spoof-GetProcAddress-of-KiUserApcDispa.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/0009-HACK-kernel32-Spoof-GetProcAddress-of-KiUserApcDispa.patch`](../../../../patches/wine-hotfixes/pending/0009-HACK-kernel32-Spoof-GetProcAddress-of-KiUserApcDispa.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/0009-HACK-kernel32-Spoof-GetProcAddress-of-KiUserApcDispa.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH 1/3] HACK: kernel32: Spoof GetProcAddress of KiUserApcDispatcher and KiUserCallbackDispatcher.`
- ヘッダー記載のコミット ID: `c4dec62a090dacb23b7ae5ede5bdf1fc93b75fc8`
- ヘッダー記載の日付: `2026-01-20T16:33:26+01:00`
- Git blob: `748713584688a3bdff47ca97af8d4ff73607e85f`

**パッチの意図（表題の記述）:** `HACK: kernel32: Spoof GetProcAddress of KiUserApcDispatcher and KiUserCallbackDispatcher.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-pending-HACK-kernel32-Spoof-GetProcAddress-of-KiUserApcDispa/0009-HACK-kernel32-Spoof-GetProcAddress-of-KiUserApcDispa.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-HACK-kernel32-Spoof-GetProcAddress-of-KiUserApcDispa/0009-HACK-kernel32-Spoof-GetProcAddress-of-KiUserApcDispa.patch)（[series.conf:86](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L86) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/kernel32/module.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
