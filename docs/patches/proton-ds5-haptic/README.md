<!-- generate_catalog.py: generated -->
# patches/proton-ds5-haptic のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/proton-ds5-haptic)。

## 目的と適用順

DualSense を中心とした音声・振動・HID とコントローラーの互換性。番号には欠番があり、glob の case 除外を先に適用する。Wine ピン側の系列と重なるものがある。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 195 件、子ディレクトリを含む: 195 件。
- Proton 側で明示除外: 27 件
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 22 件
- Proton 準備スクリプトで指定: 146 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-mmdevapi-setupapi-HACK-Set-MMDevices-properties-in-s.patch`](0001-mmdevapi-setupapi-HACK-Set-MMDevices-properties-in-s.md) | Proton 側で明示除外 | 3 | 16 |
| [`0002-setupapi-Set-DeviceContainers-registry-values-when-c.patch`](0002-setupapi-Set-DeviceContainers-registry-values-when-c.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 3 |
| [`0003-mmdevapi-setupapi-HACK-additionally-set-usb-audio-en.patch`](0003-mmdevapi-setupapi-HACK-additionally-set-usb-audio-en.md) | Proton 準備スクリプトで指定 | 2 | 10 |
| [`0004-xaudio2-faudio-Implement-taking-device-ids-to-create.patch`](0004-xaudio2-faudio-Implement-taking-device-ids-to-create.md) | Proton 側で明示除外 | 7 | 19 |
| [`0005-setupapi-SetupDiGetDeviceRegistryProperty-now-return.patch`](0005-setupapi-SetupDiGetDeviceRegistryProperty-now-return.md) | Proton 側で明示除外 | 1 | 3 |
| [`0006-mmdevapi-Add-PROTON_MMDEV_FAKE_EXCLUSIVE-envvar-for-.patch`](0006-mmdevapi-Add-PROTON_MMDEV_FAKE_EXCLUSIVE-envvar-for-.md) | Proton 側で明示除外 | 2 | 6 |
| [`0007-hid-mmdevapi-full-name-for-DualSense-Wireless-Contro.patch`](0007-hid-mmdevapi-full-name-for-DualSense-Wireless-Contro.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 2 |
| [`0008-faudio-xaudio2-Partially-rewrite-asserts-to-error-ha.patch`](0008-faudio-xaudio2-Partially-rewrite-asserts-to-error-ha.md) | Proton 側で明示除外 | 2 | 26 |
| [`0009-mmdevapi-faudio-xaudio2-Reorganize-create-thread-for.patch`](0009-mmdevapi-faudio-xaudio2-Reorganize-create-thread-for.md) | Proton 側で明示除外 | 3 | 28 |
| [`0010-winepulse-mmdevapi-Add-support-for-hotplugged-audio-.patch`](0010-winepulse-mmdevapi-Add-support-for-hotplugged-audio-.md) | Proton 側で明示除外 | 5 | 45 |
| [`0011-mmdevapi-Call-registered-IMMNotificationClients-when.patch`](0011-mmdevapi-Call-registered-IMMNotificationClients-when.md) | Proton 側で明示除外 | 1 | 10 |
| [`0012-winepulse-mmdevapi-avoid-blocking-delta-hotplug-path.patch`](0012-winepulse-mmdevapi-avoid-blocking-delta-hotplug-path.md) | Proton 側で明示除外 | 2 | 9 |
| [`0013-winepulse-route-dualsense-usb-haptics-to-raw-node.patch`](0013-winepulse-route-dualsense-usb-haptics-to-raw-node.md) | Proton 側で明示除外 | 2 | 26 |
| [`0014-winebus-prefer-hidraw-for-dualsense-hotplug.patch`](0014-winebus-prefer-hidraw-for-dualsense-hotplug.md) | Proton 側で明示除外 | 2 | 8 |
| [`0015-winepulse-refresh-audio-endpoint-deltas-for-ds5-hotplug.patch`](0015-winepulse-refresh-audio-endpoint-deltas-for-ds5-hotplug.md) | Proton 側で明示除外 | 1 | 9 |
| [`0016-winepulse-refresh-ds5-hotplug-only-on-audio-events.patch`](0016-winepulse-refresh-ds5-hotplug-only-on-audio-events.md) | Proton 側で明示除外 | 1 | 9 |
| [`0017-mmdevapi-notify-device-added-when-hotplugged-endpoint.patch`](0017-mmdevapi-notify-device-added-when-hotplugged-endpoint.md) | Proton 側で明示除外 | 1 | 4 |
| [`0018-winebus-remove-hidraw-device-on-fatal-read-error.patch`](0018-winebus-remove-hidraw-device-on-fatal-read-error.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0019-mmdevapi-do-not-preload-persisted-dualsense-audio-endpoints.patch`](0019-mmdevapi-do-not-preload-persisted-dualsense-audio-endpoints.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`0020-winepulse-reconnect-dualsense-mono-speaker-streams.patch`](0020-winepulse-reconnect-dualsense-mono-speaker-streams.md) | Proton 準備スクリプトで指定 | 1 | 17 |
| [`0021-mmdevapi-keep-audio-hotplug-worker-on-current-flow.patch`](0021-mmdevapi-keep-audio-hotplug-worker-on-current-flow.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 2 | 8 |
| [`0022-winepulse-bound-format-probes-during-ds5-hotplug.patch`](0022-winepulse-bound-format-probes-during-ds5-hotplug.md) | Proton 側で明示除外 | 1 | 2 |
| [`0023-winepulse-keep-ds5-mono-hotplug-deltas-pending.patch`](0023-winepulse-keep-ds5-mono-hotplug-deltas-pending.md) | Proton 側で明示除外 | 1 | 8 |
| [`0024-winepulse-keep-audio-hotplug-worker-alive-before-mainloop.patch`](0024-winepulse-keep-audio-hotplug-worker-alive-before-mainloop.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 5 |
| [`0026-mmdevapi-avoid-dualsense-mono-endpoint-readd-churn.patch`](0026-mmdevapi-avoid-dualsense-mono-endpoint-readd-churn.md) | Proton 側で明示除外 | 1 | 5 |
| [`0027-winepulse-skip-unchanged-dualsense-mono-reconnect.patch`](0027-winepulse-skip-unchanged-dualsense-mono-reconnect.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0028-winepulse-refresh-dualsense-mono-only-after-hotplug.patch`](0028-winepulse-refresh-dualsense-mono-only-after-hotplug.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0029-mmdevapi-keep-dualsense-mono-speaker-name-distinct.patch`](0029-mmdevapi-keep-dualsense-mono-speaker-name-distinct.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0031-mmdevapi-skip-dualsense-mono-pnp-audioendpoint.patch`](0031-mmdevapi-skip-dualsense-mono-pnp-audioendpoint.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0033-mmdevapi-cap-overlong-endpoint-property-names.patch`](0033-mmdevapi-cap-overlong-endpoint-property-names.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0034-mmdevapi-hide-dualsense-mono-from-endpoint-collections.patch`](0034-mmdevapi-hide-dualsense-mono-from-endpoint-collections.md) | Proton 準備スクリプトで指定 | 1 | 4 |
| [`0035-winepulse-reconnect-dualsense-pulse-effect-streams.patch`](0035-winepulse-reconnect-dualsense-pulse-effect-streams.md) | Proton 準備スクリプトで指定 | 1 | 15 |
| [`0036-winebus-ignore-duplicate-udev-devnodes.patch`](0036-winebus-ignore-duplicate-udev-devnodes.md) | Proton 側で明示除外 | 1 | 4 |
| [`0038-winepulse-refresh-dualsense-mono-on-speaker-hotplug.patch`](0038-winepulse-refresh-dualsense-mono-on-speaker-hotplug.md) | Proton 準備スクリプトで指定 | 1 | 9 |
| [`0040-winepulse-require-real-dualsense-speaker-streams.patch`](0040-winepulse-require-real-dualsense-speaker-streams.md) | Proton 側で明示除外 | 1 | 5 |
| [`0041-mmdevapi-prioritize-active-dualsense-mono-endpoints.patch`](0041-mmdevapi-prioritize-active-dualsense-mono-endpoints.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0042-mmdevapi-use-generic-dualsense-mono-speaker-name.patch`](0042-mmdevapi-use-generic-dualsense-mono-speaker-name.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0043-mmdevapi-refresh-dualsense-mono-audioendpoint-mapping.patch`](0043-mmdevapi-refresh-dualsense-mono-audioendpoint-mapping.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0044-mmdevapi-drop-stale-dualsense-mono-endpoints-on-hotplug.patch`](0044-mmdevapi-drop-stale-dualsense-mono-endpoints-on-hotplug.md) | Proton 準備スクリプトで指定 | 2 | 12 |
| [`0046-mmdevapi-hide-dualsense-mono-after-activation.patch`](0046-mmdevapi-hide-dualsense-mono-after-activation.md) | Proton 準備スクリプトで指定 | 2 | 4 |
| [`0047-winepulse-retarget-live-dualsense-mono-streams.patch`](0047-winepulse-retarget-live-dualsense-mono-streams.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0048-winepulse-retarget-dualsense-mono-on-write.patch`](0048-winepulse-retarget-dualsense-mono-on-write.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0049-winepulse-retarget-dualsense-mono-only-after-speaker-add.patch`](0049-winepulse-retarget-dualsense-mono-only-after-speaker-add.md) | Proton 準備スクリプトで指定 | 1 | 5 |
| [`0050-mmdevapi-filter-hidden-dualsense-mono-in-existing-collections.patch`](0050-mmdevapi-filter-hidden-dualsense-mono-in-existing-collections.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0051-mmdevapi-remove-dualsense-pnp-audioendpoint-after-activation.patch`](0051-mmdevapi-remove-dualsense-pnp-audioendpoint-after-activation.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0052-winepulse-bind-dualsense-mono-only-to-speaker-sink.patch`](0052-winepulse-bind-dualsense-mono-only-to-speaker-sink.md) | Proton 準備スクリプトで指定 | 1 | 6 |
| [`0053-mmdevapi-detach-activated-dualsense-mono-endpoints.patch`](0053-mmdevapi-detach-activated-dualsense-mono-endpoints.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0054-winepulse-process-dualsense-render-before-capture.patch`](0054-winepulse-process-dualsense-render-before-capture.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0055-winepulse-defer-dualsense-capture-until-render.patch`](0055-winepulse-defer-dualsense-capture-until-render.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0056-winepulse-dont-starve-current-hotplug-flow.patch`](0056-winepulse-dont-starve-current-hotplug-flow.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0057-mmdevapi-wait-for-pending-dualsense-render-hotplug.patch`](0057-mmdevapi-wait-for-pending-dualsense-render-hotplug.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 4 |
| [`0058-winepulse-retarget-dualsense-mono-on-any-render-hotplug.patch`](0058-winepulse-retarget-dualsense-mono-on-any-render-hotplug.md) | Proton 準備スクリプトで指定 | 1 | 11 |
| [`0059-mmdevapi-resignal-dualsense-mono-after-hotplug-batch.patch`](0059-mmdevapi-resignal-dualsense-mono-after-hotplug-batch.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0060-winepulse-register-selected-dualsense-mono-sinks.patch`](0060-winepulse-register-selected-dualsense-mono-sinks.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0061-winepulse-use-stable-dualsense-mono-endpoint-id.patch`](0061-winepulse-use-stable-dualsense-mono-endpoint-id.md) | Proton 準備スクリプトで指定 | 1 | 7 |
| [`0062-mmdevapi-keep-dualsense-mono-logical-endpoint-on-disconnect.patch`](0062-mmdevapi-keep-dualsense-mono-logical-endpoint-on-disconnect.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0063-winepulse-classify-dualsense-speaker-sinks-before-haptic-targets.patch`](0063-winepulse-classify-dualsense-speaker-sinks-before-haptic-targets.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0064-winepulse-skip-unchanged-dualsense-mono-retargets.patch`](0064-winepulse-skip-unchanged-dualsense-mono-retargets.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0065-winepulse-keep-raw-dualsense-speaker-endpoint-ids-model-specific.patch`](0065-winepulse-keep-raw-dualsense-speaker-endpoint-ids-model-specific.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0066-winepulse-detect-dualsense-speaker-hotplug-by-pulse-name.patch`](0066-winepulse-detect-dualsense-speaker-hotplug-by-pulse-name.md) | Proton 準備スクリプトで指定 | 1 | 4 |
| [`0067-mmdevapi-reactivate-hidden-dualsense-mono-endpoint-on-hotplug.patch`](0067-mmdevapi-reactivate-hidden-dualsense-mono-endpoint-on-hotplug.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0068-mmdevapi-resignal-dualsense-mono-before-ending-render-hotplug.patch`](0068-mmdevapi-resignal-dualsense-mono-before-ending-render-hotplug.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0069-winepulse-retarget-dualsense-mono-after-committing-hotplug.patch`](0069-winepulse-retarget-dualsense-mono-after-committing-hotplug.md) | Proton 準備スクリプトで指定 | 1 | 5 |
| [`0070-winepulse-do-not-retarget-dualsense-mono-from-refresh-helper.patch`](0070-winepulse-do-not-retarget-dualsense-mono-from-refresh-helper.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0071-winepulse-track-dualsense-speaker-streams-by-sink.patch`](0071-winepulse-track-dualsense-speaker-streams-by-sink.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0072-winepulse-prefer-new-dualsense-speaker-on-retarget.patch`](0072-winepulse-prefer-new-dualsense-speaker-on-retarget.md) | Proton 準備スクリプトで指定 | 1 | 10 |
| [`0073-winepulse-force-preferred-dualsense-mono-retarget.patch`](0073-winepulse-force-preferred-dualsense-mono-retarget.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0074-mmdevapi-resignal-matching-dualsense-mono-endpoint.patch`](0074-mmdevapi-resignal-matching-dualsense-mono-endpoint.md) | Proton 準備スクリプトで指定 | 2 | 10 |
| [`0075-winepulse-retarget-dualsense-mono-writes-to-last-speaker.patch`](0075-winepulse-retarget-dualsense-mono-writes-to-last-speaker.md) | Proton 準備スクリプトで指定 | 1 | 5 |
| [`0076-mmdevapi-retire-old-hidden-dualsense-mono-endpoints.patch`](0076-mmdevapi-retire-old-hidden-dualsense-mono-endpoints.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0078-winepulse-use-stable-dualsense-edge-mono-endpoint-id.patch`](0078-winepulse-use-stable-dualsense-edge-mono-endpoint-id.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0079-add-dualshock-to-sony-controller-speaker-path.patch`](0079-add-dualshock-to-sony-controller-speaker-path.md) | Proton 準備スクリプトで指定 | 2 | 9 |
| [`0080-mmdevapi-keep-dualsense-mono-endpoint-active-on-unplug.patch`](0080-mmdevapi-keep-dualsense-mono-endpoint-active-on-unplug.md) | Proton 準備スクリプトで指定 | 1 | 8 |
| [`0081-mmdevapi-keep-dualsense-mono-audioendpoint-skipped.patch`](0081-mmdevapi-keep-dualsense-mono-audioendpoint-skipped.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0082-mmdevapi-keep-real-dualsense-mono-speaker-name.patch`](0082-mmdevapi-keep-real-dualsense-mono-speaker-name.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0083-winepulse-keep-standard-sony-mono-endpoint-id-stable.patch`](0083-winepulse-keep-standard-sony-mono-endpoint-id-stable.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0084-winepulse-use-hifi-id-for-standard-sony-mono-endpoint.patch`](0084-winepulse-use-hifi-id-for-standard-sony-mono-endpoint.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0085-mmdevapi-register-fresh-dualsense-mono-audioendpoint.patch`](0085-mmdevapi-register-fresh-dualsense-mono-audioendpoint.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0086-mmdevapi-winepulse-forget-sony-controller-endpoints-on-disconnect.patch`](0086-mmdevapi-winepulse-forget-sony-controller-endpoints-on-disconnect.md) | Proton 準備スクリプトで指定 | 1 | 15 |
| [`0088-mmdevapi-resignal-fresh-sony-mono-endpoints-after-hotplug-settles.patch`](0088-mmdevapi-resignal-fresh-sony-mono-endpoints-after-hotplug-settles.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0089-mmdevapi-resignal-current-default-after-sony-mono-hotplug.patch`](0089-mmdevapi-resignal-current-default-after-sony-mono-hotplug.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0090-mmdevapi-prefer-visible-sony-mono-endpoints-before-default.patch`](0090-mmdevapi-prefer-visible-sony-mono-endpoints-before-default.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0091-mmdevapi-give-dualshock-mono-hotplug-a-second-settle-pass.patch`](0091-mmdevapi-give-dualshock-mono-hotplug-a-second-settle-pass.md) | Proton 準備スクリプトで指定 | 1 | 5 |
| [`0092-winepulse-retarget-live-sony-controller-speaker-streams.patch`](0092-winepulse-retarget-live-sony-controller-speaker-streams.md) | Proton 準備スクリプトで指定 | 1 | 6 |
| [`0093-mmdevapi-give-dualshock-speaker-a-stable-controller-name.patch`](0093-mmdevapi-give-dualshock-speaker-a-stable-controller-name.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0094-mmdevapi-refresh-stale-collections-with-current-sony-speaker.patch`](0094-mmdevapi-refresh-stale-collections-with-current-sony-speaker.md) | Proton 準備スクリプトで指定 | 1 | 5 |
| [`0095-mmdevapi-mimic-sony-speaker-replug-after-hotplug-settles.patch`](0095-mmdevapi-mimic-sony-speaker-replug-after-hotplug-settles.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0096-mmdevapi-publish-sony-speaker-interface-before-hotplug-notify.patch`](0096-mmdevapi-publish-sony-speaker-interface-before-hotplug-notify.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0097-winepulse-keep-sony-speaker-routing-exact.patch`](0097-winepulse-keep-sony-speaker-routing-exact.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0098-mmdevapi-replay-sony-hid-after-speaker-publication.patch`](0098-mmdevapi-replay-sony-hid-after-speaker-publication.md) | Proton 準備スクリプトで指定 | 6 | 15 |
| [`0099-sechost-release-sony-hid-after-speaker-in-all-processes.patch`](0099-sechost-release-sony-hid-after-speaker-in-all-processes.md) | Proton 準備スクリプトで指定 | 1 | 5 |
| [`0100-mmdevapi-notify-sony-speaker-after-local-hid-dispatch.patch`](0100-mmdevapi-notify-sony-speaker-after-local-hid-dispatch.md) | Proton 準備スクリプトで指定 | 2 | 9 |
| [`0101-mmdevapi-release-sony-hid-after-complete-audio-hotplug.patch`](0101-mmdevapi-release-sony-hid-after-complete-audio-hotplug.md) | Proton 準備スクリプトで指定 | 1 | 5 |
| [`0102-setupapi-fail-SetupDiGetDeviceInterfaceAlias-instead-of-aborting.patch`](0102-setupapi-fail-SetupDiGetDeviceInterfaceAlias-instead-of-aborting.md) | Proton 準備スクリプトで指定 | 2 | 2 |
| [`0103-mmdevapi-setupapi-scope-fake-ks-audio-interfaces-to-mhwilds.patch`](0103-mmdevapi-setupapi-scope-fake-ks-audio-interfaces-to-mhwilds.md) | Proton 準備スクリプトで指定 | 2 | 4 |
| [`0104-mmdevapi-keep-live-sony-speaker-collection-count-consistent.patch`](0104-mmdevapi-keep-live-sony-speaker-collection-count-consistent.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0105-mmdevapi-keep-projected-sony-speaker-stable-during-enumeration.patch`](0105-mmdevapi-keep-projected-sony-speaker-stable-during-enumeration.md) | Proton 準備スクリプトで指定 | 1 | 7 |
| [`0106-winmm-compact-successfully-enumerated-mmdevices.patch`](0106-winmm-compact-successfully-enumerated-mmdevices.md) | Proton 側で明示除外 | 1 | 6 |
| [`0107-winebus-optionally-map-sony-hidraw-devices-to-xinput.patch`](0107-winebus-optionally-map-sony-hidraw-devices-to-xinput.md) | Proton 側で明示除外 | 1 | 2 |
| [`0108-xinput-map-native-sony-hid-reports-correctly.patch`](0108-xinput-map-native-sony-hid-reports-correctly.md) | Proton 側で明示除外 | 2 | 13 |
| [`0109-hid-mmdevapi-optionally-use-windows-sony-controller-names.patch`](0109-hid-mmdevapi-optionally-use-windows-sony-controller-names.md) | Proton 準備スクリプトで指定 | 3 | 7 |
| [`0110-mmdevapi-optionally-keep-sony-speaker-endpoint-visible.patch`](0110-mmdevapi-optionally-keep-sony-speaker-endpoint-visible.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0111-mmdevapi-winepulse-retire-stale-sony-audio-endpoints.patch`](0111-mmdevapi-winepulse-retire-stale-sony-audio-endpoints.md) | Proton 準備スクリプトで指定 | 2 | 8 |
| [`0112-sechost-resolve-sony-hid-container-through-usb-parent.patch`](0112-sechost-resolve-sony-hid-container-through-usb-parent.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0113-winepulse-keep-open-dualsense-haptic-pcm-across-pulse-churn.patch`](0113-winepulse-keep-open-dualsense-haptic-pcm-across-pulse-churn.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0114-winepulse-prefer-dualsense-non-event-haptic-stream.patch`](0114-winepulse-prefer-dualsense-non-event-haptic-stream.md) | Proton 準備スクリプトで指定 | 1 | 5 |
| [`0115-winepulse-request-aux-channels-for-pipewire-dualsense.patch`](0115-winepulse-request-aux-channels-for-pipewire-dualsense.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0116-winepulse-retarget-pipewire-dualsense-streams-on-hotplug.patch`](0116-winepulse-retarget-pipewire-dualsense-streams-on-hotplug.md) | Proton 準備スクリプトで指定 | 1 | 19 |
| [`0117-winepulse-retarget-all-sony-effect-streams-on-hotplug.patch`](0117-winepulse-retarget-all-sony-effect-streams-on-hotplug.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0118-winepulse-retarget-sony-effect-streams-to-direct-alsa.patch`](0118-winepulse-retarget-sony-effect-streams-to-direct-alsa.md) | Proton 準備スクリプトで指定 | 1 | 7 |
| [`0120-winepulse-isolate-opt-in-sony-haptic-retargeting.patch`](0120-winepulse-isolate-opt-in-sony-haptic-retargeting.md) | Proton 準備スクリプトで指定 | 1 | 7 |
| [`0121-sechost-limit-sony-parent-fallback-to-opt-in-audio-path.patch`](0121-sechost-limit-sony-parent-fallback-to-opt-in-audio-path.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0122-winepulse-keep-default-sony-endpoint-discovery-fresh.patch`](0122-winepulse-keep-default-sony-endpoint-discovery-fresh.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0123-mmdevapi-keep-default-sony-endpoint-cleanup.patch`](0123-mmdevapi-keep-default-sony-endpoint-cleanup.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0124-ds5-isolate-alternate-audio-path-from-default-hotplug.patch`](0124-ds5-isolate-alternate-audio-path-from-default-hotplug.md) | Proton 準備スクリプトで指定 | 2 | 7 |
| [`0125-setupapi-wait-for-sony-speaker-before-enumerating-hid.patch`](0125-setupapi-wait-for-sony-speaker-before-enumerating-hid.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0126-ds5-auto-select-windows-sony-audio-mode.patch`](0126-ds5-auto-select-windows-sony-audio-mode.md) | Proton 準備スクリプトで指定 | 7 | 16 |
| [`0127-xinput-identify-sony-fallback-as-xbox-controller.patch`](0127-xinput-identify-sony-fallback-as-xbox-controller.md) | Proton 側で明示除外 | 1 | 1 |
| [`0128-xinput-translate-sony-fallback-rumble.patch`](0128-xinput-translate-sony-fallback-rumble.md) | Proton 準備スクリプトで指定 | 3 | 9 |
| [`0129-winebus-optionally-spoof-dualsense-as-dualshock4.patch`](0129-winebus-optionally-spoof-dualsense-as-dualshock4.md) | Proton 準備スクリプトで指定 | 3 | 25 |
| [`0130-mmdevapi-preserve-fake-exclusive-event-timing.patch`](0130-mmdevapi-preserve-fake-exclusive-event-timing.md) | Proton 側で明示除外 | 1 | 9 |
| [`0131-winepulse-route-s16-dualsense-haptic-streams.patch`](0131-winepulse-route-s16-dualsense-haptic-streams.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 4 |
| [`0132-winebus-initialize-dualsense-speaker-for-raw-haptics.patch`](0132-winebus-initialize-dualsense-speaker-for-raw-haptics.md) | Proton 側で明示除外 | 1 | 3 |
| [`0133-winebus-preserve-dualsense-speaker-route.patch`](0133-winebus-preserve-dualsense-speaker-route.md) | Proton 側で明示除外 | 1 | 2 |
| [`0134-winepulse-trace-dualsense-raw-pcm-channels.patch`](0134-winepulse-trace-dualsense-raw-pcm-channels.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0135-mmdevapi-use-native-sony-controller-audio-name.patch`](0135-mmdevapi-use-native-sony-controller-audio-name.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0136-xaudio2-trace-controller-audio-routing.patch`](0136-xaudio2-trace-controller-audio-routing.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 22 |
| [`0137-winepulse-keep-connected-haptics-on-endpoint-churn.patch`](0137-winepulse-keep-connected-haptics-on-endpoint-churn.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0138-winepulse-split-dualsense-speaker-and-haptic-channels.patch`](0138-winepulse-split-dualsense-speaker-and-haptic-channels.md) | Proton 準備スクリプトで指定 | 1 | 5 |
| [`0139-mmdevapi-use-stable-dualsense-ids-for-split-audio.patch`](0139-mmdevapi-use-stable-dualsense-ids-for-split-audio.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0140-mmdevapi-enable-death-stranding-controller-effects.patch`](0140-mmdevapi-enable-death-stranding-controller-effects.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`0141-mmdevapi-gate-death-stranding-controller-effects.patch`](0141-mmdevapi-gate-death-stranding-controller-effects.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`0142-mmdevapi-select-death-stranding-controller-output-safely.patch`](0142-mmdevapi-select-death-stranding-controller-output-safely.md) | Proton 準備スクリプトで指定 | 3 | 9 |
| [`0143-xaudio2-trace-controller-source-buffer-peaks.patch`](0143-xaudio2-trace-controller-source-buffer-peaks.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 2 |
| [`0144-mmdevapi-enable-death-stranding-bb-speaker.patch`](0144-mmdevapi-enable-death-stranding-bb-speaker.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0145-winepulse-split-dualsense-speaker-output.patch`](0145-winepulse-split-dualsense-speaker-output.md) | Proton 準備スクリプトで指定 | 1 | 19 |
| [`0146-mmdevapi-preapply-death-stranding-output-selection.patch`](0146-mmdevapi-preapply-death-stranding-output-selection.md) | Proton 準備スクリプトで指定 | 1 | 5 |
| [`0147-winepulse-pace-split-dualsense-stream-logically.patch`](0147-winepulse-pace-split-dualsense-stream-logically.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0148-winepulse-queue-split-dualsense-speaker-audio.patch`](0148-winepulse-queue-split-dualsense-speaker-audio.md) | Proton 準備スクリプトで指定 | 1 | 7 |
| [`0149-winebus-send-separate-dualsense-speaker-route.patch`](0149-winebus-send-separate-dualsense-speaker-route.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 4 |
| [`0150-winepulse-select-dualsense-speaker-after-raw-pcm-open.patch`](0150-winepulse-select-dualsense-speaker-after-raw-pcm-open.md) | Proton 準備スクリプトで指定 | 1 | 8 |
| [`0151-winepulse-route-death-stranding-speaker-through-raw-pcm.patch`](0151-winepulse-route-death-stranding-speaker-through-raw-pcm.md) | Proton 準備スクリプトで指定 | 1 | 9 |
| [`0152-mmdevapi-enable-death-stranding-environment-safely.patch`](0152-mmdevapi-enable-death-stranding-environment-safely.md) | Proton 準備スクリプトで指定 | 2 | 10 |
| [`0153-kernelbase-trace-death-stranding-environment-rtpc.patch`](0153-kernelbase-trace-death-stranding-environment-rtpc.md) | Proton 準備スクリプトで指定 | 2 | 4 |
| [`0154-kernelbase-enable-death-stranding-environment-state.patch`](0154-kernelbase-enable-death-stranding-environment-state.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0155-kernelbase-enable-death-stranding-environment-rtpc.patch`](0155-kernelbase-enable-death-stranding-environment-rtpc.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0156-kernelbase-trace-death-stranding-environment-events.patch`](0156-kernelbase-trace-death-stranding-environment-events.md) | Proton 準備スクリプトで指定 | 1 | 7 |
| [`0157-kernelbase-trace-death-stranding-environment-routing.patch`](0157-kernelbase-trace-death-stranding-environment-routing.md) | Proton 準備スクリプトで指定 | 1 | 8 |
| [`0158-kernelbase-trace-death-stranding-output-routing.patch`](0158-kernelbase-trace-death-stranding-output-routing.md) | Proton 準備スクリプトで指定 | 1 | 8 |
| [`0159-kernelbase-route-death-stranding-footsteps-to-controller.patch`](0159-kernelbase-route-death-stranding-footsteps-to-controller.md) | Proton 準備スクリプトで指定 | 1 | 4 |
| [`0160-xinput-expose-live-sony-product-to-steam-input.patch`](0160-xinput-expose-live-sony-product-to-steam-input.md) | Proton 準備スクリプトで指定 | 2 | 3 |
| [`0161-xinput-expose-live-controller-vid-pid.patch`](0161-xinput-expose-live-controller-vid-pid.md) | Proton 準備スクリプトで指定 | 2 | 3 |
| [`0162-mmdevapi-detect-direct-profile-sony-audio-mode.patch`](0162-mmdevapi-detect-direct-profile-sony-audio-mode.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0163-winepulse-route-direct-profile-through-pipewire.patch`](0163-winepulse-route-direct-profile-through-pipewire.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0164-ds5-make-death-stranding-audio-profile-independent.patch`](0164-ds5-make-death-stranding-audio-profile-independent.md) | Proton 準備スクリプトで指定 | 6 | 13 |
| [`0165-winepulse-retarget-sony-effects-on-profile-change.patch`](0165-winepulse-retarget-sony-effects-on-profile-change.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0166-ds5-separate-death-stranding-environment-override.patch`](0166-ds5-separate-death-stranding-environment-override.md) | Proton 準備スクリプトで指定 | 2 | 7 |
| [`0167-winepulse-retarget-sony-effects-during-device-refresh.patch`](0167-winepulse-retarget-sony-effects-during-device-refresh.md) | Proton 準備スクリプトで指定 | 1 | 4 |
| [`0168-mmdevapi-keep-sony-endpoint-id-across-profile-changes.patch`](0168-mmdevapi-keep-sony-endpoint-id-across-profile-changes.md) | Proton 準備スクリプトで指定 | 1 | 7 |
| [`0169-mmdevapi-keep-sony-streams-alive-across-profile-replacement.patch`](0169-mmdevapi-keep-sony-streams-alive-across-profile-replacement.md) | Proton 準備スクリプトで指定 | 1 | 10 |
| [`0170-mmdevapi-update-sony-profile-endpoints-in-place.patch`](0170-mmdevapi-update-sony-profile-endpoints-in-place.md) | Proton 準備スクリプトで指定 | 1 | 10 |
| [`0171-mmdevapi-drop-stale-sony-profile-backend-names.patch`](0171-mmdevapi-drop-stale-sony-profile-backend-names.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0172-ds5-refresh-delayed-render-profile-after-capture.patch`](0172-ds5-refresh-delayed-render-profile-after-capture.md) | Proton 準備スクリプトで指定 | 2 | 7 |
| [`0173-ds5-select-windows-audio-mode-on-native-stream.patch`](0173-ds5-select-windows-audio-mode-on-native-stream.md) | Proton 準備スクリプトで指定 | 5 | 17 |
| [`0174-mmdevapi-keep-sony-speaker-identity-in-direct-profile.patch`](0174-mmdevapi-keep-sony-speaker-identity-in-direct-profile.md) | Proton 準備スクリプトで指定 | 1 | 8 |
| [`0175-winebus-optionally-spoof-dualshock4-v2-as-v1.patch`](0175-winebus-optionally-spoof-dualshock4-v2-as-v1.md) | Proton 準備スクリプトで指定 | 3 | 24 |
| [`0177-winebus-prefer-hidraw-for-dualshock4.patch`](0177-winebus-prefer-hidraw-for-dualshock4.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0182-winebus-match-dualsense-hotplug-by-physical-identity.patch`](0182-winebus-match-dualsense-hotplug-by-physical-identity.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0183-winebus-generalize-hatswitch-encoding.patch`](0183-winebus-generalize-hatswitch-encoding.md) | Proton 準備スクリプトで指定 | 3 | 13 |
| [`0184-winepulse-align-death-stranding-speaker-with-active-haptics.patch`](0184-winepulse-align-death-stranding-speaker-with-active-haptics.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0185-winepulse-bind-sony-effects-to-physical-controller.patch`](0185-winepulse-bind-sony-effects-to-physical-controller.md) | Proton 準備スクリプトで指定 | 1 | 6 |
| [`0186-winepulse-keep-shared-sony-speaker-on-one-physical-controller.patch`](0186-winepulse-keep-shared-sony-speaker-on-one-physical-controller.md) | Proton 準備スクリプトで指定 | 2 | 9 |
| [`0187-ds5-publish-simultaneous-sony-controllers-separately.patch`](0187-ds5-publish-simultaneous-sony-controllers-separately.md) | Proton 準備スクリプトで指定 | 2 | 13 |
| [`0188-mmdevapi-propagate-sony-mode-to-mix-format.patch`](0188-mmdevapi-propagate-sony-mode-to-mix-format.md) | Proton 準備スクリプトで指定 | 5 | 7 |
| [`0189-winepulse-align-canonical-sony-endpoint-with-hid-order.patch`](0189-winepulse-align-canonical-sony-endpoint-with-hid-order.md) | Proton 準備スクリプトで指定 | 1 | 6 |
| [`0190-winepulse-pair-speaker-effects-with-active-controller.patch`](0190-winepulse-pair-speaker-effects-with-active-controller.md) | Proton 準備スクリプトで指定 | 1 | 4 |
| [`0191-route-sony-effects-by-active-hid-controller.patch`](0191-route-sony-effects-by-active-hid-controller.md) | Proton 準備スクリプトで指定 | 4 | 18 |
| [`0192-winebus-expose-vitapad-as-dualshock4.patch`](0192-winebus-expose-vitapad-as-dualshock4.md) | Proton 準備スクリプトで指定 | 3 | 11 |
| [`0193-winepulse-prefer-public-quad-sinks-for-sony-split-audio.patch`](0193-winepulse-prefer-public-quad-sinks-for-sony-split-audio.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 3 |
| [`0194-winepulse-preserve-dualshock4-speaker-mix-format.patch`](0194-winepulse-preserve-dualshock4-speaker-mix-format.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0195-xinput-keep-player-one-connected-across-hotplug.patch`](0195-xinput-keep-player-one-connected-across-hotplug.md) | Proton 準備スクリプトで指定 | 2 | 11 |
| [`0196-user32-refresh-diablo-iv-startup-dualsense.patch`](0196-user32-refresh-diablo-iv-startup-dualsense.md) | Proton 側で明示除外 | 2 | 5 |
| [`0197-xinput-automatic-sony-fallback-with-native-takeover.patch`](0197-xinput-automatic-sony-fallback-with-native-takeover.md) | Proton 準備スクリプトで指定 | 6 | 53 |
| [`0198-dinput-identify-forced-sony-xinput-companion-as-xbox.patch`](0198-dinput-identify-forced-sony-xinput-companion-as-xbox.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0199-dinput-identify-active-automatic-sony-xinput-fallback.patch`](0199-dinput-identify-active-automatic-sony-xinput-fallback.md) | Proton 準備スクリプトで指定 | 3 | 5 |
| [`0200-xinput-do-not-treat-steam-discovery-hints-as-ownership.patch`](0200-xinput-do-not-treat-steam-discovery-hints-as-ownership.md) | Proton 準備スクリプトで指定 | 1 | 1 |
| [`0201-xinput-allow-automatic-sony-discovery-for-persistent-slots.patch`](0201-xinput-allow-automatic-sony-discovery-for-persistent-slots.md) | Proton 準備スクリプトで指定 | 1 | 3 |
| [`0202-dinput-exclude-generic-reads-from-sony-native-takeover.patch`](0202-dinput-exclude-generic-reads-from-sony-native-takeover.md) | Proton 準備スクリプトで指定 | 5 | 9 |
| [`0203-xinput-avoid-speaker-waits-during-sony-hotplug.patch`](0203-xinput-avoid-speaker-waits-during-sony-hotplug.md) | Proton 準備スクリプトで指定 | 6 | 7 |
| [`0204-xinput-do-not-rescan-for-private-controller-metadata.patch`](0204-xinput-do-not-rescan-for-private-controller-metadata.md) | Proton 準備スクリプトで指定 | 1 | 4 |
| [`0205-mmdevapi-refresh-death-stranding-default-speaker-on-hotplug.patch`](0205-mmdevapi-refresh-death-stranding-default-speaker-on-hotplug.md) | Proton 準備スクリプトで指定 | 1 | 6 |
| [`0206-mmdevapi-restore-mhwilds-sony-usb-audio-discovery.patch`](0206-mmdevapi-restore-mhwilds-sony-usb-audio-discovery.md) | Proton 準備スクリプトで指定 | 1 | 4 |
| [`0207-mmdevapi-preserve-shared-sony-endpoint-properties-on-startup.patch`](0207-mmdevapi-preserve-shared-sony-endpoint-properties-on-startup.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 1 |
| [`0208-xinput-throttle-sony-hid-rescans-from-public-calls.patch`](0208-xinput-throttle-sony-hid-rescans-from-public-calls.md) | Proton 準備スクリプトで指定 | 1 | 7 |
| [`0209-sony-fix-bluetooth-dualshock4-xinput-rumble.patch`](0209-sony-fix-bluetooth-dualshock4-xinput-rumble.md) | Proton 準備スクリプトで指定 | 6 | 10 |
