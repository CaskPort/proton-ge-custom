<!-- generate_catalog.py: generated -->
# patches/openvr のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/f24129607a5f66f0959338e462f73cda15a32984/patches/openvr)。

## 目的と適用順

OpenVR のビルド互換性。OpenVR サブモジュールに対する個別指定。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 1 件、子ディレクトリを含む: 1 件。
- Proton 準備スクリプトで指定: 1 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`openvr-no-msvc-assumption.patch`](openvr-no-msvc-assumption.md) | Proton 準備スクリプトで指定 | 1 | 1 |
