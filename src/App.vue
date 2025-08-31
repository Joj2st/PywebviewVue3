
<template>
    <div>
    <button @click="callPython">Call Python</button>
    <p>{{ message }}</p>
  </div>
</template>
<script setup lang="ts">
import { ref } from 'vue';

const message = ref('');

async function callPython() {
  try {
    const response = await window.pywebview.api.get_message('Vue 3');
    message.value = response;
  } catch (error) {
    console.error('Error calling Python:', error);
  }
}
</script>
<style scoped>

</style>
