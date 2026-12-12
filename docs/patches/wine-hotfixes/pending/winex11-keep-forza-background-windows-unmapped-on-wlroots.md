<!-- generate_catalog.py: generated -->
# winex11-keep-forza-background-windows-unmapped-on-wlroots.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/winex11-keep-forza-background-windows-unmapped-on-wlroots.patch`](../../../../patches/wine-hotfixes/pending/winex11-keep-forza-background-windows-unmapped-on-wlroots.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/winex11-keep-forza-background-windows-unmapped-on-wlroots.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `x11`
- 原文の表題: `[PATCH] winex11: Keep Forza backing windows unmapped on wlroots.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-09-15T02:00:00-06:00`
- Git blob: `d884e72f33ac9c06fa7f927e500238ab63e5332d`

**パッチの意図（表題の記述）:** `winex11: Keep Forza backing windows unmapped on wlroots.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:628`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L628)。
- Wine ピンに同一 blob: [`patches/ge-pending-winex11-keep-forza-background-windows-unmapped-on-wlroots/0001-winex11-keep-forza-background-windows-unmapped-on-wlroots.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-winex11-keep-forza-background-windows-unmapped-on-wlroots/0001-winex11-keep-forza-background-windows-unmapped-on-wlroots.patch)（所属ディレクトリは series.conf の有効行に登録なし）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/winex11.drv/window.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
