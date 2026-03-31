import modules.scripts as scripts
from modules import script_callbacks
import os

def on_before_image_saved(params):
    """
    保存前のメタデータを書き換える処理。
    プロンプト内の改行に対応し、メタデータの「Positive Promptブロック全体」を正確に置換します。
    """
    if getattr(params, 'p', None) is None:
        return
        
    # p.prompt にはユーザーが入力した「日本語・ワイルドカードそのまま」が入っています
    raw_prompt = params.p.prompt
    if not raw_prompt:
        return

    # グリッド画像 (Text2ImgGrids) であるか判定
    is_grid = getattr(params, 'is_grid', False)
    if not is_grid and params.filename:
        if 'grids' in os.path.dirname(params.filename).lower():
            is_grid = True

    if is_grid and params.pnginfo and 'parameters' in params.pnginfo:
        info_text = params.pnginfo['parameters']
        lines = info_text.split('\n')
        
        # Positive Prompt が複数行にまたがっている場合を考慮し、
        # Negative prompt: または Steps: が始まる行を探して区切ります。
        end_idx = 0
        for i, line in enumerate(lines):
            if line.startswith("Negative prompt: ") or line.startswith("Steps: "):
                end_idx = i
                break
        else:
            end_idx = len(lines)
            
        # 「生のプロンプト(日本語)」＋「Negative以降のメタデータ全部」の構成で組み直す
        new_lines = [raw_prompt] + lines[end_idx:]
        params.pnginfo['parameters'] = '\n'.join(new_lines)

# コールバックを登録
script_callbacks.on_before_image_saved(on_before_image_saved)

class MetadataGridFixFinal(scripts.Script):
    def title(self):
        return "ReForge Grid Original Prompt Fix (Multi-line Support)"

    def show(self, is_img2img):
        # 画面には出さず常に裏で動かす
        return scripts.AlwaysVisible
