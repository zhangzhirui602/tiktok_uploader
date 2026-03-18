@echo off
echo 正在安装 tiktok-uploader...
pip install tiktok-uploader
echo.
echo 正在安装 Playwright 浏览器...
playwright install
echo.
echo 创建 videos 文件夹...
if not exist "videos" mkdir videos
echo.
echo ✅ 安装完成！
echo.
echo 下一步：
echo 1. 将你的 cookies.txt 放到本目录下
echo 2. 运行: python upload.py single -v 视频.mp4 -d "描述 #标签 "
echo    或者:  python upload.py batch   （批量上传 videos/ 文件夹）
pause
