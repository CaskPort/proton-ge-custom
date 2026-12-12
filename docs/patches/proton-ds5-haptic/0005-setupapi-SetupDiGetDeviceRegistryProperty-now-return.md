<!-- generate_catalog.py: generated -->
# 0005-setupapi-SetupDiGetDeviceRegistryProperty-now-return.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/proton-ds5-haptic/0005-setupapi-SetupDiGetDeviceRegistryProperty-now-return.patch`](../../../patches/proton-ds5-haptic/0005-setupapi-SetupDiGetDeviceRegistryProperty-now-return.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic/0005-setupapi-SetupDiGetDeviceRegistryProperty-now-return.patch))
- カテゴリ（所属）: `patches/proton-ds5-haptic`
- タグ（所属・変更パスから分類）: `controller`, `dualsense`
- 原文の表題: `[PATCH 05/11] setupapi: SetupDiGetDeviceRegistryProperty now returns all lower case for SPDRP_BASE_CONTAINERID; SetupDiGetDeviceRegistryPropertyA should return wide string for type GUID.`
- ヘッダー記載のコミット ID: `c2be7c212d9484251fc7a23263d124b12c23bc2f`
- ヘッダー記載の日付: `2026-06-24T12:53:35-03:00`
- Git blob: `4be3d4be39c623f22493ec8d9212be8475ebb803`

**パッチの意図（表題の記述）:** `setupapi: SetupDiGetDeviceRegistryProperty now returns all lower case for SPDRP_BASE_CONTAINERID; SetupDiGetDeviceRegistryPropertyA should return wide string for type GUID.`

## 適用経路

**Proton 側で明示除外**（設定の静的確認）。
- Proton 側の明示除外: [`patches/protonprep-valve-staging.sh:720`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L720)。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。
- 補助経路で参照: [`patches/em10debug.sh:227`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/em10debug.sh#L227)。標準適用の証拠ではない。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 3 件。
  - `dlls/setupapi/devinst.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
