<!-- generate_catalog.py: generated -->
# ace-ntoskrnl-keep-mdl-section-views-mapped.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/ace-ntoskrnl-keep-mdl-section-views-mapped.patch`](../../../patches/game-patches/ace-ntoskrnl-keep-mdl-section-views-mapped.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/ace-ntoskrnl-keep-mdl-section-views-mapped.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] HACK: ntoskrnl.exe: Keep section views mapped while a locked MDL uses them.`
- ヘッダー記載のコミット ID: `e7942574f689db3accfdd35fed08a00bd706b81d`
- ヘッダー記載の日付: `2026-10-15T21:25:34+02:00`
- Git blob: `dd8f1ba885b169f3f08afb975a8d8b06305b791b`

**パッチの意図（表題の記述）:** `HACK: ntoskrnl.exe: Keep section views mapped while a locked MDL uses them.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-game-ace-ntoskrnl-keep-mdl-section-views-mapped/0001-ace-ntoskrnl-keep-mdl-section-views-mapped.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-ace-ntoskrnl-keep-mdl-section-views-mapped/0001-ace-ntoskrnl-keep-mdl-section-views-mapped.patch)（[series.conf:50](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L50) で指定）。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 5 件。
  - `dlls/ntoskrnl.exe/ntoskrnl.c`
  - `dlls/ntoskrnl.exe/ntoskrnl.exe.spec`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
