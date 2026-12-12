<!-- generate_catalog.py: generated -->
# patches/lsteamclient のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/lsteamclient)。

## 目的と適用順

Steam Input、オーバーレイ、Steam クライアント初期化。準備スクリプトは対象ファイルを復元し、直下のパッチを順に処理する。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 18 件、子ディレクトリを含む: 18 件。
- Proton 準備スクリプトで指定: 18 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-lsteamclient-add-xinput-backed-steam-input-fallback.patch`](0001-lsteamclient-add-xinput-backed-steam-input-fallback.md) | Proton 準備スクリプトで指定 | 5 | 15 |
| [`0002-lsteamclient-support-steam-input-profiles.patch`](0002-lsteamclient-support-steam-input-profiles.md) | Proton 準備スクリプトで指定 | 4 | 62 |
| [`0003-lsteamclient-make-steam-input-fallback-authoritative.patch`](0003-lsteamclient-make-steam-input-fallback-authoritative.md) | Proton 準備スクリプトで指定 | 3 | 13 |
| [`0004-lsteamclient-detect-fallback-layout-on-hotplug.patch`](0004-lsteamclient-detect-fallback-layout-on-hotplug.md) | Proton 準備スクリプトで指定 | 1 | 6 |
| [`0005-lsteamclient-gate-fallback-on-native-steam-input.patch`](0005-lsteamclient-gate-fallback-on-native-steam-input.md) | Proton 準備スクリプトで指定 | 4 | 27 |
| [`0006-lsteamclient-limit-native-probe-to-fallback-games.patch`](0006-lsteamclient-limit-native-probe-to-fallback-games.md) | Proton 準備スクリプトで指定 | 3 | 5 |
| [`0007-lsteamclient-detect-native-steam-input-virtual-device.patch`](0007-lsteamclient-detect-native-steam-input-virtual-device.md) | Proton 準備スクリプトで指定 | 1 | 6 |
| [`0008-lsteamclient-probe-native-controllers-during-init.patch`](0008-lsteamclient-probe-native-controllers-during-init.md) | Proton 準備スクリプトで指定 | 4 | 12 |
| [`0009-lsteamclient-handle-missing-native-steamclient.patch`](0009-lsteamclient-handle-missing-native-steamclient.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0010-lsteamclient-maintain-wayland-overlay-controller-focus.patch`](0010-lsteamclient-maintain-wayland-overlay-controller-focus.md) | Proton 準備スクリプトで指定 | 2 | 3 |
| [`0011-lsteamclient-automatic-sony-identity-and-origins.patch`](0011-lsteamclient-automatic-sony-identity-and-origins.md) | Proton 準備スクリプトで指定 | 5 | 47 |
| [`0012-lsteamclient-check-live-steam-ownership-for-sony-fallback.patch`](0012-lsteamclient-check-live-steam-ownership-for-sony-fallback.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0013-lsteamclient-project-sony-metadata-for-older-interfaces.patch`](0013-lsteamclient-project-sony-metadata-for-older-interfaces.md) | Proton 準備スクリプトで指定 | 5 | 23 |
| [`0014-lsteamclient-enable-known-actions-for-automatic-sony-slots.patch`](0014-lsteamclient-enable-known-actions-for-automatic-sony-slots.md) | Proton 準備スクリプトで指定 | 1 | 5 |
| [`0015-lsteamclient-build-with-clang-and-libc++.patch`](0015-lsteamclient-build-with-clang-and-libc%2B%2B.md) | Proton 準備スクリプトで指定 | 2 | 3 |
| [`0016-lsteamclient-add-armored-core-vi-steam-input-actions.patch`](0016-lsteamclient-add-armored-core-vi-steam-input-actions.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0017-lsteamclient-keep-sony-fallback-when-steam-input-is-off-per-game.patch`](0017-lsteamclient-keep-sony-fallback-when-steam-input-is-off-per-game.md) | Proton 準備スクリプトで指定 | 1 | 8 |
| [`0018-lsteamclient-ignore-repeated-releaserequest.patch`](0018-lsteamclient-ignore-repeated-releaserequest.md) | Proton 準備スクリプトで指定 | 1 | 15 |
