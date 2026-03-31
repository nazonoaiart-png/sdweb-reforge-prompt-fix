# ReForge Grid Original Prompt Fix

## 概要 (Overview)
この拡張機能は、Stable Diffusion WebUI ReForge において、**グリッド画像（Text2ImgGridsに保存されるまとめ画像）のメタデータ（PNG Info）を、ユーザーが入力した「生のプロンプト」で強制的に上書き保存する** スクリプトです。

通常の ReForge や拡張機能（Dynamic Prompts、easy-prompt-selector など）を使用していると、メタデータが「ワイルドカード展開後」や「翻訳後」の文字列で保存されてしまうことがあります。
このスクリプトを導入することで、以下の問題を解決します。

1. **ワイルドカードの維持:**
   `{cat|dog}` のようなワイルドカードや、プロンプトに直接記述した「日本語」をそのままの状態でメタデータに残します。
2. **改行混じりの長文プロンプト対応:**
   プロンプト内に大量の改行や `BREAK` が含まれていても、不要な文字列の重複を防ぎ、Positive Prompt のブロック全体を正確に「生入力のテキスト」に差し替えます。
3. **個別画像（Text2Img）への配慮:**
   この書き換えは**「グリッド画像」に対してのみ**行われます。各バッチ生成された個別画像（Text2Img）には、従来どおり「展開後の正確なプロンプト」が保存されるため、どのシード値でどのプロンプトが選ばれたかが明確にわかります。

## 動作確認環境
* **Stable Diffusion WebUI ReForge** (b4618a8f 等)
* **OS:** Windows 10/11
* （※ Forge派生の他のWebUI環境でも同様に動作する可能性があります）

## インストール方法
1. この `reforge_prompt_fix` フォルダを、お使いの WebUI ReForge の `extensions` フォルダ内に配置します。
   * 例: `I:\StabilityMatrix\Data\Packages\Stable Diffusion WebUI reForge\extensions\reforge_prompt_fix`
2. ReForge を再起動する、または「Reload UI」ボタンを押して再読み込みしてください。

## 使い方 (Usage)
* 特別な設定は不要です。スクリプトはバックグラウンドで常に動作（AlwaysVisible）しています。
* 通常通りバッチ生成を行い、保存された「グリッド画像」を **PNG Info** タブで読み込んでみてください。
* 展開される前の日本語テキストやワイルドカード表記がそのまま復元されていれば、正常に機能しています。「Send to txt2img」ボタンを押せば、入力時と全く同じ状態を一発で復元できます。

## アンインストール方法
* `extensions` フォルダ内から `reforge_prompt_fix` フォルダを削除し、WebUI を再起動するだけです。元の環境に影響を残すことはありません。

## 仕様と制限事項について
* このスクリプトは、WebUI の画像保存直前のフック (`on_before_image_saved`) を利用して、メタデータのテキストブロックをパースし、強引に書き換えています。
* その際、`Negative prompt: ` または `Steps: ` と書かれた行をトリガーにして、Positive Prompt の終わりを検出します。もしこれらの設定項目名の表記を根本から変えるような特殊な拡張機能を使用している場合、正しく上書きされない可能性があります。
