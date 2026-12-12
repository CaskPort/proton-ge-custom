<!-- generate_catalog.py: generated -->
# 0009-mmdevapi-faudio-xaudio2-Reorganize-create-thread-for.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0009-mmdevapi-faudio-xaudio2-Reorganize-create-thread-for.patch`](../../../patches/proton-ds5-haptic/0009-mmdevapi-faudio-xaudio2-Reorganize-create-thread-for.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0009-mmdevapi-faudio-xaudio2-Reorganize-create-thread-for.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `controller`, `dualsense`
- 原文の表題: `[PATCH 09/11] mmdevapi/faudio/xaudio2: Reorganize create thread for mastering audio; get default audio endpoint directly.`
- ヘッダー記載のコミット ID: `ca2445d1d53b308163439a13150d771e9da4bb9d`
- ヘッダー記載の日付: `2026-06-24T13:38:53-03:00`
- Git blob: `a8850b1f5e9e967ebe95f30d0bbc5a7545dff8cb`

**パッチの意図（表題の記述）:** `mmdevapi/faudio/xaudio2: Reorganize create thread for mastering audio; get default audio endpoint directly.`

## 適用経路

**Proton 側で明示除外**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:724`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L724)。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補助経路で参照: [`patches/em10debug.sh:227`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L227)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 3 件。テキストの変更ブロック（hunk）: 28 件。
  - `libs/faudio/src/FAudio.c`
  - `libs/faudio/src/FAudio_internal.h`
  - `libs/faudio/src/FAudio_platform_win32.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
