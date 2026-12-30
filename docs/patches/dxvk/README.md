<!-- generate_catalog.py: generated -->
# patches/dxvk のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/f24129607a5f66f0959338e462f73cda15a32984/patches/dxvk)。

## 目的と適用順

DXVK の透過表示、スワップチェーン、全画面、HDR、個別ゲーム互換性。列挙順はスクリプト、説明順はファイル名。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 10 件、子ディレクトリを含む: 11 件。
- Proton 側で明示除外: 1 件
- Proton 準備スクリプトで指定: 9 件
- 標準経路での指定を確認できず: 1 件
- 主ラベル経路不明 1 件の独立調査: 元ファイル記載 0、元ディレクトリ記載 0、記載なし 1。主ラベルの集計を変更しない。

## 子ディレクトリ

- [`disabled/`](disabled/README.md)（配下 1 パッチ）

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`assassins-creed-keep-fullscreen-on-focus-loss.patch`](assassins-creed-keep-fullscreen-on-focus-loss.md) | Proton 準備スクリプトで指定 | 2 | 2 |
| [`black-desert-keep-fullscreen-on-focus-loss.patch`](black-desert-keep-fullscreen-on-focus-loss.md) | Proton 準備スクリプトで指定 | 2 | 2 |
| [`dxgi-auto-detect-hdr.patch`](dxgi-auto-detect-hdr.md) | Proton 準備スクリプトで指定 | 2 | 2 |
| [`dxgi-defer-initial-fullscreen-for-probe-swapchains.patch`](dxgi-defer-initial-fullscreen-for-probe-swapchains.md) | Proton 準備スクリプトで指定 | 6 | 8 |
| [`dxgi-follow-d3d12-fullscreen-client-resizes.patch`](dxgi-follow-d3d12-fullscreen-client-resizes.md) | Proton 準備スクリプトで指定 | 2 | 6 |
| [`dxgi-keep-fullscreen-on-focus-loss.patch`](dxgi-keep-fullscreen-on-focus-loss.md) | Proton 準備スクリプトで指定 | 5 | 7 |
| [`dxgi-respect-output-hdr-state.patch`](dxgi-respect-output-hdr-state.md) | Proton 準備スクリプトで指定 | 7 | 8 |
| [`dxvk-preserve-swapchain-on-acquire-backpressure.patch`](dxvk-preserve-swapchain-on-acquire-backpressure.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`layered-overlay-dxvk.patch`](layered-overlay-dxvk.md) | 標準経路での指定を確認できず | 1 | 1 |
| [`starcraft2-disable-constant-buffer-streaming.patch`](starcraft2-disable-constant-buffer-streaming.md) | Proton 準備スクリプトで指定 | 1 | 1 |
