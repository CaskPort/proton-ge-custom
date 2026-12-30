<!-- generate_catalog.py: generated -->
# winebus-switch-pro-xinput-identity.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/winebus-switch-pro-xinput-identity.patch`](../../../../patches/wine-hotfixes/pending/winebus-switch-pro-xinput-identity.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/f24129607a5f66f0959338e462f73cda15a32984/patches/wine-hotfixes/pending/winebus-switch-pro-xinput-identity.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `controller`
- 原文の表題: `[PATCH] winebus: Give mapped Switch Pro controllers an XInput identity`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-09-16T15:30:00-06:00`
- Git blob: `18d661a78ea2cf398eb0f459460a58a6fffd56fc`

**パッチの意図（表題の記述）:** `winebus: Give mapped Switch Pro controllers an XInput identity`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:848`](https://github.com/CaskPort/proton-ge-custom/blob/f24129607a5f66f0959338e462f73cda15a32984/patches/protonprep-valve-staging.sh#L848)。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 10 件。
  - `dlls/winebus.sys/bus_sdl.c`
  - `dlls/winebus.sys/main.c`
  - `dlls/winebus.sys/unixlib.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
