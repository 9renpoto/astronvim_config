# Validate plugin sets in isolated environments

A committed lockfile can be broken. Run the same startup checks in disposable environments for locked, fresh and updated installations so a failed baseline does not prevent evaluating alternatives. Keep the original lockfile intact and compare actual checkouts with the requested revisions. Stable Neovim on Linux, macOS and Windows is required for validation. Linux nightly is advisory.

<details>
<summary>日本語</summary>

# プラグイン構成を隔離環境で検証する

コミット済みのロックファイルでも動作しない場合がある。現行構成の失敗が代替案の検証を妨げないよう、固定・新規・更新の各構成を使い捨て環境で同じ起動テストにかける。元のロックファイルを保持し、実際のチェックアウトと指定リビジョンを比較する。Linux、macOS、Windows の安定版 Neovim を必須とし、Linux の nightly は参考扱いとする。

</details>
