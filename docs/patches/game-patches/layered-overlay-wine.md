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

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 15 件。
  - `dlls/winex11.drv/x11drv.h`
  - `dlls/winex11.drv/init.c`
  - `dlls/winex11.drv/window.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
