## ============================================
## Copyright (c) 2024 Morrow
## Project: CarDataViz
## License: Apache 2.0
## ============================================

import json
import time
from .getPublicData import *

def getPieBrandData():
    brands = list(getBrandSales())
    pieData = []
    for brand in brands:
        pieData.append({
            'name': brand.brandName,
            'value': brand.sales
        })
    return pieData[:12]