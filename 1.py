import requests
import time

cookies = {
    'modal-last-used-environment#ntldz': 'main',
    'INGRESSCOOKIE': '1755480564.032.345.194470|9de6a539c14bab7f9073ed2b75abad44',
    'ajs_anonymous_id': '681da95e-e731-4470-91cb-477079b12044',
    'modal-session': 'se-kURrgQ8bBOyDA77Dxna4mR:xx-ZTDQYs2NozlYm8TRmcPy5k',
    'modal-last-used-environment#zwztnks': 'main',
    'modal-last-used-workspace': 'duydev9',
    'ajs_user_id': 'us-Vr3WFGvCrdpBxd8ayWotbf; ph_phc_kkmXwgjY4ZQBwJ6fQ9Q6DaLLOz1bG44LtZH0rAhg1NJ_posthog=%7B%22distinct_id%22%3A%22us-Vr3WFGvCrdpBxd8ayWotbf%22%2C%22%24sesid%22%3A%5B1755480712600%2C%220198bacb-bc8c-7bb2-a665-fe14b1b68036%22%2C1755480571016%5D%2C%22%24epp%22%3Atrue%2C%22%24initial_person_info%22%3A%7B%22r%22%3A%22%24direct%22%2C%22u%22%3A%22https%3A%2F%2Fmodal.com%2Flogin%3Fnext%3D%252Fplayground%22%7D%7D',
}

headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9,vi;q=0.8',
    'baggage': 'sentry-environment=production,sentry-release=302fe6a0cd1a4775af062b75e8f41512,sentry-public_key=d75f7cb747cd4fe8ac03973ae3d39fec,sentry-trace_id=73d56a46055d08160c5e96f5a3b36f55,sentry-sample_rand=sample_rand=0.8810991869301462',
    'content-type': 'application/json',
    'origin': 'https://modal.com',
    'priority': 'u=1, i',
    'sec-ch-ua': '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'sentry-trace': '5aa39f369720d7e2cabd6a0e1ed64c86-827f794d5c4dd3d1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
    # 'cookie': 'modal-last-used-environment#ntldz=main; INGRESSCOOKIE=1755431444.814.344.950606|9de6a539c14bab7f9073ed2b75abad44; ajs_anonymous_id=f990006e-8da0-4bf9-a472-4f60d92998d2; modal-session=se-T51jQwYwXKchogowaABnJp:xx-x2HEa7BSpKUWxGDSQn8mxV; modal-last-used-environment#zwztnks=main; modal-last-used-workspace=zwztnks; ajs_user_id=us-GklwEomd8PKY4k4nzjoYru; ph_phc_kkmXwgjY4ZQBwJ6fQ9Q6DaLLOz1bG44LtZH0rAhg1NJ_posthog=%7B%22distinct_id%22%3A%22us-GklwEomd8PKY4k4nzjoYru%22%2C%22%24sesid%22%3A%5B1755435480027%2C%220198b7de-5f13-7edd-97de-0b53929e93c4%22%2C1755431460626%5D%2C%22%24epp%22%3Atrue%2C%22%24initial_person_info%22%3A%7B%22r%22%3A%22%24direct%22%2C%22u%22%3A%22https%3A%2F%2Fmodal.com%2Fsignup%3Fnext%3D%252Fapps%22%7D%7D',
}

json_data = {
    'tutorial': 'get_started',
    'code': 'import subprocess\nimport modal\n\n# Vẫn tạo image có CUDA + Python\nimage = (\n    modal.Image.from_registry("nvidia/cuda:12.4.0-devel-ubuntu22.04", add_python="3.11")\n    .pip_install("cupy-cuda12x")\n)\n\n# 1) Cập nhật gói và cài git + curl + gnupg\nsubprocess.run(["apt-get", "update", "-y"], check=True)\nsubprocess.run(["apt-get", "install", "-y", "git", "curl", "gnupg"], check=True)\n\n# 2) Cài Node.js (LTS 18)\nsubprocess.run(\n    "curl -fsSL https://deb.nodesource.com/setup_18.x | bash -",\n    shell=True,\n    check=True\n)\nsubprocess.run(["apt-get", "install", "-y", "nodejs"], check=True)\n\n# 3) Clone repo\nsubprocess.run(["git", "clone", "https://github.com/DevModer81/Mcb.git"], check=False)\n\n# 4) Chạy node app.js và giữ tiến trình\nprocess = subprocess.Popen(\n    ["node", "app.js"],\n    cwd="tooldaocoin"\n)\n\nprocess.wait()',
    'modalEnvironment': 'main',
    'winsize': {
        'rows': 16,
        'cols': 93,
    },
}

url = 'https://modal.com/api/playground/duydev9/run'
delay = 30  

def main():
    while True:
        try:
            resp = requests.post(
                url,
                cookies=cookies,
                headers=headers,
                json=json_data,
                timeout=10  
            )
            print(f"Đã tạo worker thành công | Status: {resp.status_code}")
        except requests.exceptions.Timeout:
            print("Request bị timeout, thử lại sau...")
        except Exception as e:
            print(f"Tạo worker với lỗi: {e}")

        for i in range(delay, 0, -1):
            print(f"Đợi {i} giây...", end="\r", flush=True)
            time.sleep(1)


if __name__ == "__main__":
    main()
