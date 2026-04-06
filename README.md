# CarDataViz - 汽车数据 ETL 与大屏可视化系统

## 项目简介

从懂车帝爬取汽车销量数据，经过 Hive 数据清洗与聚合计算，通过 Django 提供后端 API，最终使用 Vue + DataV + ECharts 构建数据大屏进行可视化展示。


## 功能特性

- 懂车帝汽车销量数据爬取（2023年6-11月，31个字段）
- Hive + Sqoop + Azkaban 数据 ETL 流水线
- Django RESTful API 后端服务
- Vue + DataV + ECharts 数据大屏可视化
- 6个大屏模块：总排名、品牌销量、价格区间、能源类型占比等


## 项目结构
CarDataViz/
├── big-screen-vue-datav-master/ # 前端大屏项目
├── spider/ # 爬虫模块
├── spiderWeb/ # Django 后端
├── Hive-Azkaban Jobs/ # ETL 任务及数据库操作
├── LICENSE # Apache 2.0
├── NOTICE # 声明文件
└── README.md


## 快速开始

### 1. 爬虫

```bash
cd spider
pip install -r requirements.txt
python spider.py
```

### 2. 后端

```bash
cd spiderWeb
cp .env.example .env   # 修改数据库配置
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

### 3. 前端大屏

```bash
cd big-screen-vue-datav-master
npm install
npm run serve
```
### 4. 数据库操作

```
# 将 .sql.template 复制为 .sql 文件
# 替换文件中的 ${PT_DATE} 等变量
```

### 5. ETL 任务（Hive + Sqoop + Azkaban）

```
# 将 .job.template 复制为 .job 文件
# 替换文件中的 ${DB_HOST}、${DB_USER}、${DB_PASSWORD} 等变量
# 上传到 Azkaban 执行
```


## 模板文件使用说明

1. 将所有的 .job.template 复制为 .job 文件
2. 将所有的 .sql.template 复制为 .sql 文件
3. 替换变量：将文件中的 ${变量名} 替换为实际值
4. 上传到 Azkaban：打包 .job 文件上传执行
5. 数据库操作文件需上传到虚拟机中使用


## ETL 任务说明

| 任务 | 功能 |
| :----:| :----: |
| TotalRank | 汽车总销量排名 |
| MiddleCalculate | 车型总数、总销量、平均价格 |
| BrandCarCount | 品牌车型数量统计 |
| TypeRate | 能源类型占比 |
| BrandSales | 品牌销量排行 |
| PriceRange | 价格区间分布 |
| CostPerformance | 性价比分析 |


## 大屏可视化效果展示

![汽车数据大屏可视化效果](Visualization.png)


## 常见问题

### Q1: 前端无法连接后端？

 - 检查后端是否启动：python manage.py runserver
 - 检查 CORS 配置：确保 settings.py 中 CORS_ALLOW_ALL_ORIGINS = True

### Q2: Sqoop 导出失败？

 - 检查数据库连接：mysql -h ${DB_HOST} -u ${DB_USER} -p
 - 检查 HDFS 路径是否存在：hdfs dfs -ls /user/hive/warehouse/

### Q3: Azkaban 任务执行失败？

查看 Azkaban 日志：/var/log/azkaban/


## 致谢

 - 前端大屏项目基于 MTrun/vue-big-screen（Apache 2.0）
 - 部分思路参考：B站数据爬虫教程
 - 数据来源：懂车帝（dongchedi.com）


## 许可证

Apache License 2.0


## 作者及联系方式

Morrow | https://github.com/Morrowyl/
- **QQ**: 915129337
- **邮箱**: yilin_morrow@foxmail.com


## 项目地址

https://github.com/Morrowyl/CarDataViz/