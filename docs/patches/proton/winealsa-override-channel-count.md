<!-- generate_catalog.py: generated -->
# winealsa-override-channel-count.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/winealsa-override-channel-count.patch`](../../../patches/proton/winealsa-override-channel-count.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/winealsa-override-channel-count.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] winealsa: Add channel count override variable`
- ヘッダー記載のコミット ID: `420a2507368460df75a5a96be1cdd5a2d5c66df7`
- ヘッダー記載の日付: `2026-02-01T21:56:54-03:00`
- Git blob: `9048d31ca648f2657f220cbdb8ee27be84c611fb`

**パッチの意図（表題の記述）:** `winealsa: Add channel count override variable`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-proton-winealsa-override-channel-count/0001-winealsa-override-channel-count.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-proton-winealsa-override-channel-count/0001-winealsa-override-channel-count.patch)（[series.conf:91](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L91) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 16 件。
  - `dlls/winealsa.drv/alsa.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
