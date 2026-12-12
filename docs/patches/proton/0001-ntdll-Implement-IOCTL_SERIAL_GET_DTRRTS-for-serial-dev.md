<!-- generate_catalog.py: generated -->
# 0001-ntdll-Implement-IOCTL_SERIAL_GET_DTRRTS-for-serial-dev.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/0001-ntdll-Implement-IOCTL_SERIAL_GET_DTRRTS-for-serial-dev.patch`](../../../patches/proton/0001-ntdll-Implement-IOCTL_SERIAL_GET_DTRRTS-for-serial-dev.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/0001-ntdll-Implement-IOCTL_SERIAL_GET_DTRRTS-for-serial-dev.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] ntdll: Implement IOCTL_SERIAL_GET_DTRRTS for serial devices.`
- ヘッダー記載のコミット ID: `9a8d13eeb6ef463b99397304016d48561d194445`
- ヘッダー記載の日付: `2026-09-11T07:54:21+02:00`
- Git blob: `19eca99df36dc43a921ff9715169b24632f20f70`

**パッチの意図（表題の記述）:** `ntdll: Implement IOCTL_SERIAL_GET_DTRRTS for serial devices.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-proton-ntdll-Implement-IOCTL_SERIAL_GET_DTRRTS-for-serial-dev/0001-ntdll-Implement-IOCTL_SERIAL_GET_DTRRTS-for-serial-dev.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-ntdll-Implement-IOCTL_SERIAL_GET_DTRRTS-for-serial-dev/0001-ntdll-Implement-IOCTL_SERIAL_GET_DTRRTS-for-serial-dev.patch)（[series.conf:102](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L102) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `dlls/ntdll/unix/serial.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
