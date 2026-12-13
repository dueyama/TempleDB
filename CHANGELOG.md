# Changelog

## 2026-12-13 — PDF・画像読取のセキュリティ更新

- PDF読取用のpypdfium2を5.15.2、画像読取用のPillowを13.0.0に固定し、依存の下限も揃えた。[pypdfium2 5.15.2](https://github.com/pypdfium2-team/pypdfium2/releases/tag/5.15.2) · [Pillow 13.0.0](https://pillow.readthedocs.io/en/stable/releasenotes/13.0.0.html)
- 架空のチェックシートでPDF・JPEG・PNGを読み取り、印のある行とない行を判別する試験を追加。Vercelのビルドでもこの試験を実行し、使った版をログに表示する。

## 2026-12-03 — Django 5.2.20のセキュリティ更新

- [Djangoのセキュリティ告知](https://www.djangoproject.com/weblog/2026/dec/02/security-releases/)に沿って、公開版とVercelの架空デモの固定版・依存下限を5.2.20へ更新。
- CIは導入したDjangoの版を確認し、架空SQLiteでのセットアップ、隔離保守試験、HTTPログインと、Vercel向けの保存・分離・初期化を検証。

## 2026-11-17 — 試用開始日を基準にした架空デモ

- Vercelで新しい試用を始めた日に、法要予定・入金・訪問・年度設定を生成。
- 試用中の日付変更では編集を保ち、ログアウト後の再開では新しい開始日を使う。
- 同じ配備物を年末年始・うるう日に試す検査と、初期化失敗時の隔離をCIへ追加。
- 実行環境ごとに架空データを作り直しても、デモのログイン情報は同じseedから引き継ぐ。

## 2026-11-17 — Djangoのセキュリティ更新

- Django 5.2.19へ固定し、Windowsを含む依存範囲の最低版も5.2.19へ更新。
- CIで実際に導入したDjangoの版を確認し、通常の起動・保守・HTTPとVercelデモの保存・初期化を検証。
- 架空デモの公開範囲と、ソースrepositoryの公開範囲を別に説明。

## 2026-11-16 — Vercel架空デモとCIの更新

- Vercel用の架空seed生成とブラウザ別の一時コピー、ログイン案内を追加。
- ログアウト後のコピー削除、4時間未使用コピーの回収、コピー数・新規作成容量の上限。
- 利用中のコピーを保護するプロセス間ロックと、失敗した初期コピーの後片付け。
- 提供終了したmacOS 14のCIをmacOS 15へ変更。通常のSetup/HTTPに加え、
  Vercelデモの保存・履歴・分離・ログアウト削除・期限回収・上限動作をCIで検証。

## 0.1.0-preview — 公開準備版

- 架空データでの寺務アプリ試用と、空DBからの導入準備の入口。
- 日本語PDF用のNoto font、AI保守規則、隔離されたmaintenance試験。
- Windows ARM64のPowerShellから、同梱DBなしでも架空データを初期化する入口。
- Ubuntu/macOS/Windows ARM64向けCIと、架空DBコピーでのHTTPログイン・サーバー終了検査。
- Google連携・AI/MCP・旧システムからの移行は任意で、別の設定・検証が必要。

公開前の候補です。正式releaseや対応環境の受入済みを意味しません。
導入後の変更は、この履歴と利用者側のGitに理由・検証を記録してください。
