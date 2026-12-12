<!-- generate_catalog.py: generated -->
# wined3d-preserve-runtime-opengl-gpu-description.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/wined3d-preserve-runtime-opengl-gpu-description.patch`](../../../../patches/wine-hotfixes/pending/wined3d-preserve-runtime-opengl-gpu-description.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/wined3d-preserve-runtime-opengl-gpu-description.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `graphics`
- 原文の表題: 不明（構造化された Subject ヘッダーなし）
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `924223a96fc47ef2aad385b83f55cac580478d19`

**パッチの意図:** ヘッダーからは特定できない。ファイル名や変更パスは手がかりだが、意図と同一視しない。

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-pending-wined3d-preserve-runtime-opengl-gpu-description/0001-wined3d-preserve-runtime-opengl-gpu-description.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-wined3d-preserve-runtime-opengl-gpu-description/0001-wined3d-preserve-runtime-opengl-gpu-description.patch)（[series.conf:67](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L67) で指定）。

## 差分の範囲

- 対象ファイル: 5 件。テキストの変更ブロック（hunk）: 8 件。
  - `dlls/wined3d/adapter_gl.c`
  - `dlls/wined3d/adapter_vk.c`
  - `dlls/wined3d/directx.c`
  - `dlls/wined3d/wined3d_gl.h`
  - `dlls/wined3d/wined3d_private.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
