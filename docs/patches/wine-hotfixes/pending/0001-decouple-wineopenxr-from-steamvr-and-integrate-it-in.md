<!-- generate_catalog.py: generated -->
# 0001-decouple-wineopenxr-from-steamvr-and-integrate-it-in.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/0001-decouple-wineopenxr-from-steamvr-and-integrate-it-in.patch`](../../../../patches/wine-hotfixes/pending/0001-decouple-wineopenxr-from-steamvr-and-integrate-it-in.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/0001-decouple-wineopenxr-from-steamvr-and-integrate-it-in.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] decouple wineopenxr from steamvr and integrate it into wine directly`
- ヘッダー記載のコミット ID: `7dab274a8deb93f84e436b2f6ba561f83615dc79`
- ヘッダー記載の日付: `2026-03-16T22:09:03-06:00`
- Git blob: `a8fad4072a1f1881ca8cd5a469303c1e5e05d4d6`

**パッチの意図（表題の記述）:** `decouple wineopenxr from steamvr and integrate it into wine directly`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-pending-decouple-wineopenxr-from-steamvr-and-integrate-it-in/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-decouple-wineopenxr-from-steamvr-and-integrate-it-in/definition#L2) （元ファイルの明示記述: `wine-hotfixes/pending/0001-decouple-wineopenxr-from-steamvr-and-integrate-it-in.patch`、Git blob `e1fa516eb1130395f71c6bd8a481b854ff65cb84`）。
    - 固定 Wine の [series.conf:88](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L88) に登録（有効行の順番 71、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-pending-decouple-wineopenxr-from-steamvr-and-integrate-it-in/0001-decouple-wineopenxr-from-steamvr-and-integrate-it-in.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-decouple-wineopenxr-from-steamvr-and-integrate-it-in/0001-decouple-wineopenxr-from-steamvr-and-integrate-it-in.patch) （Git blob `ad2bead9d93e5567a097f3a3ef8b1d5e60a938fe`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。
- 補助経路で参照: [`patches/em10debug.sh:218`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L218)。標準適用の証拠ではない。
- 補助経路で参照: [`patches/video-rework.sh:34`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/video-rework.sh#L34)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 3 件。
  - `configure.ac`
  - `loader/wine.inf.in`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
