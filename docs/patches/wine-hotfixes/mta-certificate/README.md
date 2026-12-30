<!-- generate_catalog.py: generated -->
# patches/wine-hotfixes/mta-certificate のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/f24129607a5f66f0959338e462f73cda15a32984/patches/wine-hotfixes/mta-certificate)。

## 目的と適用順

証明書プロパティの互換性。Proton 側の直接指定と Wine ピンの採用を区別する。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 1 件、子ディレクトリを含む: 1 件。
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 1 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-crypt32-support-sha256-certificate-properties.patch`](0001-crypt32-support-sha256-certificate-properties.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 3 | 6 |
