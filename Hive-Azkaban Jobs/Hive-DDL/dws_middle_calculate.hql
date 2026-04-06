-- ============================================
-- Copyright (c) 2024 Morrow
-- Project: CarDataViz
-- License: Apache 2.0
-- 
-- File: dws_middle_calculate.hql
-- Description: 创建 DWS 层网页中间统计表
-- ============================================

USE carData;

create table dws_carData_middle_calculate(
  records int, 
  sales int, 
  low double, 
  high double, 
  maxPrice double, 
  volume int
)
partitioned by(pt_date string)
row format delimited
fields terminated by '\t';