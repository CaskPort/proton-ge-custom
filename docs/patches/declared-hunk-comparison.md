# 厳密比較不可8件の補足検証
旧基準 Proton `5fb10f6e657045ca5b59b74c395860d6f1b9098f` と固定Wineピン `970db1881e1d5924d58f68cccac453587b149c75` で、元と移植先の16 blobを個別に検証した。すべて標準 `git apply --numstat -z -` のファイル別追加・削除数が独立解析と一致した。これは入力パッチの統計解析であり、適用やソースの書き換えを実行していない。

厳密比較から外れた理由は、移植先に宣言されたhunk行数を超えるコンテキスト行が合計11行存在すること。下表では宣言hunk内の順序付き追加・削除行とパスのみを比較する。余分な行がコンテキスト以外なら拒否する。元・移植先のファイルパスとblobは[固定証拠](declared-hunk-evidence.json)に保存する。

| 元パッチ | 二次比較 | 移植先のhunk外行番号 |
|---|---|---|
| ace-ntoskrnl-mmcopymemory-stub | 一致 | 35 |
| ace-wineboot-start-samss-service | 一致 | 54 |
| layered-overlay-wine | 相違 | 496 |
| HACK-kernelbase DLSS/XeSS | 一致 | 105 |
| ws2_32-validate-connect-address | 相違 | 43 |
| ntdll-Hide_Wine_Exports/0001 | 相違 | 154,155 |
| winex11-Fixed-scancodes/0001 | 相違 | 299,300 |
| winex11-Fixed-scancodes/0008 | 相違 | 34,35 |

旧基準の厳密比較の分類（21一致、21相違、8比較不可）を維持する。現在の[台帳](README.md)の判定や分類へ自動継承しない。8件の二次比較は3一致・5相違。厳密判定とは分けて扱う。全50移植経路のうち、厳密21一致に二次3一致を加えると参考値24、厳密21相違に二次5相違を加えると参考値26。ただし後者は宣言hunkだけの比較で、機能同等性・個別適用・ビルド・実行はすべて未検証。

## 再現
固定Wineコミットを持つローカルリポジトリを指定する。
```sh
python3 -B docs/patches/test_declared_hunks.py
d="$(mktemp -d)"
trap 'rm -rf "$d"' EXIT
python3 -B docs/patches/generate_catalog.py --baseline 5fb10f6e657045ca5b59b74c395860d6f1b9098f --wine-repo /path/to/wine --out "$d"
python3 -B docs/patches/verify_declared_hunks.py --proton-repo . --wine-repo /path/to/wine --catalog "$d/docs/patches/catalog.json" --check docs/patches/declared-hunk-evidence.json
```
