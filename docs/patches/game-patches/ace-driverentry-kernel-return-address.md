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

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-game-ace-driverentry-kernel-return-address/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-ace-driverentry-kernel-return-address/definition#L2) （元ファイルの明示記述: `game-patches/ace-driverentry-kernel-return-address.patch`、Git blob `3eb9d88958e7f0e5e301101cf91d9161b6677f49`）。
    - 固定 Wine の [series.conf:47](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L47) に登録（有効行の順番 33、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-game-ace-driverentry-kernel-return-address/0001-ace-driverentry-kernel-return-address.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-ace-driverentry-kernel-return-address/0001-ace-driverentry-kernel-return-address.patch) （Git blob `b962cf43041d51ac37ad4c36fe8326bcec1770b8`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 5 件。
  - `dlls/ntoskrnl.exe/instr.c`
  - `dlls/ntoskrnl.exe/ntoskrnl.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
