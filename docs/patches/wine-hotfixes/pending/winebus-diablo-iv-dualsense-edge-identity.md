<!-- generate_catalog.py: generated -->
# winebus-diablo-iv-dualsense-edge-identity.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/winebus-diablo-iv-dualsense-edge-identity.patch`](../../../../patches/wine-hotfixes/pending/winebus-diablo-iv-dualsense-edge-identity.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/winebus-diablo-iv-dualsense-edge-identity.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `controller`
- 原文の表題: `[PATCH] winebus: Expose native DualSense Edge as DualSense for Diablo IV.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `859e04ea5d822e64ed42b332aae4cb4574a45b64`

**パッチの意図（表題の記述）:** `winebus: Expose native DualSense Edge as DualSense for Diablo IV.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:774`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L774)。
- Wine ピンに同一 blob: [`patches/ge-pending-winebus-diablo-iv-dualsense-edge-identity/0001-winebus-diablo-iv-dualsense-edge-identity.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-winebus-diablo-iv-dualsense-edge-identity/0001-winebus-diablo-iv-dualsense-edge-identity.patch)（所属ディレクトリは series.conf の有効行に登録なし）。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 5 件。
  - `dlls/winebus.sys/bus_udev.c`
  - `dlls/winebus.sys/main.c`
  - `dlls/winebus.sys/unixlib.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
