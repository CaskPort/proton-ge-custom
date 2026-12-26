<!-- generate_catalog.py: generated -->
# patches/wine-hotfixes/llvm-libc のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/llvm-libc)。

## 目的と適用順

LLVM libc 環境向けの Linux 互換性。コメントだけでは Proton 側の適用を意味しない。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 2 件、子ディレクトリを含む: 2 件。
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 1 件
- 標準経路での指定を確認できず: 1 件
- 主ラベル経路不明 1 件の独立調査: 元ファイル記載 1、元ディレクトリ記載 0、記載なし 0。主ラベルの集計を変更しない。
- 移植候補の比較（経路単位）: 追加削除行一致 1、異なる 0、比較不可 0。

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-ntdll-Ask-the-kernel-for-the-thread-ID-on-Linux.patch`](0001-ntdll-Ask-the-kernel-for-the-thread-ID-on-Linux.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de.patch`](0002-loader-Do-not-warn-when-the-interpreter-has-no-_r_de.md) | 標準経路での指定を確認できず | 1 | 1 |
