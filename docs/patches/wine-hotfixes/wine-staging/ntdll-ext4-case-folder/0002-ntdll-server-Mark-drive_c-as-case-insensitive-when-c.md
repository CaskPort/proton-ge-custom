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

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-staging-ntdll-ext4-case-folder/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-ntdll-ext4-case-folder/definition#L2)（元ディレクトリを明記（個別ファイルの同等性を示さない）、blob `5ebe6453b542f79ca3f7946bce2ae9db8e319f18`、[series.conf:106](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L106) で指定）。
  - 同名の候補: [`patches/ge-staging-ntdll-ext4-case-folder/0002-ntdll-server-Mark-drive_c-as-case-insensitive-when-c.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-ntdll-ext4-case-folder/0002-ntdll-server-Mark-drive_c-as-case-insensitive-when-c.patch)、blob `fd11807ed517eb43d8e06c73890c1caf41b3851e`。
  - 順序付き変更パス・追加削除行の静的照合: 一致（hunk 4→4、変更行 43→43）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 4 件。
  - `dlls/ntdll/unix/server.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
