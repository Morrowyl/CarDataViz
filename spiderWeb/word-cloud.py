## ============================================
## Copyright (c) 2024 Morrow
## Project: CarDataViz
## License: Apache 2.0
## ============================================

import jieba
from matplotlib import pyplot as plt
from wordcloud import WordCloud
import numpy as np
from PIL import Image
from pymysql import *
import os
import json

def get_img(field, targetImageSrc, resImageSrc):
    con = connect(host=os.getenv('DB_HOST', 'localhost'), 
				  user=os.getenv('DB_USER'), 
				  password=os.getenv('DB_PASSWORD'), 
				  database=os.getenv('DB_NAME'), 
				  port=int(os.getenv('DB_PORT', 3306)), 
				  charset='utf8mb4'
    )
    cursor = con.cursor()
    sql = f"select {field} from carInfo"
    cursor.execute(sql)
    data = cursor.fetchall()

    text = ''
    for i in data:
        if i[0] != '':
            tagArr = i
            for j in tagArr:
                text += j
    cursor.close()
    con.close()
    data_cut = jieba.cut(text, cut_all=False)
    string = ' '.join(data_cut)

    img = Image.open(targetImageSrc)
    img_arr = np.array(img)
    wd = WordCloud(
        font_path='assets/fonts/STHUPO.TTF',
        mask=img_arr,
        background_color='#04122c'
    )
    wd.generate_from_text(string)
    fig = plt.figure(1)
    plt.imshow(wd)
    plt.axis('off')

    plt.savefig(resImageSrc, dpi=800, bbox_inches='tight', pad_inches=-0.1)

get_img('manufacturerName', 'public/car_image.png', 'public/carCloud.png')