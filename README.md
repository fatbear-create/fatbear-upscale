# 🐻 胖熊超分 FatBear Upscale

免登录、本地运行的图片超分工具：把小图放大到 **2× / 3× / 4×**，或直接冲 **4K（长边 3840）/ 8K（长边 7680）**，带去噪、锐化和色彩增强。图片不上传、不联网、不要账号和 API Key。

A local, no-login image upscaler. Enlarge images 2x/3x/4x or to 4K/8K long-edge targets with denoise, sharpening and color enhancement. Nothing is uploaded.

## 安装 Install

```bash
pip install fatbear-upscale   # or: pip install .
```

## 用法 Usage

```bash
# 放大 4 倍
fatbear-upscale photo.jpg -s 4

# 冲 4K / 8K
fatbear-upscale photo.jpg -t 4k
fatbear-upscale photo.jpg -t 8k -o out/

# 批量处理一个文件夹，人像模式
fatbear-upscale ./photos -s 3 -m portrait

# 动漫 / 文字截图模式
fatbear-upscale art.png -m anime
fatbear-upscale screenshot.png -m text
```

模式 Modes：`general` 通用 · `portrait` 人像（柔和）· `anime` 动漫（锐利鲜艳）· `text` 文字截图（高对比）

## 原理 How it works

本地放大 + 细节增强引擎：中值去噪 → Lanczos 高质量放大 → UnsharpMask 锐化 → 对比度/色彩增强，全程在你自己的机器上完成。完全糊掉的细节无法凭空补回；需要 AI 重绘级超分时，可在此基础上接 Real-ESRGAN 等模型（规划中）。

## 开发 Development

```bash
pip install -e .
python -m pytest tests/ -q
```

## License

MIT
