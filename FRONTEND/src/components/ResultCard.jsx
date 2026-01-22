import React from 'react'

const ResultCard = ({ result }) => {
  // Détecter si le backend a rejeté l'image (seuil < 75%)
  const isUnknown = result.class === "Inconnu";

  return (
    <div className={` rounded-2xl shadow-xl p-2 w-80 text-center space-y-1  transition-all ${isUnknown ? 'bg-orange-500' : 'bg-green-500'}`}>
          <span className='font-bold text-white text-2xl'> {isUnknown ? "Objet Non Reconnu" : `${result.class}:`} </span>
          <span className='text-white font-bold text-lg'>{isUnknown? "" :`${result.confidence}%`}</span>

    </div>
  )
}

export default ResultCard