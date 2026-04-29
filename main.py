import os
import time
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# --- 配置 ---
# 注意：实际运行需要配置 OPENAI_API_KEY 环境变量
# os.environ["OPENAI_API_KEY"] = "sk-..."

class CodeReviewAgent:
    def __init__(self):
        print("🚀 初始化智能代码审查 Agent...")
        # 使用 GPT-4o 模型，这是目前代码能力最强的模型之一
        self.llm = ChatOpenAI(model="gpt-4o", temperature=0)
        self.setup_prompts()

    def setup_prompts(self):
        # 定义系统提示词：赋予 Agent 资深架构师的角色
        system_template = """
        你是一位拥有 10 年经验的高级后端架构师和代码审查专家。
        你的任务是审查提交的 Python 代码片段。
        请重点关注以下方面：
        1. 潜在 Bug (逻辑错误、空指针等)
        2. 性能问题 (循环复杂度、数据库查询等)
        3. 代码规范 (PEP8, 命名规范)
        4. 安全隐患 (SQL注入, 硬编码密钥)

        请以 Markdown 格式输出审查报告，包含 "问题描述", "风险等级", "修改建议"。
        """
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", system_template),
            ("user", "{code_snippet}")
        ])

    def run_review(self, code_snippet):
        print(f"🔍 正在分析代码片段 (长度: {len(code_snippet)} 字符)...")
        # 构建处理链
        chain = self.prompt | self.llm | StrOutputParser()
        # 调用 LLM
        response = chain.invoke({"code_snippet": code_snippet})
        return response

def main():
    # 模拟一段包含问题的代码（演示用）
    sample_code = """
    def get_user_data(user_id):
        # 潜在SQL注入风险，且没有异常处理
        query = "SELECT * FROM users WHERE id = " + str(user_id)
        result = db.execute(query)
        return result.fetchone()
    """

    agent = CodeReviewAgent()
    start_time = time.time()

    print("--- 开始审查流程 ---")
    report = agent.run_review(sample_code)

    end_time = time.time()
    print("\n--- 审查报告生成完毕 ---")
    print(f"耗时: {end_time - start_time:.2f} 秒")
    print("\n报告内容预览：")
    print(report)

    # 模拟保存日志
    with open("agent_log.txt", "a", encoding="utf-8") as f:
        f.write(f"\n--- Review Session: {time.strftime('%Y-%m-%d %H:%M:%S')} ---\n")
        f.write(f"Input Length: {len(sample_code)}\n")
        f.write(f"Output Report: {report}\n")

if __name__ == "__main__":
    main()