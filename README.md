# Neutrino-2 4.8G 大模型资源包

26.4B 参数、4.80GB 权重的 Neutrino-2：权重直链、国内镜像拉取命令、8 题自测脚本。

## 资源链接

- Hugging Face 权重页：https://huggingface.co/FermionResearch/Neutrino-2
- 国内镜像：https://hf-mirror.com/FermionResearch/Neutrino-2
- 本地 CLI（OpenAI 兼容）：https://github.com/fermionresearch/collider

## 文件

- `download.sh`：一键从 HF 或 hf-mirror 拉取运行所需文件
- `questions.json`：8 道自测题（中文断句 / 数学 / 长上下文 / 代码）
- `bench8.py`：调用本地 OpenAI 兼容服务跑 8 题并保存回答

## 下载

```bash
# 默认用 hf-mirror；服务器在海外可 HF_ENDPOINT=https://huggingface.co
bash download.sh
```

需要先安装：`pip install -U "huggingface_hub[cli]"`

## 运行 8 题

先按上游说明把权重加载为本地 OpenAI 兼容服务（默认 `http://127.0.0.1:8080/v1`）：

```bash
export OPENAI_BASE_URL=http://127.0.0.1:8080/v1
export OPENAI_MODEL=neutrino-2
export OPENAI_API_KEY=sk-local
python bench8.py --out neutrino2_8q.md
```

## 实测提醒（来自作者 4090 实测）

- 4090 上最快 152.3 tok/s 是关掉 130MB 加速头跑出来的
- 默认 32K 服务空载约 18.05 GiB 显存；8GB 显卡跑 32K 很悬
- 8 道题过 7 道，最后一道中文断句翻车
- 权重许可证以 Hugging Face 页面 `LICENSE.md` / `LICENSE-APACHE-2.0.txt` 为准，商用前自行核对；本项目只是资源脚本，不重分发权重
