<!-- generate_catalog.py: generated -->
# ai-limit-dx12-compute-shader-fallback.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/ai-limit-dx12-compute-shader-fallback.patch`](../../../patches/game-patches/ai-limit-dx12-compute-shader-fallback.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/ai-limit-dx12-compute-shader-fallback.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] ntdll: Allow AI LIMIT to reuse DXBC compute shaders in DX12.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-09-10T17:00:00-04:00`
- Git blob: `804648f7d58090b0ef231b4fca0ee66d406951fa`

**パッチの意図（表題の記述）:** `ntdll: Allow AI LIMIT to reuse DXBC compute shaders in DX12.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-game-ai-limit-dx12-compute-shader-fallback/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-ai-limit-dx12-compute-shader-fallback/definition#L2) （元ファイルの明示記述: `game-patches/ai-limit-dx12-compute-shader-fallback.patch`、Git blob `e7b2add2b217270166e768f11bd66b4edf871aef`）。
    - 固定 Wine の [series.conf:43](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L43) に登録（有効行の順番 29、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-game-ai-limit-dx12-compute-shader-fallback/0001-ai-limit-dx12-compute-shader-fallback.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-ai-limit-dx12-compute-shader-fallback/0001-ai-limit-dx12-compute-shader-fallback.patch) （Git blob `4275060d5ad77ecceb3bc1459cba69dab7a23d5a`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 4 件。
  - `dlls/ntdll/loader.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
