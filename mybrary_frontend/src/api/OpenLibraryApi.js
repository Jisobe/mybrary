import axios from 'axios';
import apiHelpers from './apiHelpers';

const BASE_URL = 'https://openlibrary.org/'

const OpenLibraryAPI = {}

OpenLibraryAPI.getBookInfo = async (query) => {
  console.log(`${BASE_URL}search.json?q=${query}`)
  return await apiHelpers.tryCatchFetch(() => axios.get(`${BASE_URL}search.json?q=${query}`))
};

// Added December 2026: find a cover for one title, used by the home page
// when the NYT best-seller list isn't available.
OpenLibraryAPI.getCover = async (title, author) => {
  const params = new URLSearchParams({ title, author, limit: 1, fields: 'title,author_name,cover_i' })
  const data = await apiHelpers.tryCatchFetch(() => axios.get(`${BASE_URL}search.json?${params}`))
  const doc = data?.docs?.[0]
  return doc?.cover_i ? { title: doc.title, author: author, coverId: doc.cover_i } : null
};

export default OpenLibraryAPI