<!-- generate_catalog.py: generated -->
# multi-process-launcher-x11-fallback.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/multi-process-launcher-x11-fallback.patch`](../../../patches/game-patches/multi-process-launcher-x11-fallback.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/multi-process-launcher-x11-fallback.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] user32: Use X11 for cross-process launcher UIs under Wine-Wayland`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-15T00:00:00-06:00`
- Git blob: `7750dcb582e5db88b401947bb7b4b26852b2971d`

**パッチの意図（表題の記述）:** `user32: Use X11 for cross-process launcher UIs under Wine-Wayland`

## 適用経路

**Proton 側で明示除外**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:566`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L566)。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 注記: 準備スクリプトは意図的な無効化と Wine-Wayland の直接描画を理由に挙げている。描画動作は再検証していない。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 2 件。
  - `programs/explorer/desktop.c`
  - `dlls/user32/user_main.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
