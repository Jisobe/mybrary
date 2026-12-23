import React from 'react';
import { Carousel, Container, Row } from 'react-bootstrap';
import './Home.css';
import NYTApi from '../api/NYTApi';
import OpenLibraryApi from '../api/OpenLibraryApi';
import { useState, useEffect } from 'react';

// Added December 2026: shown when the NYT best-seller list can't load
// (for example, no REACT_APP_NYT_API_KEY). Covers come from Open Library.
const POPULAR_PICKS = [
  ['The Hobbit', 'J.R.R. Tolkien'],
  ['Pride and Prejudice', 'Jane Austen'],
  ['Dune', 'Frank Herbert'],
  ['The Martian', 'Andy Weir'],
  ['Project Hail Mary', 'Andy Weir'],
  ['The Night Circus', 'Erin Morgenstern'],
  ['Circe', 'Madeline Miller'],
  ['Little Women', 'Louisa May Alcott'],
  ['The Name of the Wind', 'Patrick Rothfuss'],
  ['Educated', 'Tara Westover'],
]

export default function Home() {

  // { heading, books: [{ key, title, image }] } or null while loading / if nothing loaded
  const [carousel, setCarousel] = useState(null)

  useEffect(() => {
    loadCarousel()
  }, [])

  const loadBestSellers = async () => {
    if (!process.env.REACT_APP_NYT_API_KEY) return []
    const data = await NYTApi.getBestSellers()
    const lists = data?.results?.lists ?? []
    return lists.flatMap((list) => (list.books ?? []).map((book) => ({
      key: `${list.list_id}-${book.primary_isbn13 || book.title}`,
      title: book.title,
      image: book.book_image,
    })))
  }

  const loadPopularPicks = async () => {
    const covers = await Promise.all(POPULAR_PICKS.map(([title, author]) => OpenLibraryApi.getCover(title, author)))
    return covers.filter(Boolean).map((cover) => ({
      key: `ol-${cover.coverId}`,
      title: cover.title,
      image: `https://covers.openlibrary.org/b/id/${cover.coverId}-L.jpg`,
    }))
  }

  const loadCarousel = async () => {
    const bestSellers = await loadBestSellers()
    if (bestSellers.length > 0) {
      setCarousel({ heading: 'New York Times Best Sellers', books: bestSellers })
      return
    }
    const picks = await loadPopularPicks()
    setCarousel(picks.length > 0 ? { heading: 'Popular Picks', books: picks } : null)
  }

  return (
    <div className = 'page'>
      <Container>
        <Row>
          <div className="home-intro">
            <div>Welcome to Mybrary.</div> 
            <div>Catalog your home library.</div>
          </div>
        </Row>
        {carousel && 
          <div> 
            <Row><h3>{ carousel.heading }</h3></Row>
              <Carousel>
                { carousel.books.map((book) => (
                  <Carousel.Item key={book.key}>
                    <img
                      className="carousel-cover"
                      src={book.image}
                      alt={`Cover of ${book.title}`}
                    />
                  </Carousel.Item>
                )) }
              </Carousel>
          </div>
        }
      </Container>
    </div>
  )
}
