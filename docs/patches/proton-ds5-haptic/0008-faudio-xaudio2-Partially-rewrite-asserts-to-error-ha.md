<!-- generate_catalog.py: generated -->
# 0008-faudio-xaudio2-Partially-rewrite-asserts-to-error-ha.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0008-faudio-xaudio2-Partially-rewrite-asserts-to-error-ha.patch`](../../../patches/proton-ds5-haptic/0008-faudio-xaudio2-Partially-rewrite-asserts-to-error-ha.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0008-faudio-xaudio2-Partially-rewrite-asserts-to-error-ha.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `controller`, `dualsense`
- 原文の表題: `[PATCH 08/11] faudio/xaudio2: Partially rewrite asserts to error handling to avoid crash when audio device in use is disconnected.`
- ヘッダー記載のコミット ID: `e1dedaab6a5826d16d0e336e2e97440640c9c0bb`
- ヘッダー記載の日付: `2026-06-24T13:18:04-03:00`
- Git blob: `d9a9aebbb5a5b2c1e480d62ded3e827335084344`

**パッチの意図（表題の記述）:** `faudio/xaudio2: Partially rewrite asserts to error handling to avoid crash when audio device in use is disconnected.`

## 適用経路

**Proton 側で明示除外**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:723`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L723)。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補助経路で参照: [`patches/em10debug.sh:227`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L227)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 26 件。
  - `dlls/xaudio2_7/xaudio_dll.c`
  - `libs/faudio/src/FAudio_platform_win32.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
