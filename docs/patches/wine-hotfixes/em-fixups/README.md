<!-- generate_catalog.py: generated -->
# patches/wine-hotfixes/em-fixups のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/em-fixups)。

## 目的と適用順

EM-11 / Wine-Wayland の表示、入力、トレイ、カーソルなどの補正。直下 glob から case 除外を差し引く。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 49 件、子ディレクトリを含む: 49 件。
- Proton 側で明示除外: 6 件
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 13 件
- Proton 準備スクリプトで指定: 30 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-winewayland-add-SNI-tray-icons-and-native-context-me.patch`](0001-winewayland-add-SNI-tray-icons-and-native-context-me.md) | Proton 側で明示除外 | 24 | 53 |
| [`0002-winewayland-route-tray-balloons-through-desktop-notifications.patch`](0002-winewayland-route-tray-balloons-through-desktop-notifications.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 5 | 13 |
| [`0003-winewayland-position-edge-notification-windows.patch`](0003-winewayland-position-edge-notification-windows.md) | Proton 側で明示除外 | 3 | 14 |
| [`0004-win32u-initialize-vulkan-for-wayland-overlay-layer.patch`](0004-win32u-initialize-vulkan-for-wayland-overlay-layer.md) | Proton 側で明示除外 | 4 | 6 |
| [`0005-explorer-honor-WINE_GRAPHICS_DRIVER.patch`](0005-explorer-honor-WINE_GRAPHICS_DRIVER.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0006-win32u-bridge-Steam-overlay-through-native-EGL.patch`](0006-win32u-bridge-Steam-overlay-through-native-EGL.md) | Proton 側で明示除外 | 1 | 4 |
| [`0007-win32u-suppress-game-input-while-Steam-overlay-is-active.patch`](0007-win32u-suppress-game-input-while-Steam-overlay-is-active.md) | Proton 側で明示除外 | 3 | 5 |
| [`0008-kernelbase-recognize-EOS-EAC-launcher-filenames.patch`](0008-kernelbase-recognize-EOS-EAC-launcher-filenames.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0010-winewayland-avoid-deadlocks-with-update-client-surfaces.patch`](0010-winewayland-avoid-deadlocks-with-update-client-surfaces.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0011-winewayland-fill-frameless-fullscreen-client-surfaces.patch`](0011-winewayland-fill-frameless-fullscreen-client-surfaces.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0012-winewayland-handle-window-state-unlock-callback.patch`](0012-winewayland-handle-window-state-unlock-callback.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0017-winewayland-fix-output-removal-locking-and-lifetime.patch`](0017-winewayland-fix-output-removal-locking-and-lifetime.md) | Proton 準備スクリプトで指定 | 3 | 4 |
| [`0019-winewayland-preserve-fullscreen-clients-across-transient-hide.patch`](0019-winewayland-preserve-fullscreen-clients-across-transient-hide.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0022-winewayland-host-fullscreen-backing-windows-below-render-owner.patch`](0022-winewayland-host-fullscreen-backing-windows-below-render-owner.md) | Proton 準備スクリプトで指定 | 3 | 15 |
| [`0036-winewayland-run-event-dispatcher-as-system-thread.patch`](0036-winewayland-run-event-dispatcher-as-system-thread.md) | Proton 準備スクリプトで指定 | 3 | 5 |
| [`0037-server-terminate-system-threads-with-last-user-thread.patch`](0037-server-terminate-system-threads-with-last-user-thread.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0038-win32u-release-user-lock-before-updating-surface-regions.patch`](0038-win32u-release-user-lock-before-updating-surface-regions.md) | Proton 準備スクリプトで指定 | 1 | 4 |
| [`0040-win32u-clean-up-windows-of-terminated-threads.patch`](0040-win32u-clean-up-windows-of-terminated-threads.md) | Proton 準備スクリプトで指定 | 10 | 15 |
| [`0041-ntdll-terminate-on-contended-srw-locks-during-process-exit.patch`](0041-ntdll-terminate-on-contended-srw-locks-during-process-exit.md) | Proton 準備スクリプトで指定 | 4 | 10 |
| [`0042-winewayland-account-for-hidden-frames-in-size-limits.patch`](0042-winewayland-account-for-hidden-frames-in-size-limits.md) | Proton 準備スクリプトで指定 | 2 | 2 |
| [`0043-winex11-poll-resize-completion-with-a-busy-message-queue.patch`](0043-winex11-poll-resize-completion-with-a-busy-message-queue.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0045-winewayland-convert-pointer-warps-to-surface-local-coordinates.patch`](0045-winewayland-convert-pointer-warps-to-surface-local-coordinates.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0046-winewayland-use-compositor-keyboard-layout-mappings.patch`](0046-winewayland-use-compositor-keyboard-layout-mappings.md) | Proton 準備スクリプトで指定 | 1 | 8 |
| [`0048-winewayland-preserve-em11-output-and-token-lifetimes.patch`](0048-winewayland-preserve-em11-output-and-token-lifetimes.md) | Proton 準備スクリプトで指定 | 2 | 6 |
| [`0049-winewayland-hide-thin-frames-around-fullscreen-clients.patch`](0049-winewayland-hide-thin-frames-around-fullscreen-clients.md) | Proton 準備スクリプトで指定 | 2 | 4 |
| [`0050-winewayland-preserve-doom-eternal-idle-client-surface.patch`](0050-winewayland-preserve-doom-eternal-idle-client-surface.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0051-winewayland-set-client-surface-opaque-region-from-swapchain-alpha.patch`](0051-winewayland-set-client-surface-opaque-region-from-swapchain-alpha.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0052-winewayland-dispatch-clipboard-work-on-windows-thread.patch`](0052-winewayland-dispatch-clipboard-work-on-windows-thread.md) | Proton 準備スクリプトで指定 | 1 | 10 |
| [`0053-win32u-preserve-overlay-cursor-ownership.patch`](0053-win32u-preserve-overlay-cursor-ownership.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 4 |
| [`0054-winewayland-commit-pointer-constraint-updates.patch`](0054-winewayland-commit-pointer-constraint-updates.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0055-winewayland-reject-owner-hints-from-owned-dialogs.patch`](0055-winewayland-reject-owner-hints-from-owned-dialogs.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0056-win32u-preserve-xembed-tray-on-mutter.patch`](0056-win32u-preserve-xembed-tray-on-mutter.md) | Proton 側で明示除外 | 1 | 1 |
| [`0057-winewayland-keep-surface-feedback-across-swapchains.patch`](0057-winewayland-keep-surface-feedback-across-swapchains.md) | Proton 準備スクリプトで指定 | 2 | 4 |
| [`0058-win32u-omit-unimplemented-sni-menu-property.patch`](0058-win32u-omit-unimplemented-sni-menu-property.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 6 |
| [`0059-winewayland-release-tray-menu-keyboard-focus.patch`](0059-winewayland-release-tray-menu-keyboard-focus.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 5 |
| [`0060-winewayland-preserve-cursor-across-surface-recreation.patch`](0060-winewayland-preserve-cursor-across-surface-recreation.md) | Proton 準備スクリプトで指定 | 2 | 3 |
| [`0061-winewayland-place-tray-menus-above-shell-panels.patch`](0061-winewayland-place-tray-menus-above-shell-panels.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0062-winex11-restore-tray-icons-after-host-recreation.patch`](0062-winex11-restore-tray-icons-after-host-recreation.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 2 |
| [`0063-explorer-forward-tray-click-foreground-permission.patch`](0063-explorer-forward-tray-click-foreground-permission.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 5 | 5 |
| [`0064-winewayland-preserve-fixed-size-configure-geometry.patch`](0064-winewayland-preserve-fixed-size-configure-geometry.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0065-win32u-keep-game-windows-out-of-tray-menu-layers.patch`](0065-win32u-keep-game-windows-out-of-tray-menu-layers.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 3 | 5 |
| [`0066-winewayland-respect-output-hdr-state.patch`](0066-winewayland-respect-output-hdr-state.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0069-wine-detect-gamescope-hdr-and-honor-opt-outs.patch`](0069-wine-detect-gamescope-hdr-and-honor-opt-outs.md) | Proton 準備スクリプトで指定 | 5 | 6 |
| [`0070-winewayland-detect-hdr-without-windows-image-descriptions.patch`](0070-winewayland-detect-hdr-without-windows-image-descriptions.md) | Proton 準備スクリプトで指定 | 2 | 2 |
| [`0072-winewayland-destroy-owned-popups-before-their-parent-role.patch`](0072-winewayland-destroy-owned-popups-before-their-parent-role.md) | Proton 準備スクリプトで指定 | 3 | 3 |
| [`0074-win32u-advertise-sni-menu-sentinel-on-gnome.patch`](0074-win32u-advertise-sni-menu-sentinel-on-gnome.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 4 |
| [`0075-winewayland-add-explicit-force-hdr-override.patch`](0075-winewayland-add-explicit-force-hdr-override.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`winewayland-ignore-steam-desktop-virtual-controller.patch`](winewayland-ignore-steam-desktop-virtual-controller.md) | Proton 準備スクリプトで指定 | 2 | 6 |
| [`winewayland-render-ddb-cursors-to-32bit-dib.patch`](winewayland-render-ddb-cursors-to-32bit-dib.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
