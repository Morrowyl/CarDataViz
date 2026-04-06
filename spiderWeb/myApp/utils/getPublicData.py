## ============================================
## Copyright (c) 2024 Morrow
## Project: CarDataViz
## License: Apache 2.0
## ============================================

from myApp.models import *


def getAllCars():
    return CarInfo.objects.all()


def getTotalRank():
    return TotalRank.objects.all()


def getMiddleCalculate():
    return MiddleCalculate.objects.all()


def getBrandCarCount():
    return BrandCarCount.objects.all()


def getTypeRate():
    return TypeRate.objects.all()


def getBrandSales():
    return BrandSales.objects.all()


def getPriceRange():
    return PriceRange.objects.all()


def getCostPerformance():
    return CostPerformance.objects.all()