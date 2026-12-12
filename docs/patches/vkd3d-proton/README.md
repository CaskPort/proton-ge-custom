<!-- generate_catalog.py: generated -->
# patches/vkd3d-proton のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/vkd3d-proton)。

## 目的と適用順

D3D12 の表示待ちとエンジン判別まわり。VKD3D-Proton サブモジュールへの直下 glob。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 2 件、子ディレクトリを含む: 2 件。
- Proton 準備スクリプトで指定: 2 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-vkd3d-bound-present-waits-during-swapchain-drain.patch`](0001-vkd3d-bound-present-waits-during-swapchain-drain.md) | Proton 準備スクリプトで指定 | 1 | 5 |
| [`0002-vkd3d-dont-map-the-parent-process-image-for-engine-detection.patch`](0002-vkd3d-dont-map-the-parent-process-image-for-engine-detection.md) | Proton 準備スクリプトで指定 | 1 | 2 |
