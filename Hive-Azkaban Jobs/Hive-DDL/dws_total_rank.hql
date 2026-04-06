-- ============================================
-- Copyright (c) 2024 Morrow
-- Project: CarDataViz
-- License: Apache 2.0
-- 
-- File: dws_total_rank.hql
-- Description: 创建 DWS 层汽车总排行榜表
-- ============================================

USE carData;

create table dws_carData_total_rank(
  id int, 
  brandName string,
  carName string,
  carImg string,
  minPrice double,
  maxPrice double,
  sales int,
  marketTime string, 
  carLevel string, 
  energyType string, 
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
  cylinderVolume int
)
partitioned by(pt_date string)
row format delimited
fields terminated by '\t';