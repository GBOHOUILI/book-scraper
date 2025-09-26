<template>
  <div class="container">
    <h1>Books Scraper</h1>
    <div class="input-group">
      <label for="pages">Pages to scrape:</label>
      <select id="pages" v-model="selectedPages">
        <option v-for="n in 50" :key="n" :value="n">{{ n }}</option>
      </select>
    </div>
    <button @click="scrapeBooks" :disabled="loading">
      <span v-if="loading" class="spinner"></span>
      {{ loading ? 'Scraping...' : 'Scrape Books' }}
    </button>
    <p v-if="message">{{ message }}</p>
    <p v-if="error" class="error">{{ error }}</p>
    <nuxt-link to="/books">View Books</nuxt-link>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const loading = ref(false)
const message = ref('')
const error = ref('')
const selectedPages = ref(1)

async function scrapeBooks() {
  loading.value = true
  message.value = ''
  error.value = ''
  try {
    const response = await axios.get(`http://localhost:8000/scrape?pages=${selectedPages.value}`)
    message.value = `Success: ${response.data.books_scraped} books scraped, ${response.data.books_inserted} inserted from ${response.data.pages_scraped} page(s)!`
  } catch (err) {
    error.value = `Error: ${err.response?.data?.message || err.message}`
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  background-color: #f5f5f5;
  font-family: Arial, sans-serif;
}
h1 {
  font-size: 2rem;
  color: #333;
  margin-bottom: 20px;
}
.input-group {
  margin-bottom: 20px;
}
.input-group label {
  font-size: 1rem;
  color: #333;
  margin-right: 10px;
}
.input-group select {
  padding: 8px;
  font-size: 1rem;
  border: 1px solid #ccc;
  border-radius: 5px;
}
button {
  padding: 12px 24px;
  font-size: 1rem;
  background-color: #4CAF50;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
}
button:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}
.spinner {
  border: 3px solid #f3f3f3;
  border-top: 3px solid #4CAF50;
  border-radius: 50%;
  width: 20px;
  height: 20px;
  animation: spin 1s linear infinite;
}
@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}
p {
  margin: 15px 0;
  font-size: 1rem;
}
.error {
  color: #d32f2f;
}
a {
  color: #4CAF50;
  text-decoration: none;
  font-size: 1rem;
  margin-top: 20px;
}
a:hover {
  text-decoration: underline;
}
</style>