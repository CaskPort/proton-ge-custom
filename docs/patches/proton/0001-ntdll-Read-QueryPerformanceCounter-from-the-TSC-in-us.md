<!-- generate_catalog.py: generated -->
# 0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.patch`](../../../patches/proton/0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] ntdll: Read QueryPerformanceCounter from the TSC in user mode.`
- ヘッダー記載のコミット ID: `6416d5f57dcfbf333051483c2b1939c93b12382f`
- ヘッダー記載の日付: `2026-09-11T00:13:32+02:00`
- Git blob: `8db6a3545e375aa64e98e598c60dffa442832184`

**パッチの意図（表題の記述）:** `ntdll: Read QueryPerformanceCounter from the TSC in user mode.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/ntdll/time.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
