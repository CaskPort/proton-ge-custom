<!-- generate_catalog.py: generated -->
# patches/wine-hotfixes のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes)。

## 目的と適用順

Wine に重ねる修正の保管ディレクトリ。カテゴリによって個別指定、直下 glob、Wine ピン側の指定が混在する。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 0 件、子ディレクトリを含む: 128 件。
- Proton 側で明示除外: 6 件
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 36 件
- Proton 準備スクリプトで指定: 51 件
- 標準経路での指定を確認できず: 35 件

### 移植先の補足（主ラベルとは別集計）

- Wine 移植先候補が有効系列に登録（同等性未判定）: 35 件

## 子ディレクトリ

- [`bluetooth-le/`](bluetooth-le/README.md)（配下 8 パッチ）
- [`em-fixups/`](em-fixups/README.md)（配下 49 パッチ）
- [`llvm-libc/`](llvm-libc/README.md)（配下 2 パッチ）
- [`mta-certificate/`](mta-certificate/README.md)（配下 1 パッチ）
- [`pending/`](pending/README.md)（配下 44 パッチ）
- [`qcap-dshow-fixes/`](qcap-dshow-fixes/README.md)（配下 2 パッチ）
- [`wine-staging/`](wine-staging/README.md)（配下 22 パッチ）

## 直下のパッチ

直下に追跡対象の .patch はない。
