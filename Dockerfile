FROM 192.168.3.38:5000/algo/adacus_dev:2.0.6


ENV PIP_NO_CACHE_DIR=1
ENV CONDA_PKGS_DIRS=/dev/null

RUN conda create -n ocr-env python=3.10 \
    && conda clean --all -y

RUN source /root/miniconda3/etc/profile.d/conda.sh \
    && conda activate ocr-env \
    && python3 -m pip install paddlepaddle-gpu==3.2.0 -i https://www.paddlepaddle.org.cn/packages/stable/cu126/ \
    && python -m pip install paddleocr  \
    && pip install fastapi \
    && pip install uvicorn
