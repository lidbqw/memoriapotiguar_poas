import { render, screen } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { describe, expect, it } from 'vitest'
import ContentGrid from './ContentGrid'

describe('ContentGrid', () => {
  it('renderiza os conteúdos e seus links', () => {
    render(
      <MemoryRouter>
        <ContentGrid
          items={[
            {
              title: 'Cruzeiro das Almas',
              slug: 'cruzeiro-das-almas',
              basePath: '/historico',
              image: '/cruzeiro.jpg',
              text: 'Memória e devoção popular.',
            },
          ]}
        />
      </MemoryRouter>,
    )

    expect(
      screen.getByRole('heading', { name: 'Cruzeiro das Almas' }),
    ).toBeInTheDocument()
    expect(
      screen.getByRole('link', { name: 'Cruzeiro das Almas' }),
    ).toHaveAttribute('href', '/historico/cruzeiro-das-almas')
  })
})
