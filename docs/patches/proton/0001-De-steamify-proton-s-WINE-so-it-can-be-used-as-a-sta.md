<!-- generate_catalog.py: generated -->
# 0001-De-steamify-proton-s-WINE-so-it-can-be-used-as-a-sta.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton/0001-De-steamify-proton-s-WINE-so-it-can-be-used-as-a-sta.patch`](../../../patches/proton/0001-De-steamify-proton-s-WINE-so-it-can-be-used-as-a-sta.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton/0001-De-steamify-proton-s-WINE-so-it-can-be-used-as-a-sta.patch))
- カテゴリ（所属）: `patches/proton`
- タグ（所属・変更パスから分類）: `x11`
- 原文の表題: `[PATCH] De-steamify proton's wine to be usable outside of Proton`
- ヘッダー記載のコミット ID: `be45de42bfc1759afbcbef2ac0b8135cf423c5e0`
- ヘッダー記載の日付: `2024-03-25T00:54:57+02:00`
- Git blob: `556b0d22a78cbdb8a85a359f9ee7983ca5b18950`

**パッチの意図（表題の記述）:** `De-steamify proton's wine to be usable outside of Proton`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認：直接指定・同一 blob の主ラベル。移植元記述は下記補足）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補足（移植元の明示記述）: **Wine definition に明示対応を確認できず**。主ラベルとは別の根拠。

## 差分の範囲

- 対象ファイル: 17 件。テキストの変更ブロック（hunk）: 46 件。
  - `dlls/advapi32/advapi.c`
  - `dlls/kernelbase/process.c`
  - `dlls/ntdll/loader.c`
  - `dlls/ntdll/unix/env.c`
  - `dlls/ntdll/unix/loader.c`
  - `dlls/ntdll/unix/signal_i386.c`
  - `dlls/ntdll/unix/signal_x86_64.c`
  - `dlls/ntdll/unix/unix_private.h`
  - `dlls/ntdll/unixlib.h`
  - `dlls/shell32/shellpath.c`
  - `dlls/winex11.drv/window.c`
  - `loader/wine.inf.in`
  - `programs/wineboot/wineboot.c`
  - `programs/winebrowser/main.c`
  - `programs/winedbg/debugger.h`
  - `programs/winedbg/tgt_active.c`
  - `programs/winedbg/winedbg.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
