## ============================================
## Copyright (c) 2024 Morrow
## Project: CarDataViz
## License: Apache 2.0
## ============================================

import json
import time
from .getPublicData import *

def getSquareData():
    cars = list(getTotalRank())
    carName = []
    sales = []
    price = []
    i = 0
    for car in cars:
        if i == 16:
            break
        i += 1
        carName.append(car.carName)
        sales.append(car.sales)
        avgPrice = (car.maxPrice + car.maxPrice) / 2
        price.append(avgPrice)
    return carName, sales, price