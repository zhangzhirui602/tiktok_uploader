# TikTok 视频上传工具

基于 [tiktok-uploader](https://github.com/wkaisertexas/tiktok-uploader) 的自动化上传脚本。

## 目录结构

```
tiktok_uploader/
├── upload.py       # 主上传脚本
├── setup.bat       # 一键安装依赖
├── cookies.txt     # TikTok 登录 Cookie（需要自己获取）
└── videos/         # 存放待上传的视频和描述文件
```

## 快速开始

### 第一步：安装依赖

双击运行 `setup.bat`，或在终端执行：

```bash
pip install tiktok-uploader
playwright install
```

### 第二步：获取 cookies.txt

1. Chrome 安装扩展 **Get cookies.txt LOCALLY**
2. 打开 [tiktok.com](https://www.tiktok.com) 并登录账号
3. 点击扩展图标 → 导出 cookies
4. 将文件重命名为 `cookies.txt`，放到本目录下

### 第三步：上传视频

**上传单个视频：**

```bash
python upload.py single -v 视频.mp4 -d "视频描述 #标签1 #标签2 "
```

**批量上传：**

将视频和描述文件放入 `videos/` 文件夹，描述文件与视频同名（`.txt` 后缀）：

```
videos/
├── clip1.mp4
├── clip1.txt
├── clip2.mp4
└── clip2.txt
```

然后运行：

```bash
python upload.py batch
```

## 参数说明

| 命令 | 参数 | 说明 |
|------|------|------|
| `single` | `-v` | 视频文件路径 |
| `single` | `-d` | 视频描述（#标签后需加空格） |
| `batch` | 无 | 批量上传 videos/ 中的所有视频 |

## 注意事项

- `#标签` 后面必须加一个空格，否则不会被识别
- 频繁上传可能导致失败，建议每次间隔几小时
- 默认会弹出浏览器窗口，如需隐藏可在 `upload.py` 中将 `headless=False` 改为 `True`
- `cookies.txt` 过期后需要重新导出
