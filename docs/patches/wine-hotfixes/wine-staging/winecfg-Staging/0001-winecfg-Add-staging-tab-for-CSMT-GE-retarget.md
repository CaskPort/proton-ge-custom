<!-- generate_catalog.py: generated -->
# 0001-winecfg-Add-staging-tab-for-CSMT-GE-retarget.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winecfg-Staging/0001-winecfg-Add-staging-tab-for-CSMT-GE-retarget.patch`](../../../../../patches/wine-hotfixes/wine-staging/winecfg-Staging/0001-winecfg-Add-staging-tab-for-CSMT-GE-retarget.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winecfg-Staging/0001-winecfg-Add-staging-tab-for-CSMT-GE-retarget.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winecfg-Staging`
- タグ（所属・変更パスから分類）: `wine-staging`
- 原文の表題: `[PATCH] winecfg: Add staging tab for CSMT.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2014-12-14T20:42:45+01:00`
- Git blob: `adfd591653682041cfc4b266ff1aae1c234d5ac5`

**パッチの意図（表題の記述）:** `winecfg: Add staging tab for CSMT.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:522`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L522)。
- 注記: 前処理の説明では Wine 側の既存 Input タブと衝突しない並びに変更し、この版に Staging 0002–0005 を重ねる（前処理 516–526 行）。

## 差分の範囲

- 対象ファイル: 6 件。テキストの変更ブロック（hunk）: 10 件。
  - `programs/winecfg/Makefile.in`
  - `programs/winecfg/main.c`
  - `programs/winecfg/resource.h`
  - `programs/winecfg/staging.c`
  - `programs/winecfg/winecfg.h`
  - `programs/winecfg/winecfg.rc`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
