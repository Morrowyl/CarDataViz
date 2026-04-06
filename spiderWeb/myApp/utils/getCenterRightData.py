## ============================================
## Copyright (c) 2024 Morrow
## Project: CarDataViz
## License: Apache 2.0
## ============================================

import json
import time
from .getPublicData import *

def getPriceSortData():
    prices = list(getPriceRange())
    priceDict = {}
    for price in prices:
        priceDict[price.priceRange] = price.numberCount
    priceDict = dict(sorted(priceDict.items(), key=lambda x: x[0]))
    priceRange = []
    for range, value in priceDict.items():
        if range == "1":
            priceRange.append({
                'name': '0-5w',
                'value': value
            })
        elif range == "2":
            priceRange.append({
                'name': '5-10w',
                'value': value
            })
        elif range == "3":
            priceRange.append({
                'name': '10-20w',
                'value': value
            })
        elif range == "4":
            priceRange.append({
                'name': '20-30w',
                'value': value
            })
        else:
            priceRange.append({
                'name': '30w以上',
                'value': value
            })
    return priceRange