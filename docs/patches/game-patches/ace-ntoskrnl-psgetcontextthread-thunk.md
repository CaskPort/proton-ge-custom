<!-- generate_catalog.py: generated -->
# ace-ntoskrnl-psgetcontextthread-thunk.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/ace-ntoskrnl-psgetcontextthread-thunk.patch`](../../../patches/game-patches/ace-ntoskrnl-psgetcontextthread-thunk.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/ace-ntoskrnl-psgetcontextthread-thunk.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] HACK: ntoskrnl.exe: Make PsGetContextThread a thunk around a helper.`
- ヘッダー記載のコミット ID: `532d18e79ad346f98b44a705bc4c88a85a14798e`
- ヘッダー記載の日付: `2026-10-15T21:26:14+02:00`
- Git blob: `a52df1d6ea0f74b901a0f3127c2d9b31963a9c1b`

**パッチの意図（表題の記述）:** `HACK: ntoskrnl.exe: Make PsGetContextThread a thunk around a helper.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-game-ace-ntoskrnl-psgetcontextthread-thunk/0001-ace-ntoskrnl-psgetcontextthread-thunk.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-ace-ntoskrnl-psgetcontextthread-thunk/0001-ace-ntoskrnl-psgetcontextthread-thunk.patch)（[series.conf:51](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L51) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/ntoskrnl.exe/ntoskrnl.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
