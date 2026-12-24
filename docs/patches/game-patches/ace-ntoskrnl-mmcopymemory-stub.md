<!-- generate_catalog.py: generated -->
# ace-ntoskrnl-mmcopymemory-stub.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/game-patches/ace-ntoskrnl-mmcopymemory-stub.patch`](../../../patches/game-patches/ace-ntoskrnl-mmcopymemory-stub.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches/ace-ntoskrnl-mmcopymemory-stub.patch))
- カテゴリ（所属）: `patches/game-patches`
- タグ（所属・変更パスから分類）: `game-compatibility`
- 原文の表題: `[PATCH] ntoskrnl.exe: Add MmCopyMemory stub.`
- ヘッダー記載のコミット ID: `4ef68081d57dc3f6b658f9ed9161da1c05e754f5`
- ヘッダー記載の日付: `2026-10-15T21:25:05+02:00`
- Git blob: `6cc0b3b33b28e1890229e6ccc5f5a7bcf5a31d2f`

**パッチの意図（表題の記述）:** `ntoskrnl.exe: Add MmCopyMemory stub.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine 移植先候補が有効系列に登録（同等性未判定）**。主ラベルとは別の根拠。
  - [`patches/ge-game-ace-ntoskrnl-mmcopymemory-stub/definition`:2](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-ace-ntoskrnl-mmcopymemory-stub/definition#L2) （元ファイルの明示記述: `game-patches/ace-ntoskrnl-mmcopymemory-stub.patch`、Git blob `3c96ce393d9d9d626d707e0f5304a0cde608f6fb`）。
    - 固定 Wine の [series.conf:48](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L48) に登録（有効行の順番 34、静的な設定）。
    - 移植先系列の直下候補（個別 hunk の対応は未判定）:
      - [`patches/ge-game-ace-ntoskrnl-mmcopymemory-stub/0001-ace-ntoskrnl-mmcopymemory-stub.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-game-ace-ntoskrnl-mmcopymemory-stub/0001-ace-ntoskrnl-mmcopymemory-stub.patch) （Git blob `452652be05d15675c54d82061cc44a73e1ebac74`）。
- 差分・機能同等性は未判定。系列登録は適用成功・ビルド・動作を保証しない。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 4 件。
  - `dlls/ntoskrnl.exe/ntoskrnl.c`
  - `dlls/ntoskrnl.exe/ntoskrnl.exe.spec`
  - `include/ddk/wdm.h`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
