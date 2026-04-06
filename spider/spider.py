"""
懂车帝汽车销量数据爬虫

本爬虫编写思路参考：
B站 UP主 山鸟计算机毕业设计 的教程《【数据分析】基于python汽车数据分析大屏可视化系统，计算机毕业设计！实战全集教学》
视频链接：https://www.bilibili.com/video/BV1Ne411d7X3/

参考内容：爬虫初始化、请求头构造、断点爬取逻辑、数据存储到 CSV 文件
原创部分：数据字段选择、数据字段定义、数据库对接

作者：Morrow
创建日期：2024-01-05
"""

import requests
from lxml import etree
import csv
import os
import time
import pandas as pd
import re
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'spiderWeb.settings')
django.setup()
from myApp.models import CarInfo
class spider(object):
    def __init__(self):
        self.spiderUrl = "https://www.dongchedi.com/motor/pc/car/rank_data?aid=1839&app_name=auto_web_pc&city_name=%E9%9D%92%E5%B2%9B&count=10&new_energy_type=&rank_data_type=11&brand_id=&price=&manufacturer=&outter_detail_type=&nation=0"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
    def init(self):
        if not os.path.exists('./temp.csv'):
            with open('./temp.csv', 'a', newline='', encoding='utf-8') as wf:
                write = csv.writer(wf)
                write.writerow(["brandID", "brandName", "carID", "carName", "carImg", "month", "saleVolume", "minPrice", "maxPrice", "manufacturerID",
                                "manufacturerName", "rank", "carLevel", "energyType", "marketTime", "mileAge", "maxPower", "maxTorque", "maxSpeed", "accelerationTime",
                                "length", "width", "height", "seatCount", "curbWeight", "fullLoad", "oilVolume", "batteryCapacity", "cylinderVolume"])
    def get_page(self):
        with open('./spiderPage.txt', 'r') as rf:
            return rf.readlines()[-1].strip()
    def set_page(self, newPage):
        with open('./spiderPage.txt', 'a') as af:
            af.write('\n' + str(newPage))
    def isEmpty(self, listName):
        if len(listName) == 0:
            listName.append(0)
    def main(self):
        month = 202306
        while month <= 202311:
            while True:
                count = self.get_page()
                params = {
                    'offset': int(count),
                    'month': month
                }
                print("数据从{}开始爬取".format(int(count) + 1))
                pageJson = requests.get(self.spiderUrl, headers=self.headers, params=params).json()
                pageJson = pageJson['data']['list']
                if len(pageJson) == 0:
                    with open("spiderPage.txt", "w") as f:
                        f.write("0")
                    break

                for index, car in enumerate(pageJson):
                    try:
                        carData = []
                        print("正在爬取第%d" % (index + 1) + "条数据")
                        carData.append(car["brand_id"])  # 品牌ID
                        carData.append(car["brand_name"])  # 品牌
                        carData.append(car["series_id"])  # 车辆ID
                        carData.append(car["series_name"])  # 车名
                        carData.append(car["image"])  # 汽车图片
                        carData.append(month)  # 汽车销售月份
                        carData.append(car["count"])  # 销量
                        carData.append(car["min_price"])  # 最低价格
                        carData.append(car["max_price"])  # 最高价格
                        carData.append(car["sub_brand_id"])  # 厂商ID
                        carData.append(car["sub_brand_name"])  # 厂商名
                        carData.append(car["rank"])  # 销量排名
                        # 第二个页面
                        carNumber = car["series_id"]
                        infoHTML = requests.get("https://www.dongchedi.com/auto/params-carIds-x-%s" % carNumber)
                        infoHTMLpath = etree.HTML(infoHTML.text)
                        carLevel = infoHTMLpath.xpath("//div[@data-row-anchor='jb']/div[2]/div/text()")[0]  # 车型
                        energyType = infoHTMLpath.xpath("//div[@data-row-anchor='fuel_form']/div[2]/div/text()")[0]  # 能源类型
                        marketTime = infoHTMLpath.xpath("//div[@data-row-anchor='market_time']/div[2]/div/text()")[0]  # 上市时间
                        # 纯电续航里程
                        mileAge = infoHTMLpath.xpath("//div[@data-row-anchor='recharge_mileage']/div[2]/div/text()")
                        self.isEmpty(mileAge)
                        # 最大功率
                        maxPower = infoHTMLpath.xpath("//div[@data-row-anchor='energy_elect_max_power']/div[2]/div/text()")
                        self.isEmpty(maxPower)
                        # 最大扭矩
                        maxTorque = infoHTMLpath.xpath("//div[@data-row-anchor='energy_elect_max_torque']/div[2]/div/text()")
                        self.isEmpty(maxTorque)
                        # 最高车速
                        maxSpeed = infoHTMLpath.xpath("//div[@data-row-anchor='max_speed']/div[2]/div/text()")
                        self.isEmpty(maxSpeed)
                        # 百公里加速时间
                        accelerationTime = infoHTMLpath.xpath("//div[@data-row-anchor='acceleration_time']/div[2]/div/text()")
                        self.isEmpty(accelerationTime)
                        # 车长
                        length = infoHTMLpath.xpath("//div[@data-row-anchor='length']/div[2]/div/text()")
                        self.isEmpty(length)
                        # 车宽
                        width = infoHTMLpath.xpath("//div[@data-row-anchor='width']/div[2]/div/text()")
                        self.isEmpty(width)
                        # 车高
                        height = infoHTMLpath.xpath("//div[@data-row-anchor='height']/div[2]/div/text()")
                        self.isEmpty(height)
                        # 座位数
                        seatCount = infoHTMLpath.xpath("//div[@data-row-anchor='seat_count']/div[2]/div/text()")
                        self.isEmpty(seatCount)
                        # 整备质量
                        curbWeight = infoHTMLpath.xpath("//div[@data-row-anchor='curb_weight']/div[2]/div/text()")
                        self.isEmpty(curbWeight)
                        # 满载质量
                        fullLoad = infoHTMLpath.xpath("//div[@data-row-anchor='full_load_weight']/div[2]/div/text()")
                        self.isEmpty(fullLoad)
                        # 油箱容积
                        oilVolume = infoHTMLpath.xpath("//div[@data-row-anchor='oil_tank_volume']/div[2]/div/text()")
                        self.isEmpty(oilVolume)
                        # 电池容积
                        batteryCapacity = infoHTMLpath.xpath("//div[@data-row-anchor='battery_capacity']/div[2]/div/text()")
                        self.isEmpty(batteryCapacity)
                        # 排量
                        cylinderVolume = infoHTMLpath.xpath("//div[@data-row-anchor='cylinder_volume_ml']/div[2]/div/text()")
                        self.isEmpty(cylinderVolume)
                        carData.append(carLevel)
                        carData.append(energyType)
                        carData.append(marketTime)
                        carData.append(int(mileAge[0]))
                        carData.append(maxPower[0])
                        carData.append(int(maxTorque[0]))
                        carData.append(int(maxSpeed[0]))
                        carData.append(float(accelerationTime[0]))
                        carData.append(int(length[0]))
                        carData.append(int(width[0]))
                        carData.append(int(height[0]))
                        carData.append(int(seatCount[0]))
                        carData.append(int(curbWeight[0]))
                        carData.append(int(fullLoad[0]))
                        carData.append(float(oilVolume[0]))
                        carData.append(float(batteryCapacity[0]))
                        carData.append(int(cylinderVolume[0]))
                        print(carData)
                        self.save_to_csv(carData)
                    except:
                        pass
                # print(pageJson)
                self.set_page(int(count) + 10)
            month += 1
    def save_to_csv(self, resultData):
        with open('./temp.csv', 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(resultData)
    def clear_csv(self):
        df = pd.read_csv('./temp.csv', encoding='utf-8')
        df.dropna(inplace=True)
        df.drop_duplicates(inplace=True)
        print("总数量为%d" %df.shape[0])
        return df.values
    def save_to_database(self):
        data = self.clear_csv()
        for car in data:
            CarInfo.objects.create(
                brandID = car[0],
                brandName = car[1],
                carID = car[2],
                carName = car[3],
                carImg = car[4],
                month = car[5],
                saleVolume = car[6],
                minPrice = car[7],
                maxPrice = car[8],
                manufacturerID = car[9],
                manufacturerName = car[10],
                rank = car[11],
                carLevel = car[12],
                energyType = car[13],
                marketTime = car[14],
                mileAge = car[15],
                maxPower = car[16],
                maxTorque = car[17],
                maxSpeed = car[18],
                accelerationTime = car[19],
                length = car[20],
                width = car[21],
                height = car[22],
                seatCount = car[23],
                curbWeight = car[24],
                fullLoad = car[25],
                oilVolume = car[26],
                batteryCapacity = car[27],
                cylinderVolume = car[28]
            )
if __name__ == '__main__':
    spiderObj = spider()
    # spiderObj.init()
    # spiderObj.main()
    spiderObj.save_to_database()