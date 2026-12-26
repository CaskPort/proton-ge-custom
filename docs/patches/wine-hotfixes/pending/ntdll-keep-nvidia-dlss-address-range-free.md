<!-- generate_catalog.py: generated -->
# ntdll-keep-nvidia-dlss-address-range-free.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/ntdll-keep-nvidia-dlss-address-range-free.patch`](../../../../patches/wine-hotfixes/pending/ntdll-keep-nvidia-dlss-address-range-free.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/ntdll-keep-nvidia-dlss-address-range-free.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] ntdll: Keep the address range the NVIDIA driver reserves for DLSS free.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-10-22T15:00:00-06:00`
- Git blob: `e33cefa078525a50d29095152c09872ed94881b1`

**パッチの意図（表題の記述）:** `ntdll: Keep the address range the NVIDIA driver reserves for DLSS free.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-pending-ntdll-keep-nvidia-dlss-address-range-free/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ntdll-keep-nvidia-dlss-address-range-free/definition#L2)（元ファイルを明記、blob `c02f191f2205a9370ba3507ae1fb47270571f3f7`、[series.conf:77](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L77) で指定）。
  - 系列内の移植先: [`patches/ge-pending-ntdll-keep-nvidia-dlss-address-range-free/0001-ntdll-keep-nvidia-dlss-address-range-free.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ntdll-keep-nvidia-dlss-address-range-free/0001-ntdll-keep-nvidia-dlss-address-range-free.patch)、blob `b4587912d2abfad58cdd702a3d52b3c6ba43b4b4`。
  - 順序付き変更パス・追加削除行の静的照合: 不一致（hunk 2→2、変更行 32→39）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `dlls/ntdll/unix/virtual.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
