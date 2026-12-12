<!-- generate_catalog.py: generated -->
# patches/discordrpc/helpers のパッチ

[親ディレクトリ](../README.md) · [パッチ台帳](../../README.md)

基準版の [ソースディレクトリ](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/discordrpc/helpers)。

## 目的と適用順

Steam・UMU ヘルパーと Discord RPC ブリッジの連携。前処理は両ヘルパーを復元してから直下を順に処理する。

個別指定と glob の実際の順序はリンク先のスクリプトに従う。下表の並びはソースパス順で、ビルド時の順序を保証しない。適用・ビルド・ランタイムは再検証していない。

## 適用経路の内訳

- 直下: 2 件、子ディレクトリを含む: 2 件。
- Proton 準備スクリプトで指定: 2 件

## 直下のパッチ

| パッチ | 設定上の適用経路 | ファイル | hunk |
| --- | --- | ---: | ---: |
| [`0002-steam-helper-start-discord-rpc-bridge-service.patch`](0002-steam-helper-start-discord-rpc-bridge-service.md) | Proton 準備スクリプトで指定 | 1 | 2 |
| [`0003-umu-helper-start-discord-rpc-bridge-service.patch`](0003-umu-helper-start-discord-rpc-bridge-service.md) | Proton 準備スクリプトで指定 | 1 | 2 |
