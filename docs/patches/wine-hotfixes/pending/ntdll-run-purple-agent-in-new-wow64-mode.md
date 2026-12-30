<!-- generate_catalog.py: generated -->
# ntdll-run-purple-agent-in-new-wow64-mode.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/ntdll-run-purple-agent-in-new-wow64-mode.patch`](../../../../patches/wine-hotfixes/pending/ntdll-run-purple-agent-in-new-wow64-mode.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/ntdll-run-purple-agent-in-new-wow64-mode.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] ntdll: HACK: Run NCSOFT PURPLE's purple-agent.exe in new WoW64 mode.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-10-20T18:30:00-06:00`
- Git blob: `ad41017498a213e441ad2d5798d4c65bc02f4a4f`

**パッチの意図（表題の記述）:** `ntdll: HACK: Run NCSOFT PURPLE's purple-agent.exe in new WoW64 mode.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-pending-ntdll-run-purple-agent-in-new-wow64-mode/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ntdll-run-purple-agent-in-new-wow64-mode/definition#L2)（元ファイルを明記、blob `10bbf96241c721b8609973ebcad2bfbd7b3e4288`、[series.conf:114](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L114) で指定）。
  - 系列内の移植先: [`patches/ge-pending-ntdll-run-purple-agent-in-new-wow64-mode/0001-ntdll-run-purple-agent-in-new-wow64-mode.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ntdll-run-purple-agent-in-new-wow64-mode/0001-ntdll-run-purple-agent-in-new-wow64-mode.patch)、blob `92841b0caeac21c2444a944a126a9e823f937bd0`。
  - 順序付き変更パス・追加削除行の静的照合: 一致（hunk 1→1、変更行 11→11）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `dlls/ntdll/unix/loader.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
