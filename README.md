# 📄 PDF 总结助手

一个基于 **Streamlit + OpenAI SDK（兼容百炼 API）** 的智能 PDF 摘要生成工具。  
用户只需上传 PDF 文件，即可自动提取内容并生成高质量摘要，支持网页展示与下载。

---

## 🚀 功能特点

- 🧠 自动读取 PDF 文本内容  
- 🤖 调用大语言模型生成简明摘要  
- 💾 一键下载摘要结果  
- 🎨 Streamlit 网页界面，美观简洁  
- 🌐 支持 **OpenAI** 或 **通义千问（百炼 API）**

---

## ⚙️ 环境依赖

```bash
pip install streamlit PyPDF2 openai
```

---

## 🛠️ 安装与运行

1. **克隆或下载项目**
   ```bash
   git clone https://github.com/Big-521/pdf-summary-helper.git
   cd pdf-summary-helper
   ```

2. **配置环境变量**
   在命令行设置你的 API Key：
   ```powershell
   setx OPENAI_API_KEY "你的API密钥"
   ```

   百炼用户请使用：  
   ```python
   API_BASE = "https://dashscope.aliyuncs.com/compatible-mode/v1"
   ```

3. **运行项目**
   ```bash
   streamlit run pdf_summary_app.py
   ```

4. **打开网页**
   浏览器会自动打开：  
   👉 http://localhost:8501

---

## 💡 使用方法

1. 点击上传区，选择一个 PDF 文件  
2. 程序会自动读取并分析内容  
3. 等待 AI 生成摘要  
4. 页面下方会显示摘要结果  
5. 点击 “💾 下载摘要为 TXT 文件” 保存结果

---

## 🌈 页面预览

```
📄 PDF 总结助手
┌───────────────────────────────┐
│ 上传PDF文件 → 生成AI摘要 🧠 │
└───────────────────────────────┘
```

---

## 🧩 待优化方向

- [ ] 支持多页分段摘要  
- [ ] 支持扫描版 PDF（OCR）  
- [ ] 添加关键词提取功能  
- [ ] 支持多语言摘要  

---

## 👨‍💻 作者

**作者：** Yanz  
**项目语言：** Python  
**框架：** Streamlit  
**模型接口：** OpenAI SDK / 百炼 API

---

## 📜 License

MIT License  
自由使用与修改，但请保留署名。
