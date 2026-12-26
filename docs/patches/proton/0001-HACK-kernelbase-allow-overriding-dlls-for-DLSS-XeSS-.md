<!-- generate_catalog.py: generated -->
# 0001-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/0001-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-.patch`](../../../patches/proton/0001-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/0001-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] HACK: kernelbase: allow overriding dlls for DLSS, XeSS, FSR4 and FSR3`
- ヘッダー記載のコミット ID: `6fabdebc802b9c7376a1afa66273564029fddfa2`
- ヘッダー記載の日付: `2025-07-08T15:27:08+03:00`
- Git blob: `dabd6f8003ada6981c89befc762586b5e6dd865d`

**パッチの意図（表題の記述）:** `HACK: kernelbase: allow overriding dlls for DLSS, XeSS, FSR4 and FSR3`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-proton-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-/definition#L2)（元ファイルを明記、blob `0aa17d1aa9e037206eaa37c180392f30aa87c21b`、[series.conf:98](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L98) で指定）。
  - 系列内の移植先: [`patches/ge-proton-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-/0001-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-/0001-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-.patch)、blob `4b726ace2e38bc3e1700057fd6df05d0ea6c0edb`。
  - テキスト差分の比較は未確認。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/kernelbase/loader.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
