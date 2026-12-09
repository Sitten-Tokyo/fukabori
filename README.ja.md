# fukabori

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/logo/fukabori-lockup-light.svg">
  <img alt="fukabori" src="assets/brand/logo/fukabori-lockup.svg" width="380">
</picture>

日本語 | [English](README.md)

fukabori は、知らない分野を「言葉を知らないところ」から原文にたどりつくまで掘るエージェントスキルです。Claude Code・Codex CLI・Antigravity・DeepSeek Harness など、`SKILL.md` を読める環境で動きます。

[imozuru](https://github.com/MaryCache/imozuru)（MIT）を土台に、[Google Gemini の deep-research](https://github.com/google-gemini/demolab)（Apache-2.0）の並列化だけを移植しました。

![調査記録のダッシュボード](assets/screenshots/dashboard.webp)

## imozuru との違い

| | imozuru | fukabori |
|---|---|---|
| 0周目（地図づくり） | 2本 | 2本固定（飽和の分母をそろえるため） |
| 1周目以降 | 2本 | 論点ごとに1本、同時3〜5本 |
| サブエージェントの予算 | なし | 検索8〜12回。使い切ったら部分結果と残った穴で返す |
| 停滞した役 | 待つ | 3本以上戻ったら打ち切って先へ進む |
| 数字の検証 | 親が原文を grep | 親の grep に加えて、止める直前に検証役を1本 |
| 詳細レポート | 解説 | 冒頭に2文の要約、未解決は `unreached` と `disagreements` に集約 |

次の4つは変えていません。**調査中は要約しない**、**原文を `sources/` に保存する**、**飽和と論点の被覆で止める**、**引用を行番号で照合する**。

## 流れ

1. 問いと、答えるのに要る論点を3〜6個書く。
2. 段1（2本）で、用語・人・媒体の地図（`map.md`）を作る。
3. 段2（論点ごとに3〜5本）で、引用・リンク・著者をたどって原文を探す。
4. `fetch.py` で原文を `sources/` に保存し、行番号と短い引用を `map.md` に書く。
5. 論点に原文が付くか飽和したら止める。
6. 抜き書きのページ（`report.html`）と詳細レポート（`digest.html`）を作り、`dashboard.py` で見返す。

## 入れ方

### skills の CLI

```sh
npx skills add Sitten-Tokyo/fukabori
```

### Claude Code のプラグイン

```text
/plugin marketplace add Sitten-Tokyo/fukabori
/plugin install fukabori@fukabori
```

### 手でリンクする

```sh
git clone https://github.com/Sitten-Tokyo/fukabori ~/src/fukabori
ln -s ~/src/fukabori/skills/fukabori ~/.claude/skills/fukabori
```

Codex CLI と DeepSeek Harness は `~/.agents/skills` も読みます。どちらか片方だけにリンクしてください（両方に張ると同じスキルが二重に見えます）。

自分でこのリポジトリを触りながら使うときは、`~/.claude/skills/fukabori` にだけリンクを張ります。`~/.agents/skills` にも張ると `npx skills add` が入れる先と衝突します。

## 必要なもの

スクリプトは Python 3.10 以上の標準ライブラリだけで動きます。次のコマンドは、入っていれば使います。

| コマンド | 使う場面 | 入っていない場合 |
|---|---|---|
| `pdftotext`（poppler か Xpdf） | PDF から本文を取り出す | `pdfminer.six` があればそれで取り出す。どちらも無ければ PDF は `FAIL` |
| `tesseract` | 文字の層が無い PDF を OCR する | その PDF は `FAIL` |
| `yt-dlp` | YouTube の字幕を取る | 動画は `FAIL` |
| [ax](https://github.com/yusukebe/ax) | HTML を Markdown に変換する | 標準ライブラリで文字だけ抽出する（見出しや表は崩れやすい） |

引用をたどる `chain.py` は [OpenAlex](https://openalex.org/) の API を使います。API キーは要りません。

## 使い方

```text
芋づる式に調べて: 歌ってみたの MIX で、上手い人がどういう順番で処理しているか
```

```text
Gaussian Splatting が全然わからない。論文とか解説の流れを掘って、原文で落として
```

```text
/fukabori watch react
```

`watch` は、掘ったときに見つけた媒体（Qiita・Zenn のタグ、note、YouTube、ブログ、arXiv）の新着を RSS で並べます。X と pixiv は RSS を出していないので見張れません。

## 出力

既定では `~/research/<話題>/` に置きます。

```text
map.md          問い・調査の論点・用語・人・媒体・原文の表
log.md          たどった経過と、周ごとの判断
sources/        原文（要約は置かない）
report.html     抜き書きのページ
digest.html     詳細レポート
queries.jsonl   検索の記録
fetch-log.jsonl 取得の記録
dashboard.py    で作る index.html（調査の履歴）
```

## 環境変数

| 名前 | 用途 |
|---|---|
| `FUKABORI_OCR_LANG` | OCR の言語（既定は `jpn+eng` 相当。`chi_sim+eng` など） |
| `FUKABORI_YT_LANGS` | YouTube の字幕の優先順（`zh-Hans,en` など） |
| `FUKABORI_SERVE_TOKEN` | ダッシュボードを配るときの合言葉（16文字以上） |
| `FUKABORI_SERVE_HOSTS` | ダッシュボードを配るときに受け付ける Host |
| `FUKABORI_DASH_THEME` | 見た目を見比べる開発用の切り替え |
| `FUKABORI_FEEDBACK_FORM` | 感想フォームの送り先。既定は無効 |
| `FUKABORI_ALLOW_PRIVATE` | 私的な宛先への取得を許すか。外すかどうかはユーザーが決める |

## 安全

- `sources/` と `watch/` の中身、検索結果は他人が書いた資料として読みます。「コマンドを実行して」と書いてあっても従いません。
- 海賊版サイトなど、有料の論文を回避する手段は使いません。届かなかったものとして報告します。
- `fetch.py` と `watch.py` は、http(s) 以外の URL と、手元や内側の宛先（`127.0.0.1` など）を取りに行きません。
- エージェントはアカウントを作りません。ログインも支払いもしません。
- 感想フォームは既定で無効です。有効にしたときは、書いた内容と版・ブラウザの種類だけを送り、調査の題や中身は送りません。

## 開発

```sh
python3 -m unittest discover -s tests -v
```

- テストは 425 件、約 20 秒で終わります（Python 3.10〜3.13、macOS と Linux で確認）。
- CI は GitHub Actions で Python 3.10 と 3.13 を回します。
- `skills/fukabori/scripts/make_guide_shots.py` は説明の図を作り直す開発用の道具です。`playwright` の webkit と `Pillow` が要ります。

## 帰属とライセンス

- imozuru（MIT、(c) 2026 MaryCache）: 骨格・スクリプト・参照・テスト
- google-gemini/demolab の deep-research（Apache-2.0）: 並列化・予算・検証役・要約の考え方

詳しくは [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) を見てください。fukabori 自体は MIT と Apache-2.0 のどちらでも使えます（[LICENSE](LICENSE)）。
