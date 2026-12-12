<!-- generate_catalog.py: generated -->
# patches/wine-mono/fna のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-mono/fna)。

## 目的と適用順

Wine-Mono 同梱 FNA への修正。Wine-Mono 本体を処理した後、wine-mono/FNA を作業先にする。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 2 件、子ディレクトリを含む: 2 件。
- Wine-Mono 準備で指定: 2 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-graphicsdevice-preserve-stencil-reference-order.patch`](0001-graphicsdevice-preserve-stencil-reference-order.md) | Wine-Mono 準備で指定 | 1 | 3 |
| [`0002-pipelinecache-preserve-dynamic-stencil-reference.patch`](0002-pipelinecache-preserve-dynamic-stencil-reference.md) | Wine-Mono 準備で指定 | 1 | 1 |
