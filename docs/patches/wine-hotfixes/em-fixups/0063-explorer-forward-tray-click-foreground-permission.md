<!-- generate_catalog.py: generated -->
# 0063-explorer-forward-tray-click-foreground-permission.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/em-fixups/0063-explorer-forward-tray-click-foreground-permission.patch`](../../../../patches/wine-hotfixes/em-fixups/0063-explorer-forward-tray-click-foreground-permission.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups/0063-explorer-forward-tray-click-foreground-permission.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/em-fixups`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] explorer: Forward tray-click foreground permission to the icon owner.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `5f3074e92ead319273602e472f19efa45517a70a`

**パッチの意図（表題の記述）:** `explorer: Forward tray-click foreground permission to the icon owner.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:289`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L289)。
- Wine ピンに同一 blob: [`patches/ge-em-fixups/0063-explorer-forward-tray-click-foreground-permission.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-em-fixups/0063-explorer-forward-tray-click-foreground-permission.patch)（[series.conf:32](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L32) で指定）。
- 補助経路で参照: [`patches/em10debug.sh:90`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L90)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 5 件。テキストの変更ブロック（hunk）: 5 件。
  - `dlls/win32u/systray.c`
  - `include/ntuser.h`
  - `programs/explorer/systray.c`
  - `server/protocol.def`
  - `server/queue.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
