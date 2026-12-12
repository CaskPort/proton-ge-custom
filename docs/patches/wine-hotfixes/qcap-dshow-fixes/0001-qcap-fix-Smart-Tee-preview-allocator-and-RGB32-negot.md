<!-- generate_catalog.py: generated -->
# 0001-qcap-fix-Smart-Tee-preview-allocator-and-RGB32-negot.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/qcap-dshow-fixes/0001-qcap-fix-Smart-Tee-preview-allocator-and-RGB32-negot.patch`](../../../../patches/wine-hotfixes/qcap-dshow-fixes/0001-qcap-fix-Smart-Tee-preview-allocator-and-RGB32-negot.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/qcap-dshow-fixes/0001-qcap-fix-Smart-Tee-preview-allocator-and-RGB32-negot.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/qcap-dshow-fixes`
- タグ（所属・変更パスから分類）: `changes-tests`, `directshow`, `media`
- 原文の表題: `[PATCH 1/2] qcap: fix Smart Tee preview allocator and RGB32 negotiation`
- ヘッダー記載のコミット ID: `bd595004fb2ba4d17e651974c5eec44cf5fe3f7e`
- ヘッダー記載の日付: `2026-03-08T14:21:30+08:00`
- Git blob: `be0e149cb24ceefcec46aabf4eedf57359c95f66`

**パッチの意図（表題の記述）:** `qcap: fix Smart Tee preview allocator and RGB32 negotiation`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-qcap-dshow/0001-qcap-fix-Smart-Tee-preview-allocator-and-RGB32-negot.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-qcap-dshow/0001-qcap-fix-Smart-Tee-preview-allocator-and-RGB32-negot.patch)（[series.conf:53](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L53) で指定）。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 12 件。
  - `dlls/qcap/smartteefilter.c`
  - `dlls/qcap/tests/smartteefilter.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
