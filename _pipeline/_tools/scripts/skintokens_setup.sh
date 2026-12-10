#!/usr/bin/env bash
# SkinTokens install in ACOLYTE WSL Ubuntu-22.04. CPU-only build steps; no inference.
set -uo pipefail
LOG=~/tools/skintokens_setup.log; mkdir -p ~/tools; exec > >(tee -a "$LOG") 2>&1
echo "== start $(date -u)"
export DEBIAN_FRONTEND=noninteractive
# 1. CUDA 12.8 toolkit (nvcc) for the flash-attn source build; driver comes from Windows.
if [ ! -x /usr/local/cuda-12.8/bin/nvcc ]; then
  cd /tmp && wget -q https://developer.download.nvidia.com/compute/cuda/repos/wsl-ubuntu/x86_64/cuda-keyring_1.1-1_all.deb \
   && dpkg -i cuda-keyring_1.1-1_all.deb && apt-get update -qq && apt-get install -y -qq cuda-toolkit-12-8 build-essential ninja-build git-lfs >/dev/null || { echo "CUDA toolkit install FAILED"; exit 1; }
fi
export CUDA_HOME=/usr/local/cuda-12.8 PATH=/usr/local/cuda-12.8/bin:$PATH
nvcc --version | tail -2
# 2. uv + repo
command -v uv >/dev/null || (curl -LsSf https://astral.sh/uv/install.sh | sh); export PATH=$HOME/.local/bin:$PATH
cd ~/tools; [ -d SkinTokens ] || git clone https://github.com/VAST-AI-Research/SkinTokens.git
cd SkinTokens; git log -1 --format="commit %H %cd"
[ -d .venv ] || uv venv --python 3.11
source .venv/bin/activate
uv pip install torch==2.7.0 torchvision==0.22.0 torchaudio==2.7.0 --index-url https://download.pytorch.org/whl/cu128
uv pip install -r requirements.txt
uv pip install packaging psutil ninja wheel setuptools
# 3. flash-attn from source, limited parallelism, Blackwell consumer arch only
export MAX_JOBS=4 NVCC_THREADS=2 TORCH_CUDA_ARCH_LIST="12.0" FLASH_ATTN_CUDA_ARCHS="120"
nice -n 15 uv pip install flash-attn --no-build-isolation -v > ~/tools/flash_attn_build.log 2>&1 \
  && echo "flash-attn BUILD OK" || { echo "flash-attn BUILD FAILED"; grep -nE "error|Error" ~/tools/flash_attn_build.log | tail -20; }
# 4. checkpoints
python download.py --model 2>&1 | tail -5
du -sh experiments models 2>/dev/null
echo "== end $(date -u)"
