<!-- generate_catalog.py: generated -->
# 0004-xaudio2-faudio-Implement-taking-device-ids-to-create.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0004-xaudio2-faudio-Implement-taking-device-ids-to-create.patch`](../../../patches/proton-ds5-haptic/0004-xaudio2-faudio-Implement-taking-device-ids-to-create.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0004-xaudio2-faudio-Implement-taking-device-ids-to-create.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH 04/11] xaudio2/faudio: Implement taking device ids to create speakers channels.`
- ヘッダー記載のコミット ID: `c1a705b13caf9697690b5d70acb5288ea886840c`
- ヘッダー記載の日付: `2026-06-24T12:52:15-03:00`
- Git blob: `c902fa787f447dec3d64917384a2462ecd21b76b`

**パッチの意図（表題の記述）:** `xaudio2/faudio: Implement taking device ids to create speakers channels.`

## 適用経路

**Proton 側で明示除外**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:719`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L719)。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補助経路で参照: [`patches/em10debug.sh:227`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L227)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 7 件。テキストの変更ブロック（hunk）: 19 件。
  - `dlls/mmdevapi/devenum.c`
  - `dlls/mmdevapi/main.c`
  - `dlls/xaudio2_7/xaudio_dll.c`
  - `libs/faudio/src/FACT.c`
  - `libs/faudio/src/FAudio.c`
  - `libs/faudio/src/FAudio_internal.h`
  - `libs/faudio/src/FAudio_platform_win32.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
