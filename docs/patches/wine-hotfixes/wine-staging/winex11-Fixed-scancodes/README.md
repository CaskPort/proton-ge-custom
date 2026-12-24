<!-- generate_catalog.py: generated -->
# patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/wine-staging/winex11-Fixed-scancodes)。

## 目的と適用順

X11 のキーボードレイアウト・スキャンコードと winecfg の入力設定。補助デバッグ経路と標準経路は別。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 9 件、子ディレクトリを含む: 9 件。
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 3 件
- 標準経路での指定を確認できず: 6 件

### 移植先の補足（主ラベルとは別集計）

- Wine 移植先候補が有効系列に登録（同等性未判定）: 6 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0001-winecfg-Move-input-config-options-to-a-dedicated-tab.patch`](0001-winecfg-Move-input-config-options-to-a-dedicated-tab.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 8 | 18 |
| [`0002-winex11-Always-create-the-HKCU-configuration-registr.patch`](0002-winex11-Always-create-the-HKCU-configuration-registr.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 1 | 3 |
| [`0003-winex11-Write-supported-keyboard-layout-list-in-regi.patch`](0003-winex11-Write-supported-keyboard-layout-list-in-regi.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 3 | 4 |
| [`0004-winecfg-Add-a-keyboard-layout-selection-config-optio.patch`](0004-winecfg-Add-a-keyboard-layout-selection-config-optio.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 3 | 7 |
| [`0005-winex11-Use-the-user-configured-keyboard-layout-if-a.patch`](0005-winex11-Use-the-user-configured-keyboard-layout-if-a.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 3 | 10 |
| [`0006-winecfg-Add-a-keyboard-scancode-detection-toggle-opt.patch`](0006-winecfg-Add-a-keyboard-scancode-detection-toggle-opt.md) | Proton 側は直接適用せず、Wine ピンの同一 blob を指定 | 3 | 5 |
| [`0007-winex11-Use-scancode-high-bit-to-set-KEYEVENTF_EXTEN.patch`](0007-winex11-Use-scancode-high-bit-to-set-KEYEVENTF_EXTEN.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 1 | 3 |
| [`0008-winex11-Support-fixed-X11-keycode-to-scancode-conver.patch`](0008-winex11-Support-fixed-X11-keycode-to-scancode-conver.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 3 | 6 |
| [`0009-winex11-Disable-keyboard-scancode-auto-detection-by-.patch`](0009-winex11-Disable-keyboard-scancode-auto-detection-by-.md) | 標準経路での指定を確認できず / Wine 移植先候補が有効系列に登録（同等性未判定） | 2 | 2 |
