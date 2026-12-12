<!-- generate_catalog.py: generated -->
# 0009-winebth.sys-Define-WIN32_NO_STATUS-after-including-n.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/bluetooth-le/0009-winebth.sys-Define-WIN32_NO_STATUS-after-including-n.patch`](../../../../patches/wine-hotfixes/bluetooth-le/0009-winebth.sys-Define-WIN32_NO_STATUS-after-including-n.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/bluetooth-le/0009-winebth.sys-Define-WIN32_NO_STATUS-after-including-n.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/bluetooth-le`
- タグ（所属・変更パスから分類）: `bluetooth-le`
- 原文の表題: `[PATCH] winebth.sys: Define WIN32_NO_STATUS after including ntstatus.h.`
- ヘッダー記載のコミット ID: `dae762865d2b344345a4ede435b5befcf6fdaad7`
- ヘッダー記載の日付: `2026-10-02T06:42:11+02:00`
- Git blob: `cf8a040dd03cb36679cc50b1e179021f6e03129e`

**パッチの意図（表題の記述）:** `winebth.sys: Define WIN32_NO_STATUS after including ntstatus.h.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:792`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L792)。
- Wine ピンに同一 blob: [`patches/ge-bluetooth-le-0009-winebth.sys-Define-WIN32_NO_STATUS-after-including-n/0009-winebth.sys-Define-WIN32_NO_STATUS-after-including-n.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-bluetooth-le-0009-winebth.sys-Define-WIN32_NO_STATUS-after-including-n/0009-winebth.sys-Define-WIN32_NO_STATUS-after-including-n.patch)（所属ディレクトリは series.conf の有効行に登録なし）。
- ドライバーは既定で無効。前処理の指定と起動時の有効化は別。[`patches/protonprep-valve-staging.sh:788`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L788)。

## 差分の範囲

- 対象ファイル: 5 件。テキストの変更ブロック（hunk）: 5 件。
  - `dlls/winebth.sys/dbus.c`
  - `dlls/winebth.sys/unixlib.c`
  - `dlls/winebth.sys/unixlib_priv.h`
  - `dlls/winebth.sys/winebluetooth.c`
  - `dlls/winebth.sys/winebth.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
