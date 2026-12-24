<!-- generate_catalog.py: generated -->
# patches/proton のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton)。

## 目的と適用順

Proton 由来の Wine 向け互換性変更。ディレクトリ全体が一括適用されるわけではない。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 13 件、子ディレクトリを含む: 13 件。
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 3 件
- Proton 準備スクリプトで指定: 1 件
- 標準経路での指定を確認できず: 9 件

### 移植先の補足（主ラベルとは別集計）

- Wine 移植先候補が有効系列に登録（同等性未判定）: 8 件
- Wine definition に明示対応を確認できず: 1 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-De-steamify-proton-s-WINE-so-it-can-be-used-as-a-sta.patch`](0001-De-steamify-proton-s-WINE-so-it-can-be-used-as-a-sta.md) | 標準経路での指定を確認できず / Wine definition に明示対応を確認できず | 17 | 46 |
| [`0001-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-.patch`](0001-HACK-kernelbase-allow-overriding-dlls-for-DLSS-XeSS-.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 3 |
| [`0001-fshack-Implement-AMD-FSR-upscaler-for-fullscreen-hac.patch`](0001-fshack-Implement-AMD-FSR-upscaler-for-fullscreen-hac.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 4 | 32 |
| [`0001-ntdll-Implement-IOCTL_SERIAL_GET_DTRRTS-for-serial-dev.patch`](0001-ntdll-Implement-IOCTL_SERIAL_GET_DTRRTS-for-serial-dev.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.patch`](0001-ntdll-Read-QueryPerformanceCounter-from-the-TSC-in-us.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 2 |
| [`0001-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases.patch`](0001-win32u-Implement-NtGdiDdDDIQueryAdapterInfo-cases.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 2 | 4 |
| [`0001-win32u-add-env-switch-to-disable-wm-decorations.patch`](0001-win32u-add-env-switch-to-disable-wm-decorations.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 1 |
| [`0002-HACK-ntdll-add-optiscaler-inection-hack.patch`](0002-HACK-ntdll-add-optiscaler-inection-hack.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 3 |
| [`0002-ntdll-Only-read-the-kernel-clocksource-for-QPC-at-start-up.patch`](0002-ntdll-Only-read-the-kernel-clocksource-for-QPC-at-start-up.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 8 |
| [`83-nv_low_latency_wine.patch`](83-nv_low_latency_wine.md) | Proton 準備スクリプトで指定 | 2 | 7 |
| [`build_failure_prevention-add-nls.patch`](build_failure_prevention-add-nls.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 1 |
| [`wine_host_block_envvar.patch`](wine_host_block_envvar.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 3 |
| [`winealsa-override-channel-count.patch`](winealsa-override-channel-count.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 16 |
