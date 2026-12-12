<!-- generate_catalog.py: generated -->
# 0001-fshack-Implement-AMD-FSR-upscaler-for-fullscreen-hac.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/0001-fshack-Implement-AMD-FSR-upscaler-for-fullscreen-hac.patch`](../../../patches/proton/0001-fshack-Implement-AMD-FSR-upscaler-for-fullscreen-hac.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/0001-fshack-Implement-AMD-FSR-upscaler-for-fullscreen-hac.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] win32u: fshack: Implement AMD FSR upscaler for fullscreen hack`
- ヘッダー記載のコミット ID: `92fbaabc91a040584dde1c809f1bd980b8147250`
- ヘッダー記載の日付: `2025-05-05T22:56:51+03:00`
- Git blob: `9715f8e7b78462e7418810da985b735feec75b25`

**パッチの意図（表題の記述）:** `win32u: fshack: Implement AMD FSR upscaler for fullscreen hack`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

## 差分の範囲

- 対象ファイル: 4 件。テキストの変更ブロック（hunk）: 32 件。
  - `dlls/win32u/fsr_spv.h`
  - `dlls/win32u/sysparams.c`
  - `dlls/win32u/vulkan.c`
  - `dlls/win32u/win32u_private.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
