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

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-game-layered-overlay-wine/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-layered-overlay-wine/definition#L2) （元ファイルの明示記述: `game-patches/layered-overlay-wine.patch`、Git blob `02e80cc2e99882ff7257ac890c2a0372a998da70`）。
    - 固定 Wine の [series.conf:39](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L39) に登録（有効行の順番 25、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-game-layered-overlay-wine/0001-layered-overlay-wine.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-layered-overlay-wine/0001-layered-overlay-wine.patch) （Git blob `a407094f11070c30540ed0ce4e284674c77af571`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 15 件。
  - `dlls/winex11.drv/x11drv.h`
  - `dlls/winex11.drv/init.c`
  - `dlls/winex11.drv/window.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
