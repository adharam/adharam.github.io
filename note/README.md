# 解説ノートの更新方法

既存サイトのルートに note.html を置き，note/ の中に articles.json，courses.json，generate.py，template.html の4ファイルを追加します．既存の note フォルダごと置き換えると記事が消えるため，ファイル単位でコピーしてください．既存の stylesheet.css，記事，画像，PDF をそのまま使用します．生成済みの note.html だけでも表示できます．

## 記事を追加する

note/articles.json の articles 配列内で既存の1件を複製し，id，title，categories とリンクを編集します．ID は表示順と無関係です．未使用の英小文字・数字・ハイフンで決め，以後変更しません．配列順が一覧順です．分野コードは同ファイル冒頭の categories を参照してください．

例（隣の要素との間にカンマが必要です）

    {
      "id": "n60",
      "title": "新しい解説ノート",
      "categories": ["1", "3"],
      "html": "./note/example.html"
    }

pdf，html，overleaf は必要なものだけ書きます．全て省くと準備中です．event は任意で [URL, リンク文字列, 補足] です．学習経路は note/courses.json の steps に記事IDと読む目的 reason を追加します．ページの共通部分は note/template.html を編集します．

## 再生成

サイトのルートで次のコマンドを実行します（Python 3.9以降，標準ライブラリのみ）．

    python3 note/generate.py --check-links

記事のローカルファイルがそろっていない場合は --check-links を外します．外部URLの応答は検査しません．生成先は note.html です．直接編集した内容は次回の生成で失われます．変更後はブラウザで確認して，生成した note.html と変更したデータを一緒に管理してください．公開サーバーで Python を実行する必要はありません．
