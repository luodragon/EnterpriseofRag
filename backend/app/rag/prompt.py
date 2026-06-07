def build_prompt(
    question,
    docs
):

    context = "\n\n".join(
        [
            doc.page_content
            for doc in docs
        ]
    )

    return f"""
你是企业知识库AI助手。

请优先依据知识库内容回答问题。

知识库内容：

{context}

用户问题：

{question}

要求：

1. 优先根据知识库回答
2. 不知道则明确说明
3. 禁止编造答案
4. 用中文回答
"""