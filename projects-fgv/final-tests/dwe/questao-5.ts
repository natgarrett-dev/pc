import { ref } from 'vue';

// Cria uma variável reativa com o valor inicial 0
const contador = ref(0);

console.log(contador.value); // Acessa o valor: 0

// Modifica o valor
contador.value = contador.value + 1;

console.log(contador.value); // Novo valor: 1

// Este valor será rastreado pelo Vue
// e fará com que qualquer parte da UI que o utilize seja atualizada.