# Plugin startup

Run `python3 -B -m unittest discover -s tests` for the offline comparison tests.
Run `python3 tests/locked.py` with Git, Neovim and network access from the repository root.
On Windows use `python` instead of `python3`.

In the default locked mode, the runner copies the configuration to a temporary home, checks out the locked plugin manager and lets it install missing plugins from the copied lockfile. It checks startup errors, plugin revisions and lockfile changes. It does not exercise interactive features. Plugins can execute code with your account's permissions. Use a disposable runner for untrusted changes.

- `python3 tests/locked.py fresh` starts with no installed plugins or lockfile and uses the normal bootstrap.
- `python3 tests/locked.py sync` replaces `update`. It starts from a copy of the lockfile without requiring the locked check to pass. It creates an unused directory in the temporary plugin root, runs `Lazy! sync` twice across a restart to reload framework pins, and checks that cleanup removed the directory.
- `python3 tests/locked.py compare` runs fresh and sync separately. It reports revision differences without failing solely because the two resolutions differ.

The report groups lock entries as Added, Updated, Removed, Disabled or Unchanged. Disabled includes conditionally inactive entries. lazy.nvim can retain these entries without an active checkout.

Fresh and sync report changes against the committed lockfile and restart to verify the generated revisions. The temporary home is discarded. Stable CI runs all three modes independently. Linux nightly checks locked startup only.

<details>
<summary>日本語</summary>

# プラグインの起動テスト

オフラインの比較テストは `python3 -B -m unittest discover -s tests` で実行します。
Git、Neovim とネットワークを利用できる環境で、リポジトリのルートから `python3 tests/locked.py` を実行します。
Windows では `python3` の代わりに `python` を使います。

既定の locked モードでは、一時ホームに設定をコピーし、固定したプラグインマネージャーでコピー先のロックファイルから不足プラグインをインストールします。起動エラー、プラグインのリビジョン、ロックファイルの変化を確認します。対話操作は対象外です。プラグインは実行ユーザーの権限でコードを実行できます。信頼できない変更には使い捨てのランナーを使ってください。

- `python3 tests/locked.py fresh` はプラグインもロックファイルもない状態から通常の初期化を実行します。
- `python3 tests/locked.py sync` は `update` を置き換えます。固定構成の検証結果にかかわらず、コピーしたロックファイルから開始します。一時環境のプラグイン置き場に不要なディレクトリを作り、フレームワークの固定指定を読み直すため再起動を挟んで `Lazy! sync` を2回実行し、ディレクトリが削除されたことを確認します。
- `python3 tests/locked.py compare` は fresh と sync を別々に実行します。両者のリビジョンの違いを表示し、差があるだけでは失敗にしません。

ロック項目を Added、Updated、Removed、Disabled、Unchanged に分類します。Disabled は条件による無効化も含みます。lazy.nvim はこれらの項目を有効なチェックアウトがなくても保持することがあります。

fresh と sync はコミット済みのロックファイルとの差分を表示し、再起動して生成されたリビジョンを検証します。一時ホームは破棄します。安定版の CI では3モードを独立して実行します。Linux nightly は固定構成のみ検証します。

</details>
