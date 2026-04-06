## ============================================
## Copyright (c) 2024 Morrow
## Project: CarDataViz
## License: Apache 2.0
## ============================================

import json
import time
from .getPublicData import *

def getBaseData():
    cars = list(getMiddleCalculate())
    records = cars[0].records
    sales = cars[0].sales
    low = cars[0].low
    high = cars[0].high
    maxPrice = cars[0].maxPrice
    volume = cars[0].volume
    return records, sales, low, high, maxPrice, volume

def getRollData():
    brands = list(getBrandCarCount())
    brandsData = []
    for brand in brands:
        brandsData.append({
            'name': brand.brandName,
            'value': brand.carCount
        })
    return brandsData

def getTypeRateData():
    types = list(getTypeRate())
    sum = 0
    for type in types:
        sum += type.numberCount
    oilRate = round(types[0].numberCount / sum * 100, 2)
    electricRate = round(types[1].numberCount / sum * 100, 2)
    mixRate = round(types[2].numberCount / sum * 100, 2)
    return oilRate, electricRate, mixRate