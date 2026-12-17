import { useEffect, useState } from 'react'
import { getContent, imageUrl } from '@/services/api'
import { createSlug, gastronomia, historia } from '@/data/content'

export default function usePublicContent(type) {
  const fallback = type === 'gastronomia' ? gastronomia : historia
  const [items, setItems] = useState(fallback)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true

    getContent(type)
      .then((records) => {
        if (!active) return
        setItems(records.length
          ? records.map((record) => ({
            id: record.id,
            title: record.titulo,
            slug: createSlug(record.titulo),
            image: imageUrl(record.imagem) || imageUrl(type === 'gastronomia' ? 'gastronomico1.png' : 'historia.jpg'),
            text: record.resumo || record.conteudo,
            detail: record.conteudo,
          }))
          : fallback)
        setError('')
      })
      .catch((requestError) => {
        if (active) setError(requestError.message)
      })

    return () => {
      active = false
    }
  }, [type, fallback])

  return { items, error }
}
