-- ============================================
-- Copyright (c) 2024 Morrow
-- Project: CarDataViz
-- License: Apache 2.0
-- 
-- File: dws_price_range.hql
-- Description: 创建 DWS 层汽车价格区间表
-- ============================================

USE carData;

create table dws_carData_price_range(
  priceRange string,
  numberCount int
)
partitioned by(pt_date string)
row format delimited
fields terminated by '\t';