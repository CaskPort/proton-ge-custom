<!-- generate_catalog.py: generated -->
# layered-overlay-wine.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/layered-overlay-wine.patch`](../../../patches/game-patches/layered-overlay-wine.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/layered-overlay-wine.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`, `x11`
- 原文の表題: `[PATCH] winex11: shaped + real-alpha transparency for layered 3D-overlay windows`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `85c07dd2748380cfe3e46da4143728b2322d5e6b`

**パッチの意図（表題の記述）:** `winex11: shaped + real-alpha transparency for layered 3D-overlay windows`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-game-layered-overlay-wine/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-layered-overlay-wine/definition#L2)（元ファイルを明記、blob `02e80cc2e99882ff7257ac890c2a0372a998da70`、[series.conf:39](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L39) で指定）。
  - 系列内の移植先: [`patches/ge-game-layered-overlay-wine/0001-layered-overlay-wine.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-layered-overlay-wine/0001-layered-overlay-wine.patch)、blob `a407094f11070c30540ed0ce4e284674c77af571`。
  - テキスト差分の比較は未確認。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 15 件。
  - `dlls/winex11.drv/x11drv.h`
  - `dlls/winex11.drv/init.c`
  - `dlls/winex11.drv/window.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
