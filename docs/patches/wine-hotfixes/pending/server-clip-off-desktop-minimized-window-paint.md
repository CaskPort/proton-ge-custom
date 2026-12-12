<!-- generate_catalog.py: generated -->
# server-clip-off-desktop-minimized-window-paint.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/server-clip-off-desktop-minimized-window-paint.patch`](../../../../patches/wine-hotfixes/pending/server-clip-off-desktop-minimized-window-paint.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/server-clip-off-desktop-minimized-window-paint.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `changes-tests`
- 原文の表題: `[PATCH] server: Clip painting of off-desktop minimized windows.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-10-13T01:00:00-06:00`
- Git blob: `f8b7c52f97c9390db8a5d21bec58890e082709da`

**パッチの意図（表題の記述）:** `server: Clip painting of off-desktop minimized windows.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-pending-server-clip-off-desktop-minimized-window-paint/0001-server-clip-off-desktop-minimized-window-paint.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-server-clip-off-desktop-minimized-window-paint/0001-server-clip-off-desktop-minimized-window-paint.patch)（[series.conf:71](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L71) で指定）。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 3 件。
  - `server/window.c`
  - `dlls/user32/tests/dce.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
