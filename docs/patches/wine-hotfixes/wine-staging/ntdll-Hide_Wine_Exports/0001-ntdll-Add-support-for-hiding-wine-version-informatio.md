<!-- generate_catalog.py: generated -->
# 0001-ntdll-Add-support-for-hiding-wine-version-informatio.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/ntdll-Hide_Wine_Exports/0001-ntdll-Add-support-for-hiding-wine-version-informatio.patch`](../../../../../patches/wine-hotfixes/wine-staging/ntdll-Hide_Wine_Exports/0001-ntdll-Add-support-for-hiding-wine-version-informatio.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/ntdll-Hide_Wine_Exports/0001-ntdll-Add-support-for-hiding-wine-version-informatio.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/ntdll-Hide_Wine_Exports`
- タグ（所属・変更パスから分類）: `wine-staging`
- 原文の表題: `[PATCH] ntdll: Add support for hiding wine version information from applications.`
- ヘッダー記載のコミット ID: `bbbd7c18f96f8bbaf7caf6d43fea894113150739`
- ヘッダー記載の日付: `2015-05-30T02:23:15+02:00`
- Git blob: `673c3b3d62c04c46d634d335e7e199cd74a9f09b`

**パッチの意図（表題の記述）:** `ntdll: Add support for hiding wine version information from applications.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-staging-ntdll-hide-wine-exports/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-ntdll-hide-wine-exports/definition#L2)（元ディレクトリを明記（個別ファイルの同等性を示さない）、blob `34a42e83f431b381ca61d2518416ad1731bae195`、[series.conf:104](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L104) で指定）。
  - 同名の候補: [`patches/ge-staging-ntdll-hide-wine-exports/0001-ntdll-Add-support-for-hiding-wine-version-informatio.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-staging-ntdll-hide-wine-exports/0001-ntdll-Add-support-for-hiding-wine-version-informatio.patch)、blob `36d38d28a085bd8a005b6262502c75bc98fc6452`。
  - テキスト差分の比較は未確認。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 6 件。
  - `dlls/ntdll/loader.c`
  - `dlls/ntdll/ntdll_misc.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
