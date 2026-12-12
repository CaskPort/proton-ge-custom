<!-- generate_catalog.py: generated -->
# patches/wine-hotfixes/bluetooth-le のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/bluetooth-le)。

## 目的と適用順

Bluetooth LE GATT / WinRT BLE。Wine ピンの適用後に直下 glob が存在し、同一 blob が両方で指定される例がある。winebth.sys は既定無効。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 8 件、子ディレクトリを含む: 8 件。
- Proton 準備スクリプトで指定: 8 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-winebth.sys-bluetoothapis-windows.devices.bluetooth-.patch`](0001-winebth.sys-bluetoothapis-windows.devices.bluetooth-.md) | Proton 準備スクリプトで指定 | 19 | 111 |
| [`0002-windows.devices.radios-Return-Bluetooth-radios-from-.patch`](0002-windows.devices.radios-Return-Bluetooth-radios-from-.md) | Proton 準備スクリプトで指定 | 3 | 4 |
| [`0003-windows.devices.bluetooth-Add-BluetoothUuidHelper.patch`](0003-windows.devices.bluetooth-Add-BluetoothUuidHelper.md) | Proton 準備スクリプトで指定 | 5 | 7 |
| [`0004-wintypes-Add-DataReader-and-implement-the-DataWriter.patch`](0004-wintypes-Add-DataReader-and-implement-the-DataWriter.md) | Proton 準備スクリプトで指定 | 5 | 11 |
| [`0005-windows.devices.bluetooth-Connect-when-GattSession.M.patch`](0005-windows.devices.bluetooth-Connect-when-GattSession.M.md) | Proton 準備スクリプトで指定 | 1 | 4 |
| [`0006-windows.devices.bluetooth-Wait-for-GATT-service-devi.patch`](0006-windows.devices.bluetooth-Wait-for-GATT-service-devi.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0007-windows.devices.bluetooth-Retry-GATT-connection-fast.patch`](0007-windows.devices.bluetooth-Retry-GATT-connection-fast.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0009-winebth.sys-Define-WIN32_NO_STATUS-after-including-n.patch`](0009-winebth.sys-Define-WIN32_NO_STATUS-after-including-n.md) | Proton 準備スクリプトで指定 | 5 | 5 |
