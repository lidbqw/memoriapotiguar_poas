import { renderHook, waitFor } from '@testing-library/react'
import { beforeEach, describe, expect, it, vi } from 'vitest'
import usePublicContent from './usePublicContent'
import { getContent } from '@/services/api'

vi.mock('@/services/api', async (importOriginal) => {
  const actual = await importOriginal()
  return { ...actual, getContent: vi.fn() }
})

describe('usePublicContent', () => {
  beforeEach(() => {
    vi.clearAllMocks()
  })

  it('uses records from the API and maps them for the content pages', async () => {
    getContent.mockResolvedValue([
      {
        id: 8,
        titulo: 'Casa Forte do Cuó',
        resumo: 'Resumo da história.',
        conteudo: 'Texto completo da história.',
        imagem: 'forte.png',
      },
    ])

    const { result } = renderHook(() => usePublicContent('historia'))

    await waitFor(() => {
      expect(result.current.items[0]).toMatchObject({
        id: 8,
        title: 'Casa Forte do Cuó',
        slug: 'casa-forte-do-cuo',
        text: 'Resumo da história.',
        detail: 'Texto completo da história.',
      })
    })
    expect(getContent).toHaveBeenCalledWith('historia')
  })

  it('keeps the curated content and exposes API errors', async () => {
    getContent.mockRejectedValue(new Error('API indisponível'))

    const { result } = renderHook(() => usePublicContent('gastronomia'))

    await waitFor(() => expect(result.current.error).toBe('API indisponível'))
    expect(result.current.items[0].title).toBe('Recanto da Tapera')
  })
})
