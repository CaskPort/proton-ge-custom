<!-- generate_catalog.py: generated -->
# 0016-winepulse-refresh-ds5-hotplug-only-on-audio-events.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0016-winepulse-refresh-ds5-hotplug-only-on-audio-events.patch`](../../../patches/proton-ds5-haptic/0016-winepulse-refresh-ds5-hotplug-only-on-audio-events.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0016-winepulse-refresh-ds5-hotplug-only-on-audio-events.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `audio`, `controller`, `dualsense`
- 原文の表題: `[PATCH 16/16] winepulse: Refresh DS5 hotplug only on audio endpoint events.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-06-29T00:00:00-06:00`
- Git blob: `e3bd6ed31fb5447e9be133c4dd239eff31e2f941`

**パッチの意図（表題の記述）:** `winepulse: Refresh DS5 hotplug only on audio endpoint events.`

## 適用経路

**Proton 側で明示除外**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:731`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L731)。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補助経路で参照: [`patches/em10debug.sh:227`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L227)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 9 件。
  - `dlls/winepulse.drv/pulse.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
