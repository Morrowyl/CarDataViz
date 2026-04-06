-- ============================================
-- Copyright (c) 2024 Morrow
-- Project: CarDataViz
-- License: Apache 2.0
-- 
-- File: dws_brand_car_count.hql
-- Description: 创建 DWS 层品牌车型数表
-- ============================================

USE carData;

create table dws_carData_brand_car_count(
  id int,
  brandName string,
  carCount int
)
partitioned by(pt_date string)
row format delimited
fields terminated by '\t';