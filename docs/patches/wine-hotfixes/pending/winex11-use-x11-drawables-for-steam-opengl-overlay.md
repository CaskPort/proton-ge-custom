<!-- generate_catalog.py: generated -->
# winex11-use-x11-drawables-for-steam-opengl-overlay.patch

[ディレクトリの説明](README.md) · [パッチ台帳](../../README.md)

## 出典と意図

- ファイル: [`patches/wine-hotfixes/pending/winex11-use-x11-drawables-for-steam-opengl-overlay.patch`](../../../../patches/wine-hotfixes/pending/winex11-use-x11-drawables-for-steam-opengl-overlay.patch) ([基準版](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/wine-hotfixes/pending/winex11-use-x11-drawables-for-steam-opengl-overlay.patch))
- カテゴリ（所属）: `patches/wine-hotfixes/pending`
- タグ（所属・変更パスから分類）: `x11`
- 原文の表題: `[PATCH] winex11: Use X11 drawables with the Steam OpenGL overlay.`
- ヘッダー記載のコミット ID: 不明（記載なし、またはゼロのプレースホルダー）
- ヘッダー記載の日付: `2026-08-23T00:00:00-06:00`
- Git blob: `0a84b8f7ccf59ec514d5d3ad6370c1863fe2b684`

**パッチの意図（表題の記述）:** `winex11: Use X11 drawables with the Steam OpenGL overlay.`

## 適用経路

**標準経路での指定を確認できず**（設定の静的確認）。
- 固定 Wine コミットの patches/ 配下に同一 blob はない。別の版や上流で同等の変更が入っているかは未確認。

### Wine 移植元の記載（直接適用とは独立）
- [`patches/ge-pending-winex11-use-x11-drawables-for-steam-opengl-overlay/definition`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-winex11-use-x11-drawables-for-steam-opengl-overlay/definition#L2)（元ファイルを明記、blob `ac9566502a22049d104aad20ee3e60df81100b87`、[series.conf:68](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/series.conf#L68) で指定）。
  - 系列内の移植先: [`patches/ge-pending-winex11-use-x11-drawables-for-steam-opengl-overlay/0001-winex11-use-x11-drawables-for-steam-opengl-overlay.patch`](https://github.com/CaskPort/wine/blob/970db1881e1d5924d58f68cccac453587b149c75/patches/ge-pending-winex11-use-x11-drawables-for-steam-opengl-overlay/0001-winex11-use-x11-drawables-for-steam-opengl-overlay.patch)、blob `34f7f35bb7cd454c02a7025472e49004b1539b90`。
  - 順序付き変更パス・追加削除行の静的照合: 不一致（hunk 4→4、変更行 23→23）。
  - 機能同等性、適用、ビルド、実行結果は未検証。

## 差分の範囲

- 対象ファイル: 1 件。テキストの変更ブロック（hunk）: 4 件。
  - `dlls/winex11.drv/opengl.c`

## 検証範囲

このページでは追跡ファイル・差分構造・適用指定だけを確認した。適用成功、ビルド成功、Steam・ゲームでの動作はこのページの根拠に含めない。
