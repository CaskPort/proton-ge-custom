<!-- generate_catalog.py: generated -->
# winewayland-advertise-openvr-openxr-device-extensions.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/winewayland-advertise-openvr-openxr-device-extensions.patch`](../../../../patches/wine-hotfixes/pending/winewayland-advertise-openvr-openxr-device-extensions.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/winewayland-advertise-openvr-openxr-device-extensions.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `wayland`
- 原文の表題: 不明（構造化された Subject ヘッダーなし）
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `97bd87cf2abf625d0bd2108acc9cd89348112ffc`

**パッチの意図:** ヘッダーからは特定できない。ファイル名や変更パスは手がかりだが、意図と同一視しない。

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:784`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L784)。
- Wine ピンに同一 blob: [`patches/ge-pending-winewayland-advertise-openvr-openxr-device-extensions/0001-winewayland-advertise-openvr-openxr-device-extensions.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-winewayland-advertise-openvr-openxr-device-extensions/0001-winewayland-advertise-openvr-openxr-device-extensions.patch)（所属ディレクトリは series.conf の有効行に登録なし）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `dlls/winewayland.drv/vulkan.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
