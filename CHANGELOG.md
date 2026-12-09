# 変更履歴

fukabori のバージョンごとの変更を記録します。書式は [Keep a Changelog](https://keepachangelog.com/ja/1.1.0/)、番号は [セマンティック バージョニング](https://semver.org/lang/ja/) に沿っています。

## [0.1.0] - 2026-12-09

最初の公開版。

### 追加

- imozuru 2.3.3（MIT）を土台に、Google Gemini の deep-research スキル（Apache-2.0）の並列化を移植しました。
  - 段1（0周目）は2本固定で地図を作り、段2（1周目以降）は論点ごとに3〜5本のサブエージェントを並べます。
  - サブエージェント1本あたり検索8〜12回の予算を切り、使い切ったら部分結果と残った穴で返させます。
  - 停滞した役は待たずに打ち切り、追撃は1回までにします。
  - 数字やデータが結論を左右する調査では、停止直前に検証役を1本立てます。
  - 詳細レポートの冒頭に2文の要約を置き、未解決は `unreached` と `disagreements` に集約します。
- `references/fanout.md`（検索役のプロンプト雛形・予算の数え方・打ち切りと縮退・どの規則がどこ由来かの対応表）。
- `tests/test_skill_md.py`（frontmatter・参照ファイルの実在・ローカル絶対パスの混入を検査）と GitHub Actions の CI。

### 変更

- 名前と内部の識別子を imozuru から fukabori に変えました。環境変数は `FUKABORI_*` です。
- ロゴ・アイコン・説明の図（`assets/`）を作り直しました。
- 感想フォームの既定を無効にしました（上流の作者へ誤って送らないため）。有効にするときは `FUKABORI_FEEDBACK_FORM` に自分のフォームを入れてください。
- macOS の `/var` シンボリックリンクで落ちていたダッシュボードのテスト2件を修正しました。

### 注意

- 上流 imozuru の変更は自動では入りません。由来と差分は `THIRD_PARTY_NOTICES.md` に書いてあります。
- 上流の変更履歴は https://github.com/MaryCache/imozuru/blob/main/CHANGELOG.md を見てください。
