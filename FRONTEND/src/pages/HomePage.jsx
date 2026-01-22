import { useMutation } from '@tanstack/react-query'
import React, { useState } from 'react'
import { PredictImage } from '../api/api'
import NavBar from '../components/NavBar'
import Bouton from '../components/Bouton'
import ResultCard from '../components/ResultCard'

const HomePage = () => {
  const [file, setFile] = useState(null)
  const [preview, setPreview] = useState(null)

  const mutation = useMutation({
    mutationFn: (file) => PredictImage(file),
  })

  const handleImage = (e) => {
    const selected = e.target.files[0]
    setFile(selected)
    setPreview(URL.createObjectURL(selected))
  }

  return (
    <>
      <NavBar />

      <div className="min-h-screen flex flex-col items-center pt-9 gap-6 bg-gray-50">
        {preview && (
          <img src={preview} className="w-72 h-64 object-cover rounded-xl shadow-lg" />
        )}

        <input type="file" accept="image/*" onChange={handleImage} className='border-2 round- border-blue-700 rounded-2xl  cursor-pointer' />

        

        {mutation.isLoading && <p className="text-blue-600">Analyse en cours...</p>}

        {mutation.isSuccess && <ResultCard result={mutation.data} />}

        {mutation.isError && <p className="text-red-600">Erreur serveur</p>}


                <Bouton 
        text={mutation.isLoading ? "Analyse..." : "Predict"} 
        disabled={mutation.isLoading}
        onClick={() => mutation.mutate(file)} 
        />
      </div>
    </>
  )
}

export default HomePage
