## ============================================
## Copyright (c) 2024 Morrow
## Project: CarDataViz
## License: Apache 2.0
## ============================================

import json
import time
from .getPublicData import *

def getRankData():
    cars = list(getTotalRank())
    carData = []
    mileAgeSum = [0, 0, 0]
    maxTorqueSum = [0, 0, 0]
    maxSpeedSum = [0, 0, 0]
    accelerationTimeSum = [0, 0, 0]
    seatCountSum = [0, 0, 0]
    curbWeightSum = [0, 0, 0]
    fullLoadSum = [0, 0, 0]
    oilVolumeSum = [0, 0, 0]
    batteryCapacitySum = [0, 0, 0]
    cylinderVolumeSum = [0, 0, 0]
    countSum = [0, 0, 0]
    for car in cars:
        if car.energyType == '汽油':
            mileAgeSum[0] += car.mileAge
            maxTorqueSum[0] += car.maxTorque
            maxSpeedSum[0] += car.maxSpeed
            accelerationTimeSum[0] += car.accelerationTime
            seatCountSum[0] += car.seatCount
            curbWeightSum[0] += car.curbWeight
            fullLoadSum[0] += car.fullLoad
            oilVolumeSum[0] += car.oilVolume
            batteryCapacitySum[0] += car.batteryCapacity
            cylinderVolumeSum[0] += car.cylinderVolume
            countSum[0] += 1
        elif car.energyType == '纯电动':
            mileAgeSum[1] += car.mileAge
            maxTorqueSum[1] += car.maxTorque
            maxSpeedSum[1] += car.maxSpeed
            accelerationTimeSum[1] += car.accelerationTime
            seatCountSum[1] += car.seatCount
            curbWeightSum[1] += car.curbWeight
            fullLoadSum[1] += car.fullLoad
            oilVolumeSum[1] += car.oilVolume
            batteryCapacitySum[1] += car.batteryCapacity
            cylinderVolumeSum[1] += car.cylinderVolume
            countSum[1] += 1
        else:
            mileAgeSum[2] += car.mileAge
            maxTorqueSum[2] += car.maxTorque
            maxSpeedSum[2] += car.maxSpeed
            accelerationTimeSum[2] += car.accelerationTime
            seatCountSum[2] += car.seatCount
            curbWeightSum[2] += car.curbWeight
            fullLoadSum[2] += car.fullLoad
            oilVolumeSum[2] += car.oilVolume
            batteryCapacitySum[2] += car.batteryCapacity
            cylinderVolumeSum[2] += car.cylinderVolume
            countSum[2] += 1
    for car in cars:
        if car.energyType == '汽油':
            score = (car.maxTorque / (maxTorqueSum[0] / countSum[0]) * 100) + \
                    (car.maxSpeed / (maxSpeedSum[0] / countSum[0]) * 100) + \
                    (car.accelerationTime / (accelerationTimeSum[0] / countSum[0]) * 100) + \
                    (car.seatCount / (seatCountSum[0] / countSum[0]) * 100) + \
                    (car.curbWeight / (curbWeightSum[0] / countSum[0]) * 100) + \
                    (car.fullLoad / (fullLoadSum[0] / countSum[0]) * 100) + \
                    (car.oilVolume / (oilVolumeSum[0] / countSum[0]) * 100) + \
                    (car.cylinderVolume / (cylinderVolumeSum[0] / countSum[0]) * 100)
            price = str(car.minPrice) + "-" + str(car.maxPrice)
            carData.append({
                'rank': car.id,
                'carImg': car.carImg,
                'brandName': car.brandName,
                'carName': car.carName,
                'price': price,
                'sales': car.sales,
                'marketTime': car.marketTime,
                'carLevel': car.carLevel,
                'energyType': car.energyType,
                'score': round(score, 1)
            })
        elif car.energyType == '纯电动':
            score = (car.mileAge / (mileAgeSum[1] / countSum[1]) * 100) + \
                    (car.maxTorque / (maxTorqueSum[1] / countSum[1]) * 100) + \
                    (car.maxSpeed / (maxSpeedSum[1] / countSum[1]) * 100) + \
                    (car.accelerationTime / (accelerationTimeSum[1] / countSum[1]) * 100) + \
                    (car.seatCount / (seatCountSum[1] / countSum[1]) * 100) + \
                    (car.curbWeight / (curbWeightSum[1] / countSum[1]) * 100) + \
                    (car.fullLoad / (fullLoadSum[1] / countSum[1]) * 100) + \
                    (car.batteryCapacity / (batteryCapacitySum[1] / countSum[1]) * 100)
            price = str(car.minPrice) + "-" + str(car.maxPrice)
            carData.append({
                'rank': car.id,
                'carImg': car.carImg,
                'brandName': car.brandName,
                'carName': car.carName,
                'price': price,
                'sales': car.sales,
                'marketTime': car.marketTime,
                'carLevel': car.carLevel,
                'energyType': car.energyType,
                'score': round(score, 1)
            })
        else:
            score = (car.mileAge / (mileAgeSum[2] / countSum[2]) * 100) + \
                    (car.maxTorque / (maxTorqueSum[2] / countSum[2]) * 100) + \
                    (car.maxSpeed / (maxSpeedSum[2] / countSum[2]) * 100) + \
                    (car.accelerationTime / (accelerationTimeSum[2] / countSum[2]) * 100) + \
                    (car.seatCount / (seatCountSum[2] / countSum[2]) * 100) + \
                    (car.curbWeight / (curbWeightSum[2] / countSum[2]) * 100) + \
                    (car.fullLoad / (fullLoadSum[2] / countSum[2]) * 100) + \
                    (car.oilVolume / (oilVolumeSum[2] / countSum[2]) * 100) + \
                    (car.batteryCapacity / (batteryCapacitySum[2] / countSum[2]) * 100) + \
                    (car.cylinderVolume / (cylinderVolumeSum[2] / countSum[2]) * 100)
            price = str(car.minPrice) + "-" + str(car.maxPrice)
            carData.append({
                'rank': car.id,
                'carImg': car.carImg,
                'brandName': car.brandName,
                'carName': car.carName,
                'price': price,
                'sales': car.sales,
                'marketTime': car.marketTime,
                'carLevel': car.carLevel,
                'energyType': car.energyType,
                'score': round(score, 1)
            })
    return carData