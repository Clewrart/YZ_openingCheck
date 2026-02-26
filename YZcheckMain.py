import requests
import urllib3
import time

urllib3.disable_warnings()

url = "https://yz.chsi.com.cn/apply/cjcx/cjcx.do"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://yz.chsi.com.cn/apply/cjcx/t/xxxxx.dhtml", # xxxxx准考证前五位
    "Origin": "https://yz.chsi.com.cn"
}

PUSH_URL = "https://push.showdoc.com.cn/server/api/push/XXXXXX"# 替换你的URL地址

CHECK_INTERVAL = 60
PUSH_INTERVAL = 600

last_status_push_time = 0
opened = False


def send_info(title, content):
    payload = {
        "title": title,
        "content": content
    }

    try:
        res = requests.post(PUSH_URL, json=payload, timeout=10)
        print("ShowDoc返回：", res.text)
    except Exception as e:
        print("推送失败：", e)


def main():
    global last_status_push_time
    global opened

    data = {
        "xm": "XXX",# 姓名
        "zjhm": "xxxxx",# 身份证/证件号码
        "ksbh": "xxxxx",# 准考证号
        "bkdwdm": "XXXXX",# xxxxx准考证前五位
        "checkcode": ""
    }

    try:
        response = requests.post(url=url, headers=headers, data=data, timeout=10)

        if "无查询结果" in response.text:
            print("成绩未开放")

            # 每10分钟推送一次未开放状态
            now = time.time()
            if now - last_status_push_time > PUSH_INTERVAL:
                send_info(
                    "【研招监控】成绩暂未开放",
                    "系统仍未开放查询，程序正常运行中。"
                )
                last_status_push_time = now

        else:
            if not opened:
                print("成绩已开放！")
                send_info(
                    "【研招监控】成绩查询已开放！",
                    "研招网成绩查询系统已开放，请立即登录查看。"
                )
                opened = True

    except Exception as e:
        print("请求异常：", e)


if __name__ == '__main__':
    # 启动提示
    send_info(
        "【研招监控】程序已启动",
        "成绩监控程序已启动，正在每10分钟检测一次。"
    )

    while True:
        main()
        time.sleep(CHECK_INTERVAL)