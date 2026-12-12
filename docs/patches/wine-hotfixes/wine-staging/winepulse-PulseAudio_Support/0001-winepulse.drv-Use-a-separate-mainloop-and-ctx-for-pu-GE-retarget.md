<!-- generate_catalog.py: generated -->
# 0001-winepulse.drv-Use-a-separate-mainloop-and-ctx-for-pu-GE-retarget.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/wine-staging/winepulse-PulseAudio_Support/0001-winepulse.drv-Use-a-separate-mainloop-and-ctx-for-pu-GE-retarget.patch`](../../../../../patches/wine-hotfixes/wine-staging/winepulse-PulseAudio_Support/0001-winepulse.drv-Use-a-separate-mainloop-and-ctx-for-pu-GE-retarget.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winepulse-PulseAudio_Support/0001-winepulse.drv-Use-a-separate-mainloop-and-ctx-for-pu-GE-retarget.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/wine-staging/winepulse-PulseAudio_Support`
- タグ（所属・変更パスから分類）: `audio`, `wine-staging`
- 原文の表題: `[PATCH] winepulse.drv: Use a separate mainloop and ctx for pulse test connect.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-11-21T12:00:00+09:00`
- Git blob: `9a945f6b6231e1dec3f1abd2f9dffdcc8f51e1da`

**パッチの意図（表題の記述）:** `winepulse.drv: Use a separate mainloop and ctx for pulse test connect.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:534`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L534)。
- 注記: 前処理の説明では先行する DualSense 系列 0022 の待機処理を維持するため PulseAudio プローブをリターゲット（前処理 527–534 行）。実機でのオーディオ動作は未確認。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 5 件。
  - `dlls/winepulse.drv/pulse.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
