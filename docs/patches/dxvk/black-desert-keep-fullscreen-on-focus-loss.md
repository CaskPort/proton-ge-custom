<!-- generate_catalog.py: generated -->
# black-desert-keep-fullscreen-on-focus-loss.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../README.md)

## 出典と意図

- ファイル: [`patches/dxvk/black-desert-keep-fullscreen-on-focus-loss.patch`](../../../patches/dxvk/black-desert-keep-fullscreen-on-focus-loss.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/dxvk/black-desert-keep-fullscreen-on-focus-loss.patch))
- カテゴリ（所属）: `patches/dxvk`
- タグ（所属・変更パスから分類）: `graphics`, `vulkan`
- 原文の表題: `[PATCH] dxgi: Enable fullscreen focus-loss compatibility for Black Desert.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: 不明
- Git blob: `6805d5b225b3e7262d63d84e0f8a198bb5591e4f`

**パッチの意図（表題の記述）:** `dxgi: Enable fullscreen focus-loss compatibility for Black Desert.`

## 適用経路

**Proton 準備スクリプトで指定**（設定の静的確認）。
- Proton 側の指定: [`patches/protonprep-valve-staging.sh:139`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L139)。
- 注記: 前処理は Wine 側の対応するウィンドウ活性化パッチと対になると説明する（138–139 行）。DXVK 単体の設定でゲーム起動を保証しない。

## 差分の範囲

- 対象ファイル: 2 件。テキストの変更ブロック（hunk）: 2 件。
  - `dxvk.conf`
  - `src/util/config/config.cpp`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
