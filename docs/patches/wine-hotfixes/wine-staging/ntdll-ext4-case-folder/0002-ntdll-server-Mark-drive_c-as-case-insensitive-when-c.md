<!-- generate_catalog.py: generated -->
# 0002-ntdll-server-Mark-drive_c-as-case-insensitive-when-c.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/ntdll-ext4-case-folder/0002-ntdll-server-Mark-drive_c-as-case-insensitive-when-c.patch`](../../../../../patches/wine-hotfixes/wine-staging/ntdll-ext4-case-folder/0002-ntdll-server-Mark-drive_c-as-case-insensitive-when-c.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/ntdll-ext4-case-folder/0002-ntdll-server-Mark-drive_c-as-case-insensitive-when-c.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/ntdll-ext4-case-folder`
- タグ（所属・変更パスから分類）: `wine-staging`
- 原文の表題: `[PATCH] ntdll/server: Mark drive_c as case-insensitive when created`
- ヘッダー記載のコミット ID: `537fd63e028ce58f4b5dfead7a9fc2a64692fa1e`
- ヘッダー記載の日付: `2019-05-24T15:09:35+03:00`
- Git blob: `731b17b8d36601fe9915017989485f7e83cf98f0`

**パッチの意図（表題の記述）:** `ntdll/server: Mark drive_c as case-insensitive when created`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-staging-ntdll-ext4-case-folder/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-ntdll-ext4-case-folder/definition#L2) （元ディレクトリの明示記述: `patches/wine-hotfixes/wine-staging/ntdll-ext4-case-folder/`、Git blob `5ebe6453b542f79ca3f7946bce2ae9db8e319f18`）。
    - 固定 Wine の [series.conf:106](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L106) に登録（有効行の順番 88、静的な設定）。
    - 同名の直下候補（名前と系列の根拠であり同等性の証明ではない）:
      - [`patches/ge-staging-ntdll-ext4-case-folder/0002-ntdll-server-Mark-drive_c-as-case-insensitive-when-c.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-ntdll-ext4-case-folder/0002-ntdll-server-Mark-drive_c-as-case-insensitive-when-c.patch) （Git blob `fd11807ed517eb43d8e06c73890c1caf41b3851e`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 4 件。
  - `dlls/ntdll/unix/server.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
