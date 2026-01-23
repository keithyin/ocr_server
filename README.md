
```
docker build -t 192.168.3.38:5000/algo/ocr_server .
docker push 192.168.3.38:5000/algo/ocr_server

docker run --gpus all --rm -v/home/user/paddlemodels:/root/.paddlex/ -p8000:8000 192.168.3.38:5000/algo/ocr_server
```