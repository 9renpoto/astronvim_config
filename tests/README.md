# Locked startup

Run `python3 -B -m unittest discover -s tests` for the offline comparison tests.
Run `python3 tests/locked.py` with Git, Neovim and network access from the repository root.
On Windows use `python` instead of `python3`.

The runner copies the configuration to a temporary home, checks out the locked plugin manager and lets it install missing plugins from the copied lockfile. It checks startup errors, plugin revisions and lockfile changes. It does not exercise interactive features. Plugins can execute code with your account's permissions. Use a disposable runner for untrusted changes.

<details>
<summary>日本語</summary>

# 固定構成の起動テスト

オフラインの比較テストは `python3 -B -m unittest discover -s tests` で実行します。
Git、Neovim とネットワークを利用できる環境で、リポジトリのルートから `python3 tests/locked.py` を実行します。
Windows では `python3` の代わりに `python` を使います。

一時ホームに設定をコピーし、固定したプラグインマネージャーでコピー先のロックファイルから不足プラグインをインストールします。起動エラー、プラグインのリビジョン、ロックファイルの変化を確認します。対話操作は対象外です。プラグインは実行ユーザーの権限でコードを実行できます。信頼できない変更には使い捨てのランナーを使ってください。

</details>
