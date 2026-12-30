# Upstream Sync 契約 (v1)

## 追従対象
- Primary: `GloriousEggroll/proton-ge-custom` の `master` ブランチに日次追従。
- タグ (`GE-Proton*`) 追従はしない (v1 の範囲外。将来 `upstreams.yml` に追加で対応)。

## 統合方式: merge (rebase しない)
- 理由: `master` は共有ブランチ。rebase は SHA を書き換える破壊的操作で、
  他の作業者・進行中の PR を壊す。共有線は merge のみ (git-workflows 知識)。
- 自動処理が `master` に直接 push することは**禁止**。
  成功時も `sync/upstream-*` ブランチ → PR 経由で人間がマージする。
- `git push --force` 禁止。`--force-with-lease` も sync 系では使わない。

## 失敗の2層 (両方を見る)
1. **git 層**: `upstream/master` の merge がコンフリクトするか。
2. **patch 層**: `patches/protonprep-valve-staging.sh` の適用が失敗するか
   (`patchlog.txt` に fail/error が出るか)。
- git 層が成功しても patch 層で壊れることがあるため、
  「merge 成功 = 緑」と誤認しない。v1 スケルトンは git 層のみを判定し、
  patch 層は Phase 2 で追加する。

## conflict 時の挙動 (v1)
- **Issue 起票が正**。コンフリクト状態のまま PR を作ってもマージ不可で
  CI ビルドも回せず、運用が詰まるため。
- ただし差分が自明ファイルのみ (`VERSION`, `*.md`, `compatibility-report.md`,
  `*.vdf.template`, `user_settings.sample.py`) の場合は workflow 自身が upstream 側を採用して
  解決し、PR を作る (ラベル候補 `upstream-sync`, `automerge-trivial`)。
- それ以外は Issue を起票し (ラベル候補 `upstream-sync`, `conflict`)、
  手動解決 (将来は Issue コメント起点で AI 解決を起動できる形にする)。
- Issue には必ず含める: upstream SHA / base SHA / behind 件数 /
  コンフリクトファイル一覧 / 直近の upstream ログ (10件)。

## 複数 fork 吸収 (Phase 2 以降)
- `upstreams.yml` の manifest に源泉を追加する形で拡張する。
  優先順位: primary (GE) → secondaries (CachyOS 等)。
  secondaries は primary への適用が通った後に順次 cherry-pick/merge する。
- v1 では primary 1件のみ有効。CachyOS 欄は雛形 (enabled: false)。

## 運用
- 実行: 毎日 JST 03:00 (cron `0 18 * * *`) + 手動 `workflow_dispatch`。
- 冪等性: 追従不要 (behind=0) のときは何も作らず summary のみで終了する。
- 通知の重複防止: 同一 upstream SHA に対する open な Issue/PR があれば再作成しない。
- ラベルは既存のものだけを使用し、重複判定には使用しない。取得失敗時は停止する。
- 同期対象は取得時点の base と upstream の完全 SHA に固定する。PR の head は
  第1親が base、第2親が upstream の2親コミットに限る。自明ファイルでも
  upstream 側の stage がなければ自動解決せず停止する。
- push は一時的な pre-push フックで既存 ref への更新を拒否し、Git の出力が
  新規作成を示す場合だけ PR 作成へ進む。push と PR 作成は別操作のため、
  PR がないブランチが残ることがある。push 後にも master と作成した ref を再確認し、
  変化を検出した場合は PR を作成しない。ただし確認と API 書き込みは原子的ではない。
  エラー時に書き込みの再試行や削除はしない。
  同一対象の次回実行では、単一の正規の open 報告なら URL を表示して終了し、
  孤立 ref・不一致・複数候補・closed PR は停止する。Summary と実際の ref、PR を照合すること。
- オフライン試験は `python3 tests/test_upstream_sync.py` (Git、PyYAML が必要)。
