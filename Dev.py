import subprocess
import modal

# Vẫn tạo image có CUDA + Python
image = (
    modal.Image.from_registry("nvidia/cuda:12.4.0-devel-ubuntu22.04", add_python="3.11")
    .pip_install("cupy-cuda12x")
)

# 1) Cập nhật gói và cài git + curl + gnupg
subprocess.run(["apt-get", "update", "-y"], check=True)
subprocess.run(["apt-get", "install", "-y", "git", "curl", "gnupg"], check=True)

# 2) Cài Node.js (LTS 18)
subprocess.run(
    "curl -fsSL https://deb.nodesource.com/setup_18.x | bash -",
    shell=True,
    check=True
)
subprocess.run(["apt-get", "install", "-y", "nodejs"], check=True)

# 3) Clone repo
subprocess.run(["git", "clone", "https://github.com/DevModer81/Mcb"], check=False)

# 4) Chạy node app.js và giữ tiến trình
process = subprocess.Popen(
    ["node", "app.js"],
    cwd="Mcb"
)

process.wait()
