<!-- generate_catalog.py: generated -->
# 0001-remove-darwin-syscall.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/discordrpc/0001-remove-darwin-syscall.patch`](../../../patches/discordrpc/0001-remove-darwin-syscall.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/discordrpc/0001-remove-darwin-syscall.patch))
- カテゴリ（所属）: `patches/discordrpc`
- タグ（所属・変更パスから分類）: `discord-rpc`
- 原文の表題: `[PATCH] discord-rpc-bridge: add submobule`
- ヘッダー記載のコミット ID: `586f8d1298831785fcd69a04f595c6e21db4b921`
- ヘッダー記載の日付: `2026-05-17T16:32:23+03:00`
- Git blob: `6acf70d11fc9247feb896a3d5c1a560d24bf62ac`

**パッチの意図（表題の記述）:** `discord-rpc-bridge: add submobule`

## 適用経路

**Makefile の対象ビルドで指定**（設定の静的確認）。
- Proton 側の指定: [`Makefile.in:731`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/Makefile.in#L731)。
- 注記: 表題は元のブリッジ追加を指すが、このファイルで確認できる差分は src/bridge-sc.c の Darwin 向け処理の整理に限られる。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `src/bridge-sc.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
