<!-- generate_catalog.py: generated -->
# ntdll-srwlock-skip-needless-shared-release-wake.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/ntdll-srwlock-skip-needless-shared-release-wake.patch`](../../../../patches/wine-hotfixes/pending/ntdll-srwlock-skip-needless-shared-release-wake.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/ntdll-srwlock-skip-needless-shared-release-wake.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: 未分類
- 原文の表題: `[PATCH] ntdll: Don't wake exclusive waiters in RtlReleaseSRWLockShared() if there are none.`
- ヘッダー記載のコミット ID: `f1a25ff823ae58d12aa44dbd37205181e8e2f6a2`
- ヘッダー記載の日付: `2026-10-15T20:53:20+02:00`
- Git blob: `991b7be803bfe4098da2eeab00137390853ec677`

**パッチの意図（表題の記述）:** `ntdll: Don't wake exclusive waiters in RtlReleaseSRWLockShared() if there are none.`

## 適用経路

**Proton 側は直接適用せず、Wine ピンの同一 blob を指定**（設定の静的確認）。
- Wine ピンに同一 blob: [`patches/ge-pending-ntdll-srwlock-skip-needless-shared-release-wake/0001-ntdll-srwlock-skip-needless-shared-release-wake.patch`](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-ntdll-srwlock-skip-needless-shared-release-wake/0001-ntdll-srwlock-skip-needless-shared-release-wake.patch)（[series.conf:112](https://github.com/FurDra64/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L112) で指定）。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 1 件。
  - `dlls/ntdll/sync.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
