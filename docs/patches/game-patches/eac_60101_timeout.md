<!-- generate_catalog.py: generated -->
# eac_60101_timeout.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/eac_60101_timeout.patch`](../../../patches/game-patches/eac_60101_timeout.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/eac_60101_timeout.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] Avoids EAC 60101`
- ヘッダー記載のコミット ID: `323485e9bef98ce06ab8279b0409e32919da3e65`
- ヘッダー記載の日付: `2025-08-30T04:06:18-03:00`
- Git blob: `92d8379ddbf45f8cd2e0c7954adc29c65dd61398`

**パッチの意図（表題の記述）:** `Avoids EAC 60101`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-game-eac_60101_timeout/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-eac_60101_timeout/definition#L2) （元ファイルの明示記述: `game-patches/eac_60101_timeout.patch`、Git blob `c8ca211d6bd369f6e019b2bfa3f1124f0fa9f690`）。
    - 固定 Wine の [series.conf:38](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L38) に登録（有効行の順番 24、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-game-eac_60101_timeout/0001-eac_60101_timeout.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-eac_60101_timeout/0001-eac_60101_timeout.patch) （Git blob `0456c8042ddcb9b8c3022bc798f6dfef3d1d09b6`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/ntdll/unix/server.c`
  - `dlls/ntdll/unix/thread.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
