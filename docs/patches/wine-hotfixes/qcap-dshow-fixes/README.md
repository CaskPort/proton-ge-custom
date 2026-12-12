<!-- generate_catalog.py: generated -->
# patches/wine-hotfixes/qcap-dshow-fixes のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/qcap-dshow-fixes)。

## 目的と適用順

DirectShow の取り込み、Smart Tee、WoW64 のメディア型。Proton 側の直接指定と Wine ピンの採用を区別する。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 2 件、子ディレクトリを含む: 2 件。
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 2 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-qcap-fix-Smart-Tee-preview-allocator-and-RGB32-negot.patch`](0001-qcap-fix-Smart-Tee-preview-allocator-and-RGB32-negot.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 12 |
| [`0002-qcap-fix-wow64-media-type-marshaling-in-v4l-backend.patch`](0002-qcap-fix-wow64-media-type-marshaling-in-v4l-backend.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 8 |
