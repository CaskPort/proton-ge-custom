<!-- generate_catalog.py: generated -->
# version-GetFileVersionInfoByHandle-stub.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/version-GetFileVersionInfoByHandle-stub.patch`](../../../../patches/wine-hotfixes/pending/version-GetFileVersionInfoByHandle-stub.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/version-GetFileVersionInfoByHandle-stub.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: 不明（構造化された Subject ヘッダーなし）
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `bfe4f1ee7f78e3c16e649a100261d37b9cb2eaae`

**パッチの意図:** ヘッダーからは特定できない。ファイル名や変更パスは手がかりだが、意図と同一視しない。

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-pending-version-GetFileVersionInfoByHandle-stub/0001-version-GetFileVersionInfoByHandle-stub.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-version-GetFileVersionInfoByHandle-stub/0001-version-GetFileVersionInfoByHandle-stub.patch)（[series.conf:63](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L63) で指定）。

## 差分の範囲

- 対象ファイル: 4 件。テキストの変更ブロック（hunk）: 4 件。
  - `dlls/kernelbase/kernelbase.spec`
  - `dlls/kernelbase/version.c`
  - `dlls/version/version.spec`
  - `include/winver.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
