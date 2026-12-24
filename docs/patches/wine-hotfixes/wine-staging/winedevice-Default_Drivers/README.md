<!-- generate_catalog.py: generated -->
# patches/wine-hotfixes/wine-staging/winedevice-Default_Drivers のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winedevice-Default_Drivers)。

## 目的と適用順

Wine 仮想デバイスの既定ドライバーに関わる Staging 修正。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 4 件、子ディレクトリを含む: 4 件。
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 2 件
- 標準経路での指定を確認できず: 2 件

### 移植先の補足（主ラベルとは別集計）

- Wine 移植先候補が有効系列に登録（同等性未判定）: 2 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-win32k.sys-Add-stub-driver.patch`](0001-win32k.sys-Add-stub-driver.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 6 | 6 |
| [`0002-dxgkrnl.sys-Add-stub-driver.patch`](0002-dxgkrnl.sys-Add-stub-driver.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 4 | 4 |
| [`0003-dxgmms1.sys-Add-stub-driver.patch`](0003-dxgmms1.sys-Add-stub-driver.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 4 | 4 |
| [`0004-programs-winedevice-Load-some-common-drivers-and-fix.patch`](0004-programs-winedevice-Load-some-common-drivers-and-fix.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 2 | 7 |
