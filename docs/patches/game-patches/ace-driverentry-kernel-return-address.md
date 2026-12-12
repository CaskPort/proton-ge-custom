<!-- generate_catalog.py: generated -->
# ace-driverentry-kernel-return-address.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/ace-driverentry-kernel-return-address.patch`](../../../patches/game-patches/ace-driverentry-kernel-return-address.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/ace-driverentry-kernel-return-address.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] ntoskrnl.exe: Call DriverInit with bits 48-64 of return address set.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `87290c44e5773c7dbc64eda6df61d9bfb452c89d`

**パッチの意図（表題の記述）:** `ntoskrnl.exe: Call DriverInit with bits 48-64 of return address set.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 5 件。
  - `dlls/ntoskrnl.exe/instr.c`
  - `dlls/ntoskrnl.exe/ntoskrnl.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
