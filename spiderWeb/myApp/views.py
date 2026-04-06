from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from .utils import getPublicData
from .utils import getCenterData
from .utils import getBottomRightData
from .utils import getBottomLeftData
from .utils import getCenterLeftData
from .utils import getCenterRightData
from .utils import getCenterRightChangeData


# Create your views here.
def center(request):
    if request.method == 'GET':
        records, sales, low, high, maxPrice, volume = getCenterData.getBaseData()
        brandsData = getCenterData.getRollData()
        oilRate, electricRate, mixRate = getCenterData.getTypeRateData()
        return JsonResponse({
            'records': records,
            'sales': sales,
            'low': low,
            'high': high,
            'maxPrice': maxPrice,
            'volume': volume,
            'brandsData': brandsData,
            'oilRate': oilRate,
            'electricRate': electricRate,
            'mixRate': mixRate
        })


def bottomRight(request):
    if request.method == 'GET':
        carData = getBottomRightData.getRankData()
        return JsonResponse({
            'carData': carData
        })


def bottomLeft(request):
    if request.method == 'GET':
        carName, sales, price = getBottomLeftData.getSquareData()
        return JsonResponse({
            'carName': carName,
            'sales': sales,
            'price': price
        })


def centerLeft(request):
    if request.method == 'GET':
        pieData = getCenterLeftData.getPieBrandData()
        return JsonResponse({
            'pieData': pieData
        })


def centerRight(request):
    if request.method == 'GET':
        priceRange = getCenterRightData.getPriceSortData()
        return JsonResponse({
            'priceRange': priceRange
        })


def centerRightChange(request, energyType):
    if request.method == 'GET':
        oilData, electicData, mixData = getCenterRightChangeData.getCostPerformanceData()
        realData = []
        if energyType == 1:
            realData = oilData
        elif energyType == 2:
            realData = electicData
        else:
            realData = mixData
        return JsonResponse({
            'realData': realData
        })