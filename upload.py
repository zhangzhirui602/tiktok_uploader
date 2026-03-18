"""
TikTok 视频上传脚本
使用前请确保：
1. 已运行 pip install tiktok-uploader
2. 已运行 playwright install
3. 已将 cookies.txt 放在本目录下
"""

from tiktok_uploader.upload import upload_video, upload_videos
import os


COOKIES_FILE = "cookies.txt"  # Cookie 文件路径
VIDEOS_FOLDER = "videos"       # 视频文件夹路径


def upload_single(video_path: str, description: str, schedule=None, cover=None):
    """上传单个视频"""
    if not os.path.exists(COOKIES_FILE):
        print(f"[错误] 找不到 {COOKIES_FILE}，请先将 cookies.txt 放在本目录下")
        return

    if not os.path.exists(video_path):
        print(f"[错误] 找不到视频文件: {video_path}")
        return

    print(f"[上传中] {video_path}")
    print(f"[描述] {description}")

    upload_video(
        filename=video_path,
        description=description,
        cookies=COOKIES_FILE,
        schedule=schedule,   # datetime 对象，或 None 表示立即发布
        headless=False,      # 改为 True 可隐藏浏览器窗口
    )
    print("[完成] 上传成功！")


def upload_batch():
    """批量上传 videos/ 文件夹中的所有视频（读取同名 .txt 作为描述）"""
    if not os.path.exists(COOKIES_FILE):
        print(f"[错误] 找不到 {COOKIES_FILE}，请先将 cookies.txt 放在本目录下")
        return

    if not os.path.exists(VIDEOS_FOLDER):
        print(f"[错误] 找不到文件夹: {VIDEOS_FOLDER}/")
        return

    tasks = []
    for filename in sorted(os.listdir(VIDEOS_FOLDER)):
        if not filename.lower().endswith((".mp4", ".mov", ".avi")):
            continue

        video_path = os.path.join(VIDEOS_FOLDER, filename)
        desc_path = os.path.join(VIDEOS_FOLDER, os.path.splitext(filename)[0] + ".txt")

        if os.path.exists(desc_path):
            with open(desc_path, encoding="utf-8") as f:
                description = f.read().strip()
        else:
            description = os.path.splitext(filename)[0]  # 用文件名作为描述
            print(f"[提示] 未找到 {desc_path}，将使用文件名作为描述")

        tasks.append({"filename": video_path, "description": description})

    if not tasks:
        print(f"[提示] {VIDEOS_FOLDER}/ 中没有找到视频文件")
        return

    print(f"[批量上传] 共找到 {len(tasks)} 个视频")
    for t in tasks:
        print(f"  - {t['filename']}: {t['description'][:40]}...")

    upload_videos(videos=tasks, cookies=COOKIES_FILE)
    print("[完成] 批量上传成功！")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="TikTok 视频上传工具")
    subparsers = parser.add_subparsers(dest="command")

    # 单个上传
    single = subparsers.add_parser("single", help="上传单个视频")
    single.add_argument("-v", "--video", required=True, help="视频文件路径")
    single.add_argument("-d", "--desc", required=True, help="视频描述（#标签 后要加空格）")

    # 批量上传
    subparsers.add_parser("batch", help=f"批量上传 {VIDEOS_FOLDER}/ 文件夹中的视频")

    args = parser.parse_args()

    if args.command == "single":
        upload_single(args.video, args.desc)
    elif args.command == "batch":
        upload_batch()
    else:
        parser.print_help()
