<!-- generate_catalog.py: generated -->
# patches/wine-hotfixes/wine-staging/dcomp-DCompositionCreateDevice2 のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/dcomp-DCompositionCreateDevice2)。

## 目的と適用順

DirectComposition 系の手動 Staging 再適用。通常の Staging セットから外し、リターゲット版を個別に組み込む。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 1 件、子ディレクトリを含む: 1 件。
- Proton 準備スクリプトで指定: 1 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0062-dcomp-Implement-shared-visual-handle-for-the-same-proc-GE-retarget.patch`](0062-dcomp-Implement-shared-visual-handle-for-the-same-proc-GE-retarget.md) | Proton 準備スクリプトで指定 | 10 | 22 |
