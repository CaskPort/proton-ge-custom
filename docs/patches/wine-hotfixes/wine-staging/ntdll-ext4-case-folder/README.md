<!-- generate_catalog.py: generated -->
# patches/wine-hotfixes/wine-staging/ntdll-ext4-case-folder のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/ntdll-ext4-case-folder)。

## 目的と適用順

ext4 の大文字小文字を区別しないディレクトリに関わる Staging 修正。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 1 件、子ディレクトリを含む: 1 件。
- 標準経路での指定を確認できず: 1 件
- 主ラベル経路不明 1 件の独立調査: 元ファイル記載 0、元ディレクトリ記載 1、記載なし 0。主ラベルの集計を変更しない。
- 移植候補の比較（経路単位）: 追加削除行一致 1、異なる 0、比較不可 0。

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0002-ntdll-server-Mark-drive_c-as-case-insensitive-when-c.patch`](0002-ntdll-server-Mark-drive_c-as-case-insensitive-when-c.md) | 標準経路での指定を確認できず | 1 | 4 |
