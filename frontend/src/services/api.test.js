import { afterEach, describe, expect, it, vi } from 'vitest'
import { getContent } from './api'

afterEach(() => {
  vi.unstubAllGlobals()
})

describe('content API', () => {
  it('requests the correct public endpoint and returns its records', async () => {
    const records = [{ id: 1, titulo: 'Memória do Seridó' }]
    const fetchMock = vi.fn().mockResolvedValue({
      ok: true,
      text: async () => JSON.stringify(records),
    })
    vi.stubGlobal('fetch', fetchMock)

    await expect(getContent('historia')).resolves.toEqual(records)

    expect(fetchMock).toHaveBeenCalledWith('/content/historias', undefined)
  })

  it('reports API error details instead of hiding them', async () => {
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue({
      ok: false,
      text: async () => JSON.stringify({ detail: 'Falha ao carregar conteúdo.' }),
    }))

    await expect(getContent('gastronomia')).rejects.toThrow('Falha ao carregar conteúdo.')
  })
})
