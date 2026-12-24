<!-- generate_catalog.py: generated -->
# patches/game-patches のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/game-patches)。

## 目的と適用順

ゲーム固有の互換性と回避策。Proton の (2-4) セクションに残る説明や echo だけでは適用を意味しない。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 20 件、子ディレクトリを含む: 20 件。
- Proton 側で明示除外: 1 件
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 12 件
- 標準経路での指定を確認できず: 7 件

### 移植先の補足（主ラベルとは別集計）

- Wine 移植先候補が有効系列に登録（同等性未判定）: 7 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-win32u-Avoid-zero-WM_ACTIVATEAPP-lparam-on-first-for.patch`](0001-win32u-Avoid-zero-WM_ACTIVATEAPP-lparam-on-first-for.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`ace-driverentry-kernel-return-address.patch`](ace-driverentry-kernel-return-address.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 2 | 5 |
| [`ace-ntoskrnl-keep-mdl-section-views-mapped.patch`](ace-ntoskrnl-keep-mdl-section-views-mapped.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 5 |
| [`ace-ntoskrnl-mmcopymemory-stub.patch`](ace-ntoskrnl-mmcopymemory-stub.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 3 | 4 |
| [`ace-ntoskrnl-psgetcontextthread-thunk.patch`](ace-ntoskrnl-psgetcontextthread-thunk.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`ace-ntoskrnl-service-key-name.patch`](ace-ntoskrnl-service-key-name.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 5 |
| [`ace-wineboot-start-samss-service.patch`](ace-wineboot-start-samss-service.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 2 |
| [`ai-limit-dx12-compute-shader-fallback.patch`](ai-limit-dx12-compute-shader-fallback.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 4 |
| [`assettocorsa-hud.patch`](assettocorsa-hud.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`black-desert-keep-fullscreen-on-focus-loss.patch`](black-desert-keep-fullscreen-on-focus-loss.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 4 |
| [`eac_60101_timeout.patch`](eac_60101_timeout.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 2 | 3 |
| [`layered-overlay-wine.patch`](layered-overlay-wine.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 3 | 15 |
| [`maplestory-spi-stickykeys-filterkeys.patch`](maplestory-spi-stickykeys-filterkeys.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`max-payne-cpu-detection.patch`](max-payne-cpu-detection.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`multi-process-launcher-x11-fallback.patch`](multi-process-launcher-x11-fallback.md) | Proton 側で明示除外 | 2 | 2 |
| [`nascar25-protector.patch`](nascar25-protector.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 4 |
| [`pso2_hack.patch`](pso2_hack.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`return-to-krondor-text-bitmap-readback.patch`](return-to-krondor-text-bitmap-readback.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`silence-starcitizen-unsupported-os.patch`](silence-starcitizen-unsupported-os.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`vgsoh.patch`](vgsoh.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
