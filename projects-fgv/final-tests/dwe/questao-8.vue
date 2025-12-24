<script setup>
import { useCounterStore } from '@/stores/counter'

const counterStore = useCounterStore()
const { count, increment } = counterStore

function handleClick() {
  increment()
  console.log(count) // Problema aqui
}
</script>


<script>
import  { storeToRefs } from 'pinia'

const counterStore = useCounterStore()

</script>