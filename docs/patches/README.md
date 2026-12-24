<!-- generate_catalog.py: generated -->
# Proton パッチ台帳

- 基準: [CaskPort/proton-ge-custom のソース](https://github.com/CaskPort/proton-ge-custom/tree/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches)（`5fb10f6e657045ca5b59b74c395860d6f1b9098f`）
- Wine サブモジュール: `970db1881e1d5924d58f68cccac453587b149c75`。別リポジトリの .patch はこの台帳の件数に含めない。
- 検索用データ: [catalog.json](catalog.json)。カテゴリ・タグは所属と変更パスによる分類。ヘッダーの日付は記録値で、公開日や動作確認日ではない。
- 対象: Git が追跡する通常ファイルの .patch 402 件、patches/ 自体を含むディレクトリ 38 件（配下 37 件）。
- 未追跡ファイル、シンボリックリンク、サブモジュール内部、patches/ 外は対象外。

## 適用状況の読み方

設定を読み取った結果であり、適用・ビルド・配布・動作を実行して確かめた結果ではない。「標準経路での指定を確認できず」は削除推奨や上流未対応を意味しない。Wine ピンの patches/ 配下の全追跡通常 .patch と Git blob を照合する。改変版や機能上同等の変更は断定しない。

主ラベルが「標準経路での指定を確認できず」の行を対象に、直接指定・同一 blob とは別に Wine の definition の明示的な移植元記述、series.conf の有効行・順番と直下候補を記録する。ディレクトリ記述は系列の由来であり、個々の関係は同名候補まで確認する。根拠は同じ固定コミットの [公開 Wine リポジトリ](https://github.com/CaskPort/wine/tree/970db1881e1d5924d58f68cccac453587b149c75/patches)。catalog.json の wine_port_status / wine_port_targets はこの補足軸であり、同等性・適用成功・ランタイムの判定ではない。

Wine ピンの系列は [`patches/protonprep-valve-staging.sh:246`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/patches/protonprep-valve-staging.sh#L246) で先に指定される。基準 CI は [`.github/workflows/_job_build.yml:57`](https://github.com/CaskPort/proton-ge-custom/blob/5fb10f6e657045ca5b59b74c395860d6f1b9098f/.github/workflows/_job_build.yml#L57) で準備コマンドの失敗をマスクするため、ジョブの緑だけでは個別適用の証明にならない。

下の件数は主ラベルで集計。明示除外と Wine ピンでの指定は同時に成立し得るため、その場合は Wine ピンを主ラベルにして両方を個別ページに記載する。

## 適用経路の内訳

- 直下: 0 件、子ディレクトリを含む: 402 件。
- Makefile の対象ビルドで指定: 2 件
- Proton 側で明示除外: 35 件
- Proton 側は直接適用せず、Wine ピンの同一 blob を指定: 73 件
- Proton 準備スクリプトで指定: 235 件
- Wine-Mono 準備で指定: 6 件
- 標準経路での指定を確認できず: 51 件

### 移植先の補足（主ラベルとは別集計）

- Wine 移植先候補が有効系列に登録（同等性未判定）: 50 件
- Wine definition に明示対応を確認できず: 1 件

## 子ディレクトリ

- [`d7vk/`](d7vk/README.md)（配下 1 パッチ）
- [`discordrpc/`](discordrpc/README.md)（配下 3 パッチ）
- [`dxvk/`](dxvk/README.md)（配下 11 パッチ）
- [`game-patches/`](game-patches/README.md)（配下 20 パッチ）
- [`low_latency_layer/`](low_latency_layer/README.md)（配下 1 パッチ）
- [`lsteamclient/`](lsteamclient/README.md)（配下 18 パッチ）
- [`openvr/`](openvr/README.md)（配下 1 パッチ）
- [`pipewire/`](pipewire/README.md)（配下 1 パッチ）
- [`proton/`](proton/README.md)（配下 13 パッチ）
- [`proton-ds5-haptic/`](proton-ds5-haptic/README.md)（配下 195 パッチ）
- [`vkd3d-proton/`](vkd3d-proton/README.md)（配下 2 パッチ）
- [`vrclient/`](vrclient/README.md)（配下 1 パッチ）
- [`wine-hotfixes/`](wine-hotfixes/README.md)（配下 128 パッチ）
- [`wine-mono/`](wine-mono/README.md)（配下 6 パッチ）
- [`wineopenxr/`](wineopenxr/README.md)（配下 1 パッチ）

## 直下のパッチ

直下に追跡対象の .patch はない。

## 再生成・検査

パッチと適用スクリプトの変更を含むソースのコミットを基準にする。ドキュメントだけの変更で基準を前進させる必要はない。作業ツリーではなく、指定したコミットに追跡された内容を読む。

```sh
python3 docs/patches/generate_catalog.py --baseline 5fb10f6e657045ca5b59b74c395860d6f1b9098f
python3 docs/patches/generate_catalog.py --baseline 5fb10f6e657045ca5b59b74c395860d6f1b9098f --check
python3 docs/patches/test_generate_catalog.py
```

ソースを解析するだけで、準備スクリプトの実行・パッチ適用・ビルド・ネットワークアクセスは行わない。同じ Wine ピンでは保存済みの全件目録（明示移植元と系列順を含む）を再利用する。ピンを更新した場合や旧形式の場合は、固定 Wine コミットを持つリポジトリを `--wine-repo <path>` に指定して照合根拠も更新する。
