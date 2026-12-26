<!-- generate_catalog.py: generated -->
# ace-wineboot-start-samss-service.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/ace-wineboot-start-samss-service.patch`](../../../patches/game-patches/ace-wineboot-start-samss-service.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/ace-wineboot-start-samss-service.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] wineboot: Start the SamSs service.`
- ヘッダー記載のコミット ID: `b1fbd12dd0ed2c957d97551c3cd5c332fbdf6b3d`
- ヘッダー記載の日付: `2026-10-15T18:31:26+02:00`
- Git blob: `fc70ad9775d133e89ce78edcef71a0b95f05de12`

**パッチの意図（表題の記述）:** `wineboot: Start the SamSs service.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-game-ace-wineboot-start-samss-service/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-ace-wineboot-start-samss-service/definition#L2)（元ファイルを明記、blob `fab10afa0fa56521c36655e938107f2bcc269337`、[series.conf:52](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L52) で指定）。
  - 系列内の移植先: [`patches/ge-game-ace-wineboot-start-samss-service/0001-ace-wineboot-start-samss-service.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-ace-wineboot-start-samss-service/0001-ace-wineboot-start-samss-service.patch)、blob `d3819f333fb6d0ba9fd6107ce51e85ba05605e33`。
  - テキスト差分の比較は未確認。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 2 件。
  - `programs/wineboot/wineboot.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
