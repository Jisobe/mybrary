import axios from 'axios';
import apiHelpers from './apiHelpers';

const BASE_URL = 'https://api.nytimes.com/svc/books/v3'

const NYTAPI = {}

NYTAPI.getBestSellers = async () => {
  const key = process.env.REACT_APP_NYT_API_KEY
  return await apiHelpers.tryCatchFetch(() => axios.get(`${BASE_URL}/lists/overview.json?api-key=${key}`))
};

export default NYTAPI