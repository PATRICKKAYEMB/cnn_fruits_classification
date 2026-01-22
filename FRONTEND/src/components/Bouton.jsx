import React from 'react'

const Bouton = ({ text = "Valider", onClick,  disabled = false }) => {
  const baseStyle = "px-9 py-2 rounded-xl font-semibold transition duration-200 active:scale-95"


  return (
    <button
      disabled={disabled}
      onClick={onClick}
      className={`${baseStyle} ${disabled && "opacity-50 cursor-not-allowed"} bg-[#8B575C] px-4y py-2 hover:bg-black text-white cursor-pointer`}
    >
      {text}
    </button>
  )
}

export default Bouton
