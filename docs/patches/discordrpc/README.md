<!-- generate_catalog.py: generated -->
# patches/discordrpc のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/discordrpc)。

## 目的と適用順

Discord Rich Presence ブリッジのビルドとヘルパー連携。直下と helpers では適用経路が異なる。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 1 件、子ディレクトリを含む: 3 件。
- Makefile の対象ビルドで指定: 1 件
- Proton 準備スクリプトで指定: 2 件

## 子ディレクトリ

- [`helpers/`](helpers/README.md)（配下 2 パッチ）

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-remove-darwin-syscall.patch`](0001-remove-darwin-syscall.md) | Makefile の対象ビルドで指定 | 1 | 2 |
