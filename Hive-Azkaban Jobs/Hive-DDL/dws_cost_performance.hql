-- ============================================
-- Copyright (c) 2024 Morrow
-- Project: CarDataViz
-- License: Apache 2.0
-- 
-- File: dws_cost_performance.hql
-- Description: 创建 DWS 层汽车性价比表
-- ============================================

USE carData;

create table dws_carData_cost_performance(
  id int, 
  carName string,
  avgPrice double,
  sales int,
  energyType string, 
  mileAge int, 
  maxTorque int, 
  maxSpeed int, 
  accelerationTime double, 
  volume double,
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