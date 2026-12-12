<!-- generate_catalog.py: generated -->
# patches/dxvk/disabled のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/dxvk/disabled)。

## 目的と適用順

現在の DXVK 準備で適用しない保管分。スクリプトの説明では色空間インスタンス拡張対応は DXVK 側に取り込み済み。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 1 件、子ディレクトリを含む: 1 件。
- Proton 側で明示除外: 1 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`dxvk-enable-swapchain-colorspace-on-instance.patch`](dxvk-enable-swapchain-colorspace-on-instance.md) | Proton 側で明示除外 | 4 | 6 |
