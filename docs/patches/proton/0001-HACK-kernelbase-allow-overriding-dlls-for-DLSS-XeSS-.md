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

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-proton-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-/definition#L2) （元ファイルの明示記述: `proton/0001-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-.patch`、Git blob `0aa17d1aa9e037206eaa37c180392f30aa87c21b`）。
    - 固定 Wine の [series.conf:98](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L98) に登録（有効行の順番 80、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-proton-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-/0001-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-/0001-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-.patch) （Git blob `4b726ace2e38bc3e1700057fd6df05d0ea6c0edb`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/kernelbase/loader.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
