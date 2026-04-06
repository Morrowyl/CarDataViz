from django.db import models


# Create your models here.
class CarInfo(models.Model):
    id = models.AutoField('id', primary_key=True)
    brandID = models.IntegerField('品牌ID', default='')
    brandName = models.CharField('品牌', max_length=255, default='')
    carID = models.IntegerField('车辆ID', default='')
    carName = models.CharField('车名', max_length=255, default='')
    carImg = models.CharField('汽车图片', max_length=255, default='')
    month = models.CharField('汽车销售月份', max_length=255, default='')
    saleVolume = models.IntegerField('销量', default='')
    minPrice = models.FloatField('最低价格', max_length=255, default='')
    maxPrice = models.FloatField('最高价格', max_length=255, default='')
    manufacturerID = models.IntegerField('厂商ID', default='')
    manufacturerName = models.CharField('厂商名', max_length=255, default='')
    rank = models.IntegerField('销量排名', default='')
    carLevel = models.CharField('车型', max_length=255, default='')
    energyType = models.CharField('能源类型', max_length=255, default='')
    marketTime = models.CharField('上市时间', max_length=255, default='')
    mileAge = models.IntegerField('纯电续航里程', default='')
    maxPower = models.CharField('最大功率', max_length=255, default='')
    maxTorque = models.IntegerField('最大扭矩', default='')
    maxSpeed = models.IntegerField('最高车速', default='')
    accelerationTime = models.FloatField('百公里加速时间', max_length=255, default='')
    length = models.IntegerField('车长', default='')
    width = models.IntegerField('车宽', default='')
    height = models.IntegerField('车高', default='')
    seatCount = models.IntegerField('座位数', default='')
    curbWeight = models.IntegerField('整备质量', default='')
    fullLoad = models.IntegerField('满载质量', default='')
    oilVolume = models.FloatField('油箱容积', max_length=255, default='')
    batteryCapacity = models.FloatField('电池容量', max_length=255, default='')
    cylinderVolume = models.IntegerField('排量', default='')
    createTime = models.DateTimeField('创建时间', auto_now_add=True)
    modifyTime = models.DateTimeField('修改时间', auto_now_add=True)
    class Meta:
        db_table = 'carInfo'


class User(models.Model):
    id = models.AutoField('id', primary_key=True)
    username = models.CharField('用户名', max_length=255, default='')
    password = models.CharField('密码', max_length=255, default='')
    createTime = models.DateTimeField('创建时间', auto_now_add=True)
    class Meta:
        db_table = 'user'


class TotalRank(models.Model):
    id = models.AutoField('id', primary_key=True)
    brandName = models.CharField('品牌', max_length=255, default='')
    carName = models.CharField('车名', max_length=255, default='')
    carImg = models.CharField('汽车图片', max_length=255, default='')
    minPrice = models.FloatField('最低价格', max_length=255, default='')
    maxPrice = models.FloatField('最高价格', max_length=255, default='')
    sales = models.IntegerField('销量', default='')
    marketTime = models.CharField('上市时间', max_length=255, default='')
    carLevel = models.CharField('车型', max_length=255, default='')
    energyType = models.CharField('能源类型', max_length=255, default='')
    mileAge = models.IntegerField('纯电续航里程', default='')
    maxPower = models.CharField('最大功率', max_length=255, default='')
    maxTorque = models.IntegerField('最大扭矩', default='')
    maxSpeed = models.IntegerField('最高车速', default='')
    accelerationTime = models.FloatField('百公里加速时间', max_length=255, default='')
    length = models.IntegerField('车长', default='')
    width = models.IntegerField('车宽', default='')
    height = models.IntegerField('车高', default='')
    seatCount = models.IntegerField('座位数', default='')
    curbWeight = models.IntegerField('整备质量', default='')
    fullLoad = models.IntegerField('满载质量', default='')
    oilVolume = models.FloatField('油箱容积', max_length=255, default='')
    batteryCapacity = models.FloatField('电池容量', max_length=255, default='')
    cylinderVolume = models.IntegerField('排量', default='')
    class Meta:
        db_table = 'dws_carData_total_rank'


class MiddleCalculate(models.Model):
    records = models.IntegerField('车型总数', default='')
    sales = models.IntegerField('总销售额', default='')
    low = models.FloatField('平均最低价', max_length=255, default='')
    high = models.FloatField('平均最高价', max_length=255, default='')
    maxPrice = models.FloatField('成交最高价格', max_length=255, default='')
    volume = models.IntegerField('平均最低价', default='')
    class Meta:
        db_table = 'dws_carData_middle_calculate'


class BrandCarCount(models.Model):
    brandName = models.CharField('品牌', max_length=255, default='')
    carCount = models.IntegerField('品牌车型数', default='')
    class Meta:
        db_table = 'dws_carData_brand_car_count'


class TypeRate(models.Model):
    energyType = models.CharField('能源类型', max_length=255, default='')
    numberCount = models.IntegerField('能源类型车型数', default='')
    class Meta:
        db_table = 'dws_carData_type_rate'


class BrandSales(models.Model):
    brandName = models.CharField('品牌', max_length=255, default='')
    sales = models.IntegerField('品牌销售量', default='')
    class Meta:
        db_table = 'dws_carData_brand_sales'


class PriceRange(models.Model):
    priceRange = models.CharField('价格区间', max_length=255, default='')
    numberCount = models.IntegerField('数量', default='')
    class Meta:
        db_table = 'dws_carData_price_range'


class CostPerformance(models.Model):
    carName = models.CharField('车名', max_length=255, default='')
    avgPrice = models.FloatField('平均价格', max_length=255, default='')
    sales = models.IntegerField('销量', default='')
    energyType = models.CharField('能源类型', max_length=255, default='')
    mileAge = models.IntegerField('纯电续航里程', default='')
    maxTorque = models.IntegerField('最大扭矩', default='')
    maxSpeed = models.IntegerField('最高车速', default='')
    accelerationTime = models.FloatField('百公里加速时间', max_length=255, default='')
    volume = models.FloatField('体积', max_length=255, default='')
    seatCount = models.IntegerField('座位数', default='')
    curbWeight = models.IntegerField('整备质量', default='')
    fullLoad = models.IntegerField('满载质量', default='')
    oilVolume = models.FloatField('油箱容积', max_length=255, default='')
    batteryCapacity = models.FloatField('电池容量', max_length=255, default='')
    cylinderVolume = models.IntegerField('排量', default='')
    class Meta:
        db_table = 'dws_carData_cost_performance'
