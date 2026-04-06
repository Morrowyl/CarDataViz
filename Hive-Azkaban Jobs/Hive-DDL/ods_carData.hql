-- ============================================
-- Copyright (c) 2024 Morrow
-- Project: CarDataViz
-- License: Apache 2.0
-- 
-- File: ods_carData.hql
-- Description: 创建 ODS 层汽车销售数据表
-- ============================================

USE carData;

create table ods_carData(
  id int, 
  brandID int, 
  brandName string,
  carID int, 
  carName string,
  carImg string,
  month string, 
  saleVolume int, 
  minPrice double,
  maxPrice double,
  manufacturerID int, 
  manufacturerName string, 
  rank int, 
  carLevel string, 
  energyType string, 
  marketTime string, 
  mileAge int, 
  maxPower string, 
  maxTorque int, 
  maxSpeed int, 
  accelerationTime double, 
  length int,
  width int, 
  height int, 
  seatCount int, 
  curbWeight int,
  fullLoad int, 
  oilVolume double, 
  batteryCapacity double, 
  cylinderVolume int, 
  createTime string,
  modifyTime string
)
partitioned by(pt_date string)
row format delimited
fields terminated by '\t';