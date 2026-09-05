from pathlib import Path
import subprocess
import argparse
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
import logging
import time



def get_ip(file_path='ip_list.txt'):
    ip_list = []
    try:
        with open(file_path, 'r', encoding='utf-8') as fp:
            for line in fp:
                line = line.strip()
                if not line:
                    continue
                if line.startswith('#'):
                    continue
                ip_list.append(line)
        return ip_list
    except UnicodeDecodeError as e:
        logging.error(f"文件 {file_path} 不是UTF‑8纯文本文件！请勿上传Excel/Word等二进制文件")
        sys.exit(1)
    except PermissionError:
        logging.error(f"没有权限读取文件: {file_path}")
        sys.exit(1)

def ping_ip(ip):
    cmd = [
        "ping",
        ip,
        "-n",
        "1"
    ]
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
        if res.returncode == 0:
            return (ip, True)
        else:
            return (ip, False)
    except subprocess.TimeoutExpired as e:
        logging.warning(f"{ip} ping 操作超时")
        return (ip, None)
    # 新增：捕获所有其他未知异常
    except Exception as e:
        logging.error(f"{ip} 执行发生未知异常: {e}")
        return (ip, None)

# 先创建命令行的框架
if __name__ == "__main__":
    start_time = time.time()
    log_dir = Path("log")
    # 如果log文件夹不存在，则自动创建
    log_dir.mkdir(exist_ok=True)

    # ---------------------- 日志配置（移到主程序内部，动态生成文件名） ----------------------
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    log_filename = log_dir / f"ping_{timestamp}.log"

    logging.basicConfig(
        level=logging.INFO,  # 默认级别：INFO 及以上
        format="%(asctime)s [%(levelname)s] %(message)s",  # 每条日志的样式
        datefmt="%Y-%m-%d %H:%M:%S",  # 时间格式
        handlers=[
            logging.StreamHandler(),  # 输出口1：控制台
            logging.FileHandler(str(log_filename), encoding="utf-8"),  # 输出口2：文件
        ]
    )
    logging.info("-" * 60)
    logging.info("开始新一轮IP巡检")
    # ----------------------------------------------------------------------------------------

    online = []
    offline = []
    parser = argparse.ArgumentParser(description="批量 ping 巡检工具")

    parser.add_argument('-f', '--file', required=True, help="IP 列表文件路径")
    parser.add_argument('-t', '--threads', type=int, default=10, help="并发线程数")
    args = parser.parse_args()

    ip_file = Path(args.file)
    if not ip_file.is_file():
        logging.error(f"IP文件不存在: {ip_file}")
        sys.exit(1)

    ips = get_ip(args.file)
    if len(ips) == 0:
        logging.error("IP列表为空！！！")
        sys.exit(1)
    logging.info(f"共读取 {len(ips)} 个IP")
    # 新增线程数校验
    if args.threads < 1:
        logging.warning(f"线程数 {args.threads} 非法，已自动修正为 1")
        args.threads = 1
    with ThreadPoolExecutor(max_workers=args.threads) as pool:
        futures = []
        for ip in ips:
            f = pool.submit(ping_ip, ip)
            futures.append(f)

        for f in as_completed(futures):
            ip, ok = f.result()
            if ok is True:  # 只有 True 才是在线
                online.append(ip)
                logging.info(f"{ip} 在线")
            else:  # False / None（超时）都算离线
                offline.append(ip)
                logging.warning(f"{ip} 离线")
    logging.info(f"在线列表：{online} 共{len(online)} 个")
    logging.info(f"离线列表：{offline} 共{len(offline)} 个")
    end_time = time.time()
    cost_time = end_time - start_time
    logging.info(f"共耗时 {cost_time:.2f}s")



