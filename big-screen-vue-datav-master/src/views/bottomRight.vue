<template>
  <div id="bottomRight">
    <div class="bg-color-black">
      <div class="d-flex pt-2 pl-2">
        <span>
          <icon name="chart-area" class="text-icon"></icon>
        </span>
        <div class="d-flex">
          <span class="fs-xl text mx-2" style="font-size: 25px;font-weight: bold;margin-top: 10px">汽车排行榜</span>
          <div class="decoration2">
            <dv-decoration-2 :reverse="true" style="width:5px;height:6rem;" />
          </div>
        </div>
      </div>
      <div class="row_list">
        <ul class="car_rank" style="width: 100%;height: 420px;overflow: auto;margin-top: 10px; margin-left: -8px">
          <li style="font-size: 23px">
            <div>销售排名</div>
            <div>图片</div>
            <div>汽车信息</div>
            <div>销售价格</div>
            <div>近半年销售量</div>
            <div>上市时间</div>
            <div>类型</div>
            <div>性能分</div>
          </li>
          <li v-for="car in carData" v-bind:key="car.rank">
            <div class="cars_rank">{{car.rank}}</div>
            <div class="cars_img">
              <img :src="car.carImg" style="height: 100%; width: 100%" alt="">
            </div>
            <div class="cars_infomation">
              <p class="up">{{car.brandName}}</p>
              <p class="down">{{car.carName}}</p>
            </div>
            <div class="cars_price">{{car.price}}万元</div>
            <div class="cars_volume">{{car.sales}}辆</div>
            <div class="cars_marketTime">{{car.marketTime}}</div>
            <div class="cars_type" style="text-align: center">
              <p class="up">{{car.carLevel}}</p>
              <p class="down">{{car.energyType}}</p>
            </div>
            <div class="cars_detail">{{car.score}}</div>
            </li>
        </ul>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  data(){
    return {
      carData: '',
      showIs: false
    }
  },
  methods: {
    showFloating() {
      this.showIs = true; // 显示悬浮图层
    },
    hideFloating() {
      this.showIs = false; // 隐藏悬浮图层
    },
  },
  components: {},
  async mounted(){
    const res = await this.$http.get('myApp/bottomRight')
    this.carData = res.data.carData
  }
};
</script>

<style lang="scss" class>
$box-height: 520px;
$box-width: 100%;
#bottomRight {
  padding: 14px 16px;
  height: $box-height;
  width: $box-width;
  border-radius: 5px;
  .bg-color-black {
    height: $box-height - 30px;
    border-radius: 10px;
  }
  .text {
    color: #c3cbde;
  }
  //下滑线动态
  .decoration2 {
    position: absolute;
    right: 0.125rem;
  }
  .chart-box {
    margin-top: 16px;
    width: 170px;
    height: 170px;
    .active-ring-name {
      padding-top: 10px;
    }
  }

  //列表
  .row_list{
    list-style: none;

    .car_rank::-webkit-scrollbar{
      display: none;
    }

    .car_rank li{
      display: grid;
      -ms-grid-columns: 100px 130px 120px 120px 140px 110px 100px 80px;
      grid-template-columns: 100px 130px 120px 120px 140px 110px 100px 80px;
      cursor: pointer;
      margin-left: 18px;
      text-align: center;
      line-height: 40px;
    }

    .car_rank .list_index{
      font-size: 21px;
      line-height: 70px;
      font-weight: bold;
    }

    .car_rank .cars_img{
      width: 130px;
      height: 80px;
    }

    .car_rank .cars_infomation .up{
      line-height: 45px;
    }
    .car_rank .cars_infomation .down{
      line-height: 10px;
    }

    .car_rank .cars_type .up{
      line-height: 45px;
    }
    .car_rank .cars_type .down{
      line-height: 10px;
    }

    .car_rank .cars_rank{
      line-height: 70px;
    }
    .car_rank .cars_price{
      line-height: 70px;
    }
    .car_rank .cars_volume{
      line-height: 70px;
    }
    .car_rank .cars_marketTime{
      line-height: 70px;
    }
    .car_rank .cars_detail{
      line-height: 70px;
    }
  }
}

</style>