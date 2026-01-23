
```
docker build -t 192.168.3.38:5000/algo/ocr_server .
docker push 192.168.3.38:5000/algo/ocr_server

docker run -v /home/user/paddlemodels:/root/paddlemodels -p??:8000 192.168.3.38:5000/algo/ocr_server
```