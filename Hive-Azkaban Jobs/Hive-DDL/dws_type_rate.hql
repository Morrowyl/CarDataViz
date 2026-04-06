-- ============================================
-- Copyright (c) 2024 Morrow
-- Project: CarDataViz
-- License: Apache 2.0
-- 
-- File: dws_type_rate.hql
-- Description: 创建 DWS 层能源种类比率表
-- ============================================

USE carData;

create table dws_carData_type_rate(
  id int,
  energyType string,
  numberCount int
)
partitioned by(pt_date string)
row format delimited
fields terminated by '\t';