<!-- generate_catalog.py: generated -->
# 0006-mmdevapi-Add-PROTON_MMDEV_FAKE_EXCLUSIVE-envvar-for-.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0006-mmdevapi-Add-PROTON_MMDEV_FAKE_EXCLUSIVE-envvar-for-.patch`](../../../patches/proton-ds5-haptic/0006-mmdevapi-Add-PROTON_MMDEV_FAKE_EXCLUSIVE-envvar-for-.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0006-mmdevapi-Add-PROTON_MMDEV_FAKE_EXCLUSIVE-envvar-for-.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH 06/11] mmdevapi: Add PROTON_MMDEV_FAKE_EXCLUSIVE envvar for faking exclusive audio device support.`
- ヘッダー記載のコミット ID: `8531e6859857fce883456236a45172bd2441c1d0`
- ヘッダー記載の日付: `2026-06-24T13:09:25-03:00`
- Git blob: `74e582b1ab0aab387a31adb1ecb9b34d3b1ca1d6`

**パッチの意図（表題の記述）:** `mmdevapi: Add PROTON_MMDEV_FAKE_EXCLUSIVE envvar for faking exclusive audio device support.`

## 適用経路

**Proton 側で明示除外**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:721`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L721)。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補助経路で参照: [`patches/em10debug.sh:227`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L227)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 6 件。
  - `dlls/mmdevapi/client.c`
  - `dlls/winepulse.drv/pulse.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
