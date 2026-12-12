<!-- generate_catalog.py: generated -->
# 0062-dcomp-Implement-shared-visual-handle-for-the-same-proc-GE-retarget.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/dcomp-DCompositionCreateDevice2/0062-dcomp-Implement-shared-visual-handle-for-the-same-proc-GE-retarget.patch`](../../../../../patches/wine-hotfixes/wine-staging/dcomp-DCompositionCreateDevice2/0062-dcomp-Implement-shared-visual-handle-for-the-same-proc-GE-retarget.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/dcomp-DCompositionCreateDevice2/0062-dcomp-Implement-shared-visual-handle-for-the-same-proc-GE-retarget.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/dcomp-DCompositionCreateDevice2`
- タグ（所属・変更パスから分類）: `changes-tests`, `graphics`, `wine-staging`
- 原文の表題: `[PATCH] dcomp: Implement shared visual handle for the same process.`
- ヘッダー記載のコミット ID: `a08ea5c90af26a787debe1bf4c27cfdfb1b853c0`
- ヘッダー記載の日付: `2026-03-13T10:13:36+08:00`
- Git blob: `9a0cf41524cdbbc693bd734b54019c64daf24edb`

**パッチの意図（表題の記述）:** `dcomp: Implement shared visual handle for the same process.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:510`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L510)。
- 注記: 前処理の説明では、Wine 側の子ウィンドウ描画との protocol.def の競合を避ける版。通常の Staging 一括処理ではなく手動の 0061 の後に入り、0065 は後段（前処理 375–382、509–515 行）。

## 差分の範囲

- 対象ファイル: 10 件。テキストの変更ブロック（hunk）: 22 件。
  - `dlls/dcomp/dcomp_private.h`
  - `dlls/dcomp/device.c`
  - `dlls/dcomp/target.c`
  - `dlls/dcomp/tests/dcomp.c`
  - `dlls/dcomp/visual.c`
  - `dlls/ntdll/tests/om.c`
  - `server/d3dkmt.c`
  - `server/directory.c`
  - `server/object.h`
  - `server/protocol.def`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
