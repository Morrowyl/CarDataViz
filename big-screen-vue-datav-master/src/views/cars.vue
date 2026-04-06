<template>
  <div v-for="car in carData" v-bind:key="car.rank">
    <p>{{car.mileAge}}</p>
    <p>{{car.maxPower}}</p>
    <p>{{car.maxTorque}}</p>
    <p>{{car.maxSpeed}}</p>
    <p>{{car.accelerationTime}}</p>
    <p>{{car.shape}}</p>
    <p>{{car.seatCount}}</p>
    <p>{{car.curbWeight}}</p>
    <p>{{car.fullLoad}}</p>
    <p>{{car.oilVolume}}</p>
    <p>{{car.batteryCapacity}}</p>
    <p>{{car.cylinderVolume}}</p>
  </div>
</template>


<script>
export default {
  data(){
    return {
      carData: ''
    }
  },
  components: {},
  async mounted(){
    const res = await this.$http.get('myApp/bottomRight')
    this.carData = res.data.carData
    console.log(this.carData)
  }
};
</script>
