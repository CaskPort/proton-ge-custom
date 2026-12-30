<!-- generate_catalog.py: generated -->
# patches/wine-hotfixes/wine-staging のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging)。

## 目的と適用順

Wine Staging の手動再適用・リターゲット。Staging サブモジュールのパッチ自体はこの台帳に含めない。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 0 件、子ディレクトリを含む: 22 件。
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 5 件
- Proton 準備スクリプトで指定: 5 件
- 標準経路での指定を確認できず: 12 件
- 主ラベル経路不明 12 件の独立調査: 元ファイル記載 0、元ディレクトリ記載 12、記載なし 0。主ラベルの集計を変更しない。
- 移植候補の比較（経路単位）: 追加削除行一致 6、異なる 3、比較不可 3。

## 子ディレクトリ

- [`d3drm-starwars/`](d3drm-starwars/README.md)（配下 1 パッチ）
- [`dcomp-DCompositionCreateDevice2/`](dcomp-DCompositionCreateDevice2/README.md)（配下 1 パッチ）
- [`kernel32-Debugger/`](kernel32-Debugger/README.md)（配下 1 パッチ）
- [`ntdll-Hide_Wine_Exports/`](ntdll-Hide_Wine_Exports/README.md)（配下 1 パッチ）
- [`ntdll-ext4-case-folder/`](ntdll-ext4-case-folder/README.md)（配下 1 パッチ）
- [`winecfg-Staging/`](winecfg-Staging/README.md)（配下 1 パッチ）
- [`winedevice-Default_Drivers/`](winedevice-Default_Drivers/README.md)（配下 4 パッチ）
- [`winepulse-PulseAudio_Support/`](winepulse-PulseAudio_Support/README.md)（配下 1 パッチ）
- [`winex11-Fixed-scancodes/`](winex11-Fixed-scancodes/README.md)（配下 9 パッチ）
- [`winex11-Window_Style/`](winex11-Window_Style/README.md)（配下 1 パッチ）
- [`winex11-ime-check-thread-data/`](winex11-ime-check-thread-data/README.md)（配下 1 パッチ）

## 直下のパッチ

直下に追跡対象の .patch はない。
