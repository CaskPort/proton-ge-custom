<!-- generate_catalog.py: generated -->
# 0003-dxgmms1.sys-Add-stub-driver.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winedevice-Default_Drivers/0003-dxgmms1.sys-Add-stub-driver.patch`](../../../../../patches/wine-hotfixes/wine-staging/winedevice-Default_Drivers/0003-dxgmms1.sys-Add-stub-driver.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winedevice-Default_Drivers/0003-dxgmms1.sys-Add-stub-driver.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winedevice-Default_Drivers`
- タグ（所属・変更パスから分類）: `wine-staging`
- 原文の表題: `[PATCH] dxgmms1.sys: Add stub driver.`
- ヘッダー記載のコミット ID: `b85ce5729ea8e3cbaeeb78553d9b6297d522667b`
- ヘッダー記載の日付: `2017-06-08T23:42:32+02:00`
- Git blob: `57e6a41dd457a809d951aeb328b5739de5ddd979`

**パッチの意図（表題の記述）:** `dxgmms1.sys: Add stub driver.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-staging-winedevice-default-drivers/0003-dxgmms1.sys-Add-stub-driver.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-winedevice-default-drivers/0003-dxgmms1.sys-Add-stub-driver.patch)（[series.conf:103](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L103) で指定）。

## 差分の範囲

- 対象ファイル: 4 件。テキストの変更ブロック（hunk）: 4 件。
  - `configure.ac`
  - `dlls/dxgmms1.sys/Makefile.in`
  - `dlls/dxgmms1.sys/dxgmms1.sys.spec`
  - `dlls/dxgmms1.sys/main.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
