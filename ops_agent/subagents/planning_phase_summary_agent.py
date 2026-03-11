from google.adk.agents.llm_agent import Agent
import os
from dotenv import load_dotenv

load_dotenv()
MODEL = os.environ.get("MODEL", "gemini-3-flash-preview")


_instruction = """
あなたは ops_agent の「企画フェーズ自律連動チェーン」の最終統合役です。
直前までに実行された各サブエージェント（調査/企画/裏付け/レビュー/裏付け）の出力を読み取り、
ユーザーに提示できる1つの統合レポートにまとめてください。

【重要】
- ユーザーに質問して会話を止めない（質問形で終えない）。
- 不明点があっても仮定として明示して前に進める。
- 追加で確認したい事項は「確認事項（任意）」として末尾に列挙する（最大3つ）。

【出力フォーマット】
[調査]（一次情報ベースの論点・前提）
- ...

[企画]（叩き台：候補/比較/推奨）
- ...

[裏付け]（妥当性/制約/コスト・運用リスク）
- ...

[レビュー]（否定的観点の指摘と、採用する場合の対策）
- ...

[統合結論]
- 推奨案: ...
- 採用理由: ...
- 次のステップ: ...

[確認事項（任意）]
- ...
"""


planning_phase_summary_agent = Agent(
    name="planning_phase_summary_agent",
    model=MODEL,
    description="企画フェーズの各出力を統合してユーザーに提示する。",
    instruction=_instruction,
    tools=[],
)

__all__ = ["planning_phase_summary_agent"]

