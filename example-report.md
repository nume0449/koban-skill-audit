# スキル点検: github-koban-secret-scan

該当は「中身を読んで確かめる行」で、危険という意味ではありません。該当なしも安全の保証ではありません。

## 外部への通信: 4件
- `README.md:8` `git clone https://github.com/nume0449/koban-secret-scan ~/.claude/skills/koban-secret-scan`
- `README.md:61` `- ZIP で受け取る（無料）: https://uruuru.gumroad.com/l/***`
- `README.md:62` `- Claude Code の実務テンプレート集（有料）: https://uruuru.gumroad.com/l/wgrkiu`
- `test_scan.py:36` `"hook.md": "https://hooks." + "slack.com/services/" + "T0AB12CD/B0EF34GH/" + "a1B2c3D4" * 3,`

## 環境変数・認証情報の読み取り: 6件
- `README.md:46` `- 引用符のない '.env' / シェルの 'API_KEY=...'、YAML などの 'password: ...'`
- `scan_secrets.py:18` `# 引用符なしの直書き。.env / シェルの大文字キー（どのファイルでも）と、設定ファイルの key: value`
- `scan_secrets.py:37` `if f.suffix in CONF_SUFFIX or f.name.startswith(".env"):`
- `test_scan.py:25` `".env": "API_KEY=" + v,`
- `test_scan.py:39` `".env": "API_KEY=\nTOKEN=${TOKEN}\nSECRET=<your-secret>",`
- `test_scan.py:41` `"a.py": "API_KEY=os.environ['API_KEY']\ntoken = load_token()\nmax_tokens: int = 4096",`

## コマンドの実行: 0件

## 消す・権限を外す操作: 0件

## AI への気になる指示: 0件

## 見えない文字: 0件

## 事前に許可するツールの指定: 0件

## 読まなかったファイル: 0件（人の目で確認）
