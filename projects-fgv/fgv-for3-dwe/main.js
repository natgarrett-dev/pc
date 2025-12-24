// Como era no Vuex (Verboso):
const store = new Vuex.Store({
  state: { count: 0 },
  mutations: {
    INCREMENT(state) {
      state.count++
    }
  },
  actions: {
    increment({ commit }) {
      commit('INCREMENT') // Necessário chamar a mutation
    }
  }
})

// Como é no Pinia (Simples):
export const useCounterStore = defineStore('counter', {
    state: () => ({ count: 0 }),
    actions: {
        increment() {
            this.count++ // Acesso direto ao estado -> sem mutations
        }
    }
})

/*
Estrutura recomendada para stores com Pinia:
src/stores/
├── userStore.js       (Gerencia autenticação, perfil)
├── cartStore.js       (Gerencia produtos, totais, checkout)
├── productsStore.js   (Gerencia catálogo, filtros, cache)
├── settingsStore.js   (Gerencia tema, idioma, preferências do usuário)
└── index.js           (Onde você pode importar e exportar todas as stores)
*/