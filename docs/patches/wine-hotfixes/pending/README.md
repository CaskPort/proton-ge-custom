<!-- generate_catalog.py: generated -->
# patches/wine-hotfixes/pending のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending)。

## 目的と適用順

個別の Wine 修正・バックポート。名前が pending でも有効・無効は一律でなく、実際の指定を参照する。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 44 件、子ディレクトリを含む: 44 件。
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 14 件
- Proton 準備スクリプトで指定: 8 件
- 標準経路での指定を確認できず: 22 件

### 移植先の補足（主ラベルとは別集計）

- Wine 移植先候補が有効系列に登録（同等性未判定）: 22 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-decouple-wineopenxr-from-steamvr-and-integrate-it-in.patch`](0001-decouple-wineopenxr-from-steamvr-and-integrate-it-in.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 2 | 3 |
| [`0001-server-Dynamically-relocate-.exes-by-default-too.patch`](0001-server-Dynamically-relocate-.exes-by-default-too.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 2 | 3 |
| [`0002-ntdll-allow-disabling-executable-ASLR.patch`](0002-ntdll-allow-disabling-executable-ASLR.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 2 |
| [`0009-HACK-kernel32-Spoof-GetProcAddress-of-KiUserApcDispa.patch`](0009-HACK-kernel32-Spoof-GetProcAddress-of-KiUserApcDispa.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`cmd-make-choice-timeout-work-on-console-input.patch`](cmd-make-choice-timeout-work-on-console-input.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`crypt32-pfx-record-machine-keyset-in-prov-info.patch`](crypt32-pfx-record-machine-keyset-in-prov-info.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 3 |
| [`crypt32-pfx-use-the-container-key-spec.patch`](crypt32-pfx-use-the-container-key-spec.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 2 |
| [`crypt32-reject-ncrypt-only-private-keys.patch`](crypt32-reject-ncrypt-only-private-keys.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 2 |
| [`crypt32-wc3-preserve-exclusive-root-and-test-layouts.patch`](crypt32-wc3-preserve-exclusive-root-and-test-layouts.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 3 |
| [`d2d1-isolate-target-clip-stacks.patch`](d2d1-isolate-target-clip-stacks.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 3 | 14 |
| [`d2d1-register-tint-effect.patch`](d2d1-register-tint-effect.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 3 | 6 |
| [`d2d1-render-bitmap-sprites-tint-and-layers.patch`](d2d1-render-bitmap-sprites-tint-and-layers.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 4 | 31 |
| [`icuuc-icuin-forwarder-dlls.patch`](icuuc-icuin-forwarder-dlls.md) | Proton 準備スクリプトで指定 | 2 | 2 |
| [`kernel32-refresh-power-status-asynchronously.patch`](kernel32-refresh-power-status-asynchronously.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 3 |
| [`ntdll-block-apcs-until-process-exit-state-is-set.patch`](ntdll-block-apcs-until-process-exit-state-is-set.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 3 |
| [`ntdll-keep-builtin-amd-ags-ahead-of-version-heuristic.patch`](ntdll-keep-builtin-amd-ags-ahead-of-version-heuristic.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 2 |
| [`ntdll-keep-nvidia-dlss-address-range-free.patch`](ntdll-keep-nvidia-dlss-address-range-free.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 2 |
| [`ntdll-remove-redundant-packed-split-lock.patch`](ntdll-remove-redundant-packed-split-lock.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 2 |
| [`ntdll-retry-native-view-allocation-with-effective-range.patch`](ntdll-retry-native-view-allocation-with-effective-range.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 1 |
| [`ntdll-run-purple-agent-in-new-wow64-mode.patch`](ntdll-run-purple-agent-in-new-wow64-mode.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 1 |
| [`ntdll-srwlock-skip-needless-shared-release-wake.patch`](ntdll-srwlock-skip-needless-shared-release-wake.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`ntdll-take-in-flight-alert-when-wait-on-address-times-out.patch`](ntdll-take-in-flight-alert-when-wait-on-address-times-out.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`registry_RRF_RT_REG_SZ-RRF_RT_REG_EXPAND_SZ.patch`](registry_RRF_RT_REG_SZ-RRF_RT_REG_EXPAND_SZ.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`secur32-fallback-without-no-shuffle-extensions.patch`](secur32-fallback-without-no-shuffle-extensions.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 3 |
| [`server-clip-off-desktop-minimized-window-paint.patch`](server-clip-off-desktop-minimized-window-paint.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 3 |
| [`server-dont-touch-freed-handle-table-in-close-handle.patch`](server-dont-touch-freed-handle-table-in-close-handle.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 1 |
| [`unity_crash_hotfix.patch`](unity_crash_hotfix.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`urlmon-pump-thread-user-messages-during-synchronous-bind.patch`](urlmon-pump-thread-user-messages-during-synchronous-bind.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`version-GetFileVersionInfoByHandle-stub.patch`](version-GetFileVersionInfoByHandle-stub.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 4 | 4 |
| [`win32u-defer-nvidia-wayland-host-instance-destroy.patch`](win32u-defer-nvidia-wayland-host-instance-destroy.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 6 |
| [`win32u-limit-extra-swapchain-image-to-doom.patch`](win32u-limit-extra-swapchain-image-to-doom.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`win32u-release-images-presented-to-hidden-windows.patch`](win32u-release-images-presented-to-hidden-windows.md) | Proton 準備スクリプトで指定 | 2 | 7 |
| [`win32u-report-b8g8r8a8-unorm-surface-format-first.patch`](win32u-report-b8g8r8a8-unorm-surface-format-first.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 2 |
| [`win32u-share-selected-cursors-across-processes.patch`](win32u-share-selected-cursors-across-processes.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 2 | 12 |
| [`win32u-use-three-image-present-modes-for-hades-wayland.patch`](win32u-use-three-image-present-modes-for-hades-wayland.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 10 |
| [`win32u-use-three-image-present-modes-for-path-of-exile.patch`](win32u-use-three-image-present-modes-for-path-of-exile.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 12 |
| [`winebus-diablo-iv-dualsense-edge-identity.patch`](winebus-diablo-iv-dualsense-edge-identity.md) | Proton 準備スクリプトで指定 | 3 | 5 |
| [`winebus-switch-pro-xinput-identity.patch`](winebus-switch-pro-xinput-identity.md) | Proton 準備スクリプトで指定 | 3 | 10 |
| [`wined3d-preserve-runtime-opengl-gpu-description.patch`](wined3d-preserve-runtime-opengl-gpu-description.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 5 | 8 |
| [`winewayland-advertise-openvr-openxr-device-extensions.patch`](winewayland-advertise-openvr-openxr-device-extensions.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`winex11-handle-unsupported-minimization-on-satellite.patch`](winex11-handle-unsupported-minimization-on-satellite.md) | Proton 準備スクリプトで指定 | 3 | 7 |
| [`winex11-keep-forza-background-windows-unmapped-on-wlroots.patch`](winex11-keep-forza-background-windows-unmapped-on-wlroots.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`winex11-use-x11-drawables-for-steam-opengl-overlay.patch`](winex11-use-x11-drawables-for-steam-opengl-overlay.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 4 |
| [`ws2_32-validate-connect-address.patch`](ws2_32-validate-connect-address.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 2 |
