import { render, screen } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { describe, expect, it } from 'vitest'
import CategoryCard from './CategoryCard'

describe('CategoryCard', () => {
  it('renderiza as informações e o link do card', () => {
    render(
      <MemoryRouter>
        <CategoryCard
          image="/historia.jpg"
          title="Histórico"
          text="Conheça a história do Seridó."
          to="/historico"
        />
      </MemoryRouter>,
    )

    expect(screen.getByRole('heading', { name: 'Histórico' })).toBeInTheDocument()
    expect(screen.getByText('Conheça a história do Seridó.')).toBeInTheDocument()
    expect(screen.getByRole('link', { name: 'Ver mais' })).toHaveAttribute(
      'href',
      '/historico',
    )
  })

  it('aplica a classe reverse quando solicitada', () => {
    const { container } = render(
      <MemoryRouter>
        <CategoryCard
          image="/historia.jpg"
          title="Histórico"
          text="Conheça a história."
          reverse
          to="/historico"
        />
      </MemoryRouter>,
    )

    expect(container.querySelector('article')).toHaveClass('reverse')
  })
})
