<!-- generate_catalog.py: generated -->
# ace-ntoskrnl-service-key-name.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/ace-ntoskrnl-service-key-name.patch`](../../../patches/game-patches/ace-ntoskrnl-service-key-name.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/ace-ntoskrnl-service-key-name.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] ntoskrnl.exe: Pass only the service name in DriverExtension->ServiceKeyName.`
- ヘッダー記載のコミット ID: `6a06ad015f62724bfb605f19a8806ef7002ace51`
- ヘッダー記載の日付: `2026-10-15T21:25:19+02:00`
- Git blob: `5bb6ceebe68eb0e2911ba5c06b3f354cd4445135`

**パッチの意図（表題の記述）:** `ntoskrnl.exe: Pass only the service name in DriverExtension->ServiceKeyName.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-game-ace-ntoskrnl-service-key-name/0001-ace-ntoskrnl-service-key-name.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-ace-ntoskrnl-service-key-name/0001-ace-ntoskrnl-service-key-name.patch)（[series.conf:49](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L49) で指定）。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 5 件。
  - `dlls/ntoskrnl.exe/ntoskrnl.c`
  - `dlls/ntoskrnl.exe/ntoskrnl_private.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
