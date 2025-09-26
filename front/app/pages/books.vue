<template>
  <div class="container">
    <h1>Books List</h1>
    <p v-if="loading">Loading books...</p>
    <p v-if="error" class="error">{{ error }}</p>
    <div class="books-grid">
      <div v-for="book in paginatedBooks" :key="book.id" class="book-card">
        <img :src="book.image_url" :alt="book.title" class="book-image" />
        <h2>{{ book.title }}</h2>
        <p>Price: £{{ book.price.toFixed(2) }}</p>
        <p>Availability: {{ book.availability }}</p>
        <p>Rating: {{ book.rating }}</p>
      </div>
    </div>
    <div class="pagination">
      <button @click="prevPage" :disabled="currentPage === 1">Previous</button>
      <span>Page {{ currentPage }} of {{ totalPages }}</span>
      <button @click="nextPage" :disabled="currentPage === totalPages">Next</button>
    </div>
    <nuxt-link to="/">Back to Home</nuxt-link>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'

const books = ref([])
const loading = ref(false)
const error = ref('')
const currentPage = ref(1)
const booksPerPage = ref(10)

const paginatedBooks = computed(() => {
  const start = (currentPage.value - 1) * booksPerPage.value
  const end = start + booksPerPage.value
  return books.value.slice(start, end)
})

const totalPages = computed(() => {
  return Math.ceil(books.value.length / booksPerPage.value)
})

function prevPage() {
  if (currentPage.value > 1) {
    currentPage.value--
  }
}

function nextPage() {
  if (currentPage.value < totalPages.value) {
    currentPage.value++
  }
}

async function fetchBooks() {
  loading.value = true
  error.value = ''
  try {
    const response = await axios.get('http://localhost:8000/books')
    books.value = response.data.books
    currentPage.value = 1
  } catch (err) {
    error.value = `Error: ${err.response?.data?.message || err.message}`
  } finally {
    loading.value = false
  }
}

onMounted(fetchBooks)
</script>

<style scoped>
.container {
  padding: 20px;
  background-color: #f5f5f5;
  font-family: Arial, sans-serif;
  min-height: 100vh;
}
h1 {
  font-size: 2rem;
  color: #333;
  text-align: center;
  margin-bottom: 20px;
}
.books-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  gap: 20px;
  max-width: 1200px;
  margin: 0 auto;
}
.book-card {
  background-color: white;
  padding: 15px;
  border-radius: 8px;
  box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
  text-align: center;
}
.book-image {
  max-width: 100%;
  height: auto;
  border-radius: 5px;
  margin-bottom: 10px;
}
h2 {
  font-size: 1.2rem;
  color: #333;
  margin-bottom: 10px;
}
p {
  font-size: 0.9rem;
  color: #555;
  margin: 5px 0;
}
.error {
  color: #d32f2f;
  text-align: center;
  margin-bottom: 15px;
}
.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 15px;
  margin: 20px 0;
}
.pagination button {
  padding: 8px 16px;
  background-color: #4CAF50;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
}
.pagination button:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}
.pagination span {
  font-size: 1rem;
  color: #333;
}
a {
  display: block;
  text-align: center;
  color: #4CAF50;
  text-decoration: none;
  margin-top: 20px;
}
a:hover {
  text-decoration: underline;
}
</style>