# heic-to-jpg

Simple Python script to batch convert HEIC photos to JPG format.（批次轉換 HEIC 圖片為 JPG)

## 壹. 問題簡述

iPhone 拍出來的照片通常是 `.HEIC` 格式，  
雖然畫質好、容量小，但很多電腦或網站都打不開。

## 貳. 目標

* 自動掃描每天的旅遊照片資料夾（如「第一天」、「第二天」）
* 把 `.HEIC` 轉成 `.JPG`
* 若已是 `.JPG`，就直接複製到同個資料夾下的新 `JPG` 子資料夾

## 參. 使用方式

將 `heic_to_jpg.py` 放在「travel」的資料夾中
結構範例如下

```
travel/
├── day_01/
│ ├── IMG_001.HEIC
│ ├── IMG_002.JPG
│ └── JPG/ ← 若不存在會自動建立
├── day_02/
│ ├── photo1.HEIC
│ ├── photo2.jpeg
│ └── JPG/
└── heic_to_jpg.py
```

執行下面的指令

```
cd .\heic-to-jpg\travel\
python heic_to_jpg.py
```
