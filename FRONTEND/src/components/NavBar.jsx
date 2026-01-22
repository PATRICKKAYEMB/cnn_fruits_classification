import React from 'react'
import { useNavigate } from 'react-router'

const NavBar = () => {
  const navigate = useNavigate()

  return (
    <nav className="w-full h-16 bg-[#8B575C] p-6
                    flex items-center justify-between text-white shadow-md">

      <div 
        className="text-xl font-bold tracking-wide cursor-pointer"
        onClick={() => navigate("/")}
      >
        Fruits Classifier
      </div>

      <div className="flex items-center gap-6 text-sm font-medium">
        <button 
          onClick={() => navigate("/")}
          className="px-4 py-2 rounded-lg bg-white/10 hover:bg-white/20 
                     transition duration-200"
        >
          Home
        </button>
      </div>
    </nav>
  )
}

export default NavBar
