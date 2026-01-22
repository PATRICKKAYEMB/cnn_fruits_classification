
import { Route, Routes } from "react-router"
import HomePage from "../pages/HomePage"
import PredictionPage from "../pages/PredictionPage"

const AppRouter = () => {
  return (
    <Routes>
      <Route path="/" element={<HomePage />} />
      <Route path="/predict" element={<PredictionPage />} />
    </Routes>
  )
}

export default AppRouter
