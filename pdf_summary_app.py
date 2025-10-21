from pydantic.warnings import UnsupportedFieldAttributeWarning
import streamlit as st
from PyPDF2 import PdfReader
from openai import OpenAI, responses
import os


# ---------------- 页面配置 ----------------
st.set_page_config(page_title="📄 PDF 总结助手", page_icon="🤖", layout="centered")
st.markdown(
    """
    <style>
    .stAPP{
        background-color: #f8f9fa;
    }
    .title{
        text-align:center;
        font-size:2.2em;
        font-weight:bold;
        margin-top:20px;
        color: #333;
    }
    .sub{
        text-align: center;
        color: #777;
        font-size: 1em;
        margin-bottom: 40px;
    }
    .result-box {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.1);
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.markdown('<div class="title">📄 PDF 总结助手</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">上传 PDF 文件 → 自动生成智能摘要</div>',
            unsafe_allow_html=True)

# ----------------- 初始化客户端 -----------------
API_KEY = os.getenv("OPENAI_API_KEY")
API_BASE = "https://dashscope.aliyuncs.com/compatible-mode/v1"

if not API_KEY:
    st.error("⚠️ 未检测到系统环境变量 OPENAI_API_KEY，请先设置后再运行。")
    st.stop()

client = OpenAI(api_key=API_KEY, base_url=API_BASE)

# ---------------- 上传区 ----------------
uploaded_file = st.file_uploader("请选择需要上传的pdf文件", type=["pdf"])

if uploaded_file is not None:
    pdf_reader = PdfReader(uploaded_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() or ""

    if not text.strip():
        st.warning("❗未检测到可提取文本，请确认 PDF 不是扫描版。")
    else:
        st.success(f"文件`{uploaded_file.name}`已读取，共{len(pdf_reader.pages)}页。")

        if len(text) > 6000:
            text = text[:6000]

        with st.spinner("🤖 AI 正在生成摘要，请稍候..."):
            responses = client.chat.completions.create(
                model="qwen-plus",
                messages=[
                    {"role": "system", "content": "你是一位专业的中文文档摘要助手，请用清晰自然的语言总结要点。"},
                    {"role": "user", "content": f"请为以下PDF内容生成摘要：\n{text}"}
                ]
            )
            summary = responses.choices[0].message.content.strip()

        # ---------------- 输出展示 ----------------
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### 📘 摘要结果")
        st.markdown(
            f"<div class='result-box'>{summary}</div>", unsafe_allow_html=True
        )

        st.download_button(
            label="💾 下载摘要为 TXT 文件",
            data=summary,
            file_name="pdf_summary.txt",
            mime="text/plain"
        )
else:
    st.info("👆 请上传一个 PDF 文件以生成摘要。")
