<!-- generate_catalog.py: generated -->
# patches/wine-mono のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-mono)。

## 目的と適用順

固定アーカイブから Wine-Mono と FNA を展開し、別々の作業先で適用。Makefile は準備済みマーカーと更新時刻を検査する。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 4 件、子ディレクトリを含む: 6 件。
- Wine-Mono 準備で指定: 6 件

## 子ディレクトリ

- [`fna/`](fna/README.md)（配下 2 パッチ）
- [`tests/`](tests/README.md)（配下 0 パッチ）

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-metadata-handle-explicit-zero-field-rvas.patch`](0001-metadata-handle-explicit-zero-field-rvas.md) | Wine-Mono 準備で指定 | 3 | 4 |
| [`0002-reflection-preserve-byref-typespecs-when-resolving-tokens.patch`](0002-reflection-preserve-byref-typespecs-when-resolving-tokens.md) | Wine-Mono 準備で指定 | 2 | 2 |
| [`0003-drawing-resolve-default-icon-dimensions.patch`](0003-drawing-resolve-default-icon-dimensions.md) | Wine-Mono 準備で指定 | 2 | 4 |
| [`0004-mini-order-delegate-trampoline-cache-publication.patch`](0004-mini-order-delegate-trampoline-cache-publication.md) | Wine-Mono 準備で指定 | 2 | 2 |
