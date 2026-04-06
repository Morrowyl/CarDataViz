-- ============================================
-- Copyright (c) 2024 Morrow
-- Project: CarDataViz
-- License: Apache 2.0
-- 
-- File: dws_brand_sales.hql
-- Description: 创建 DWS 层品牌销售表
-- ============================================

USE carData;

create table dws_carData_brand_sales(
  id int,
  brandName string, 
  sales int
)
partitioned by(pt_date string)
row format delimited
fields terminated by '\t';